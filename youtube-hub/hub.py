#!/usr/bin/env python3
"""YouTube hub: one Google Cloud project and app that uploads to every channel, on any number of Google accounts.

Why this exists
  Before, each channel had one refresh token in GitHub secrets, set from Mike's Mac with terminal commands,
  and it died every 7 days because the Google app was in "Testing". Here:
  - one OAuth app serves every account and channel (Google allows 100 refresh tokens per account per client);
  - adding a channel is one sign-in: Mike opens google.com/device on any phone or computer and types a code;
  - tokens live in store.enc in this folder, encrypted (AES-256-CBC + HMAC-SHA256) with a key derived from
    the YT_CLIENT_SECRET GitHub secret, so the file is useless without the repo's secrets;
  - everything runs on GitHub Actions (free for this public repo), every 2 hours, from youtube-hub.yml.

Commands (GitHub Actions runs these; Mike never does):
  hub.py add <channel>            device sign-in for a new or renewed channel; prints a code for google.com/device
  hub.py import-legacy <channel>  copy the old YT_REFRESH_TOKEN secret into the store
  hub.py status                   checks every channel's sign-in and recent uploads (never prints a token)
  hub.py remove <channel>         revoke and forget a channel's sign-in
  hub.py publish [--hours 36]     upload approved queue items for every channel except matric (run.py does matric)

Secrets read from the environment (GitHub secrets, never printed):
  YT_CLIENT_ID, YT_CLIENT_SECRET   the existing Desktop OAuth client (also the store's key)
  YT_REFRESH_TOKEN                 legacy single-channel token, kept only as a fallback for matric
  YT_TV_CLIENT_JSON                the "TVs and Limited Input devices" OAuth client's downloaded JSON (for add)

Standard library + the openssl command only; nothing to install.
"""
import argparse
import base64
import datetime as dt
import hashlib
import hmac
import json
import os
import secrets
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
STORE = HERE / "store.enc"
CHANNELS = HERE / "channels.json"
QUEUE = HERE / "queue"
LEDGER = HERE / "ledger"
TOKEN_URL = "https://oauth2.googleapis.com/token"
DEVICE_URL = "https://oauth2.googleapis.com/device/code"
REVOKE_URL = "https://oauth2.googleapis.com/revoke"
API = "https://www.googleapis.com/youtube/v3"
UPLOAD = "https://www.googleapis.com/upload/youtube/v3"
# The device flow only allows the full youtube scope (no youtube.force-ssl), so caption uploads are skipped for
# channels signed in that way; burned-in subtitles are unaffected.
DEVICE_SCOPES = "https://www.googleapis.com/auth/youtube email"
DEFAULT_CAP = 9          # uploads per rolling 24 h per channel; YouTube refused the 11th on Matric
QUOTA_BUDGET = 9000      # of the project's 10,000 daily units (videos.insert has its own 100/day bucket)
COST = {"thumbnail": 50, "captions": 400, "playlist": 50, "update": 50}


# ---------------------------------------------------------------- output that never leaks a secret
def mask(value):
    """Tell GitHub Actions to hide this value in every log line from now on."""
    if value and os.environ.get("GITHUB_ACTIONS"):
        print(f"::add-mask::{value}", flush=True)


def summary(text):
    print(text, flush=True)
    p = os.environ.get("GITHUB_STEP_SUMMARY")
    if p:
        with open(p, "a") as f:
            f.write(text + "\n")


def now():
    return dt.datetime.now(dt.timezone.utc)


def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


# ---------------------------------------------------------------- HTTP
class ApiError(Exception):
    def __init__(self, code, body):
        super().__init__(f"{code}: {body[:500]}")
        self.code, self.body = code, body


def post_form(url, data):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode(), method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise ApiError(e.code, e.read().decode(errors="replace"))


def call(method, url, token, body=None, ctype="application/json", headers=None, timeout=600):
    h = {"Authorization": f"Bearer {token}"}
    if body is not None:
        h["Content-Type"] = ctype
    h.update(headers or {})
    data = json.dumps(body).encode() if isinstance(body, (dict, list)) else body
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return (json.loads(raw) if raw else {}), dict(r.headers)
    except urllib.error.HTTPError as e:
        raise ApiError(e.code, e.read().decode(errors="replace"))


# ---------------------------------------------------------------- encrypted token store
def _keys():
    seed = os.environ.get("YT_CLIENT_SECRET", "").encode()
    if not seed:
        raise SystemExit("YT_CLIENT_SECRET is not set; the token store can't be opened.")
    prk = hmac.new(b"exp-youtube-hub-salt-v1", seed, hashlib.sha256).digest()          # HKDF extract
    t1 = hmac.new(prk, b"token-store-v1\x01", hashlib.sha256).digest()                  # HKDF expand
    t2 = hmac.new(prk, t1 + b"token-store-v1\x02", hashlib.sha256).digest()
    return t1, t2   # encryption key, MAC key


def _openssl(args, data):
    r = subprocess.run(["openssl", "enc", "-aes-256-cbc", *args], input=data, capture_output=True)
    if r.returncode:
        raise SystemExit("openssl failed: " + r.stderr.decode(errors="replace")[:200])
    return r.stdout


def load_store():
    if not STORE.exists():
        return {}
    blob = base64.b64decode(json.loads(STORE.read_text())["data"])
    iv, ct, tag = blob[:16], blob[16:-32], blob[-32:]
    ek, mk = _keys()
    if not hmac.compare_digest(tag, hmac.new(mk, iv + ct, hashlib.sha256).digest()):
        raise SystemExit("The token store doesn't match YT_CLIENT_SECRET (was the client secret replaced?).")
    store = json.loads(_openssl(["-d", "-K", ek.hex(), "-iv", iv.hex()], ct))
    for v in store.values():
        mask(v.get("refresh_token"))
    return store


def save_store(store):
    ek, mk = _keys()
    iv = secrets.token_bytes(16)
    ct = _openssl(["-K", ek.hex(), "-iv", iv.hex()], json.dumps(store, sort_keys=True).encode())
    tag = hmac.new(mk, iv + ct, hashlib.sha256).digest()
    public = {k: {"channel_title": v.get("channel_title"), "client": v.get("client"), "added": v.get("added")}
              for k, v in sorted(store.items())}
    STORE.write_text(json.dumps({"format": "aes-256-cbc+hmac-sha256, key from YT_CLIENT_SECRET",
                                 "channels": public,
                                 "data": base64.b64encode(iv + ct + tag).decode()}, ensure_ascii=False, indent=1) + "\n")


def channels():
    return json.loads(CHANNELS.read_text()) if CHANNELS.exists() else {}


def save_channels(c):
    CHANNELS.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n")


# ---------------------------------------------------------------- clients and access tokens
def desktop_client():
    cid, cs = os.environ.get("YT_CLIENT_ID"), os.environ.get("YT_CLIENT_SECRET")
    return (cid, cs) if cid and cs else None


def tv_client():
    raw = os.environ.get("YT_TV_CLIENT_JSON", "").strip()
    if not raw:
        return None
    try:
        j = json.loads(raw)
    except ValueError:
        raise SystemExit("YT_TV_CLIENT_JSON isn't the JSON file Google gave for the TV client.")
    j = next((v for v in j.values() if isinstance(v, dict) and "client_id" in v), j)
    mask(j.get("client_secret"))
    return j["client_id"], j["client_secret"]


def _refresh(client, refresh_token):
    cid, cs = client
    tok = post_form(TOKEN_URL, dict(client_id=cid, client_secret=cs, refresh_token=refresh_token,
                                    grant_type="refresh_token"))
    mask(tok["access_token"])
    return tok["access_token"]


class SignInNeeded(Exception):
    pass


_cache = {}


def access_token(channel):
    """Access token for a channel from the store; for matric, the old YT_REFRESH_TOKEN secret is the fallback."""
    if channel in _cache and _cache[channel][1] > time.time():
        return _cache[channel][0]
    entry = load_store().get(channel)
    tries = []
    if entry:
        client = tv_client() if entry.get("client") == "tv" else desktop_client()
        if client:
            tries.append((client, entry["refresh_token"], "store"))
    legacy = os.environ.get("YT_REFRESH_TOKEN")
    if channel == "matric" and legacy and desktop_client():
        mask(legacy)
        tries.append((desktop_client(), legacy, "legacy secret"))
    errors = []
    for client, rt, where in tries:
        try:
            t = _refresh(client, rt)
            _cache[channel] = (t, time.time() + 2700)
            return t
        except ApiError as e:
            errors.append(f"{where}: {e.code} {json.loads(e.body).get('error', '') if e.body.startswith('{') else ''}")
    raise SignInNeeded(f"{channel}: no working sign-in ({'; '.join(errors) or 'none saved'}). "
                       f"Run the youtube-hub workflow with action=add and channel={channel}.")


def has_scope(channel, scope):
    entry = load_store().get(channel)
    return not entry or entry.get("client") != "tv" or scope in entry.get("scope", "")


def my_channel(token):
    r, _ = call("GET", f"{API}/channels?part=snippet,contentDetails&mine=true", token)
    items = r.get("items") or []
    if not items:
        raise SystemExit("That Google account has no YouTube channel (or a different one was picked).")
    c = items[0]
    return {"channel_id": c["id"], "channel_title": c["snippet"]["title"],
            "handle": c["snippet"].get("customUrl", ""),
            "uploads": c["contentDetails"]["relatedPlaylists"]["uploads"]}


# ---------------------------------------------------------------- commands
def cmd_add(channel):
    client = tv_client()
    if not client:
        summary("## Can't start the sign-in\nThe one-time TV sign-in client isn't saved yet "
                "(GitHub secret `YT_TV_CLIENT_JSON`). See youtube-hub/README.md, step 2.")
        raise SystemExit(1)
    d = post_form(DEVICE_URL, dict(client_id=client[0], scope=DEVICE_SCOPES))
    url = d.get("verification_url") or d.get("verification_uri") or "https://www.google.com/device"
    summary(f"## Sign in for `{channel}`\n\n1. Open **{url}** on any phone or computer.\n"
            f"2. Type this code: **{d['user_code']}**\n"
            f"3. Pick the Google account that owns the channel. If Google asks which channel, pick the `{channel}` one.\n"
            f"4. If Google says the app isn't verified, tap **Advanced**, then **Go to ...**, then **Allow**.\n\n"
            f"The code works for {int(d.get('expires_in', 1800)) // 60} minutes. This run waits for it.")
    deadline, wait = time.time() + int(d.get("expires_in", 1800)), int(d.get("interval", 5))
    while time.time() < deadline:
        time.sleep(wait)
        try:
            tok = post_form(TOKEN_URL, dict(client_id=client[0], client_secret=client[1], device_code=d["device_code"],
                                            grant_type="urn:ietf:params:oauth:grant-type:device_code"))
            break
        except ApiError as e:
            err = json.loads(e.body).get("error") if e.body.startswith("{") else str(e.code)
            if err == "authorization_pending":
                continue
            if err == "slow_down":
                wait += 5
                continue
            summary(f"Sign-in for `{channel}` ended: {err}.")
            raise SystemExit(1)
    else:
        summary(f"The code for `{channel}` expired before anyone signed in. Run it again for a new code.")
        raise SystemExit(1)
    mask(tok.get("access_token"))
    mask(tok.get("refresh_token"))
    if not tok.get("refresh_token"):
        raise SystemExit("Google returned no refresh token.")
    info = my_channel(tok["access_token"])
    email = ""
    if tok.get("id_token"):
        try:
            payload = tok["id_token"].split(".")[1]
            email = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4))).get("email", "")
        except Exception:  # noqa: BLE001
            pass
    store = load_store()
    store[channel] = dict(client="tv", refresh_token=tok["refresh_token"], scope=tok.get("scope", DEVICE_SCOPES),
                          channel_id=info["channel_id"], channel_title=info["channel_title"], email=email,
                          added=iso(now()))
    save_store(store)
    ch = channels()
    ch.setdefault(channel, {}).update(channel_id=info["channel_id"], title=info["channel_title"])
    ch[channel].setdefault("daily_cap", DEFAULT_CAP)
    save_channels(ch)
    summary(f"\n**Signed in:** `{channel}` = {info['channel_title']} ({info['channel_id']}). Saved; no more sign-ins "
            f"needed for this channel.")


def _slug(info):
    base = (info.get("handle") or info["channel_title"]).lstrip("@").lower()
    base = "".join(ch for ch in base if ch.isalnum())
    return base or info["channel_id"].lower()


def cmd_add_many(count):
    """Start several sign-in codes at once. Each code is used once, picking a different channel each time;
    every channel is saved under its own handle (for example offsideollie), so codes and channels never need
    to match up and new channels register themselves."""
    client = tv_client()
    if not client:
        summary("## Can't start the sign-ins\nThe GitHub secret `YT_TV_CLIENT_JSON` isn't set.")
        raise SystemExit(1)
    count = max(1, min(int(count), 15))
    codes = []
    for _ in range(count):
        d = post_form(DEVICE_URL, dict(client_id=client[0], scope=DEVICE_SCOPES))
        codes.append(dict(d=d, wait=int(d.get("interval", 5)), next=time.time(), done=False))
    url = codes[0]["d"].get("verification_url") or codes[0]["d"].get("verification_uri") or "https://www.google.com/device"
    mins = int(codes[0]["d"].get("expires_in", 1800)) // 60
    lines = "\n".join(f"{i + 1}. **{c['d']['user_code']}**" for i, c in enumerate(codes))
    summary(f"## {count} sign-in codes\n\nOpen **{url}**, type one code, pick one channel, Allow. Repeat with the "
            f"next code and a different channel.\n\n{lines}\n\nThe codes work for {mins} minutes. This run waits.")
    deadline = time.time() + int(codes[0]["d"].get("expires_in", 1800))
    store, ch = load_store(), channels()
    known = {v.get("channel_id"): k for k, v in store.items() if v.get("channel_id")}
    saved = []
    while time.time() < deadline and not all(c["done"] for c in codes):
        time.sleep(2)
        for i, c in enumerate(codes):
            if c["done"] or time.time() < c["next"]:
                continue
            c["next"] = time.time() + c["wait"]
            try:
                tok = post_form(TOKEN_URL, dict(client_id=client[0], client_secret=client[1],
                                                device_code=c["d"]["device_code"],
                                                grant_type="urn:ietf:params:oauth:grant-type:device_code"))
            except ApiError as e:
                err = json.loads(e.body).get("error") if e.body.startswith("{") else str(e.code)
                if err == "authorization_pending":
                    continue
                if err == "slow_down":
                    c["wait"] += 5
                    continue
                c["done"] = True
                summary(f"Code {i + 1} ended: {err}.")
                continue
            c["done"] = True
            mask(tok.get("access_token"))
            mask(tok.get("refresh_token"))
            if not tok.get("refresh_token"):
                summary(f"Code {i + 1}: Google returned no refresh token.")
                continue
            try:
                info = my_channel(tok["access_token"])
            except SystemExit as e:
                summary(f"Code {i + 1}: {e}")
                continue
            name = known.get(info["channel_id"]) or _slug(info)
            store[name] = dict(client="tv", refresh_token=tok["refresh_token"], scope=tok.get("scope", DEVICE_SCOPES),
                               channel_id=info["channel_id"], channel_title=info["channel_title"],
                               handle=info.get("handle", ""), added=iso(now()))
            known[info["channel_id"]] = name
            ch.setdefault(name, {}).update(channel_id=info["channel_id"], title=info["channel_title"])
            ch[name].setdefault("daily_cap", DEFAULT_CAP)
            save_store(store)      # save after every sign-in, so nothing is lost if the run stops
            save_channels(ch)
            saved.append(f"`{name}` = {info['channel_title']}")
            summary(f"Signed in with code {i + 1}: `{name}` = {info['channel_title']} ({info['channel_id']}). Saved.")
    left = sum(1 for c in codes if not c["done"])
    summary(f"\n**Saved {len(saved)} channel(s):** " + (", ".join(saved) or "none")
            + (f". {left} code(s) weren't used." if left else "."))


def cmd_import_legacy(channel):
    rt, client = os.environ.get("YT_REFRESH_TOKEN"), desktop_client()
    if not (rt and client):
        raise SystemExit("YT_REFRESH_TOKEN / YT_CLIENT_ID / YT_CLIENT_SECRET aren't all set.")
    mask(rt)
    info = my_channel(_refresh(client, rt))
    store = load_store()
    store[channel] = dict(client="desktop", refresh_token=rt, channel_id=info["channel_id"],
                          channel_title=info["channel_title"], added=iso(now()),
                          scope="youtube.upload youtube.force-ssl")
    save_store(store)
    ch = channels()
    ch.setdefault(channel, {}).update(channel_id=info["channel_id"], title=info["channel_title"])
    save_channels(ch)
    summary(f"Imported the old sign-in for `{channel}` ({info['channel_title']}).")


def cmd_remove(channel):
    store = load_store()
    e = store.pop(channel, None)
    if e:
        try:
            post_form(REVOKE_URL, dict(token=e["refresh_token"]))
        except ApiError:
            pass
        save_store(store)
    summary(f"Removed the sign-in for `{channel}`." if e else f"`{channel}` had no saved sign-in.")


def uploads_last_24h(channel):
    rows = ledger_rows(channel)
    if channel == "matric":
        f = REPO / "edu-video/publish/published.jsonl"
        if f.exists():
            rows += [json.loads(x) for x in f.read_text().splitlines() if x.strip()]
    cut = now() - dt.timedelta(hours=24)
    return sum(1 for r in rows if r.get("ok") and (r.get("result") or {}).get("upload_status") is not None
               and r.get("at") and parse(r["at"]) > cut)


def cmd_status():
    ch, store = channels(), load_store()
    summary("## YouTube channels\n\n| channel | YouTube name | sign-in | uploads in last 24 h |\n|---|---|---|---|")
    bad = []
    for key in sorted(set(ch) | set(store)):
        try:
            info = my_channel(access_token(key))
            state, name = "working", info["channel_title"]
        except (SignInNeeded, ApiError, SystemExit) as e:
            state, name = "needs sign-in", (ch.get(key) or {}).get("title", "?")
            bad.append(key)
            print(f"{key}: {e}")
        summary(f"| {key} | {name} | {state} | {uploads_last_24h(key)} |")
    if bad:
        summary(f"\nNeeds a sign-in: {', '.join(bad)}")


# ---------------------------------------------------------------- generic queue for channels other than matric
def ledger_rows(channel):
    f = LEDGER / f"{channel}.jsonl"
    return [json.loads(x) for x in f.read_text().splitlines() if x.strip()] if f.exists() else []


def record(channel, row):
    LEDGER.mkdir(exist_ok=True)
    with (LEDGER / f"{channel}.jsonl").open("a") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def quota_used_today():
    """Rough units spent since midnight Pacific (when Google resets the project's quota), from the ledgers."""
    pac = now() - dt.timedelta(hours=8)
    start = (pac.replace(hour=0, minute=0, second=0, microsecond=0) + dt.timedelta(hours=8))
    total = 0
    files = list(LEDGER.glob("*.jsonl")) + [REPO / "edu-video/publish/published.jsonl"]
    for f in files:
        if not f.exists():
            continue
        for x in f.read_text().splitlines():
            r = json.loads(x) if x.strip() else {}
            if r.get("at") and parse(r["at"]) >= start:
                total += (r.get("result") or {}).get("units", 500 if r.get("ok") else 0)
    return total


def fetch(ref, workdir):
    """A repo path, or an https URL (for example a GitHub release asset), as a local file."""
    if not ref:
        return None
    if ref.startswith("https://"):
        out = workdir / hashlib.sha1(ref.encode()).hexdigest()[:16]
        if not out.exists():
            urllib.request.urlretrieve(ref, out)
        return out
    p = (REPO / ref).resolve()
    if REPO not in p.parents or not p.exists():
        raise SystemExit(f"File not found in the repo: {ref}")
    return p


def video_body(it):
    status = {"privacyStatus": it.get("privacy", "private"), "selfDeclaredMadeForKids": bool(it.get("made_for_kids")),
              "containsSyntheticMedia": it.get("ai_disclosure", True), "embeddable": True, "license": "youtube"}
    if it.get("publish_at"):
        status.update(privacyStatus="private", publishAt=it["publish_at"])
    snippet = {"title": it["title"][:100], "description": it.get("description", "")[:5000],
               "tags": it.get("tags", []), "categoryId": str(it.get("category_id", "27"))}
    if it.get("language"):
        snippet.update(defaultLanguage=it["language"], defaultAudioLanguage=it["language"])
    return {"snippet": snippet, "status": status}


def upload(channel, it, workdir, dry_run=False):
    """Upload one queue item. The video counts as done once YouTube has it; a failed extra (thumbnail, captions,
    playlist) is noted, never retried as a second upload."""
    f = fetch(it.get("file"), workdir) if not dry_run or not it["file"].startswith("https://") else None
    body = video_body(it)
    if dry_run:
        return {"dry_run": body, "file": it.get("file")}
    tok = access_token(channel)
    size = f.stat().st_size
    _, hdr = call("POST", f"{UPLOAD}/videos?uploadType=resumable&part=snippet,status", tok, body,
                  "application/json; charset=UTF-8",
                  {"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    loc = hdr.get("Location") or hdr.get("location")
    res, _ = call("PUT", loc, tok, f.read_bytes(), "video/mp4", timeout=1800)
    vid = res["id"]
    out = {"video_id": vid, "url": f"https://youtu.be/{vid}", "privacy": res["status"]["privacyStatus"],
           "upload_status": res["status"].get("uploadStatus"), "publish_at": res["status"].get("publishAt"),
           "units": 0, "notes": []}
    budget_left = QUOTA_BUDGET - quota_used_today()
    extras = [("thumbnail", it.get("thumbnail")), ("playlist", it.get("playlist_id")), ("captions", it.get("captions"))]
    for kind, ref in extras:
        if not ref:
            continue
        if COST[kind] > budget_left:
            out["notes"].append(f"{kind} skipped: daily API quota nearly used")
            continue
        if kind == "captions" and not has_scope(channel, "force-ssl"):
            out["notes"].append("captions skipped: this channel's sign-in can't upload captions")
            continue
        try:
            if kind == "thumbnail":
                p = fetch(ref, workdir)
                call("POST", f"{UPLOAD}/thumbnails/set?videoId={vid}&uploadType=media", tok, p.read_bytes(),
                     "image/jpeg" if p.suffix.lower() in (".jpg", ".jpeg") else "image/png")
            elif kind == "playlist":
                call("POST", f"{API}/playlistItems?part=snippet", tok,
                     {"snippet": {"playlistId": ref, "resourceId": {"kind": "youtube#video", "videoId": vid}}})
            else:
                boundary = "hub" + secrets.token_hex(8)
                lang = it.get("language", "am")
                meta = json.dumps({"snippet": {"videoId": vid, "language": lang, "name": lang, "isDraft": False}})
                payload = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
                           f"--{boundary}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + \
                    fetch(ref, workdir).read_bytes() + f"\r\n--{boundary}--".encode()
                call("POST", f"{UPLOAD}/captions?part=snippet&uploadType=multipart", tok, payload,
                     f"multipart/related; boundary={boundary}")
            out["units"] += COST[kind]
            budget_left -= COST[kind]
        except (ApiError, SystemExit, OSError) as e:
            out["notes"].append(f"{kind} failed: {str(e)[:200]}")
    return out


def pending(hours):
    """Approved queue items (all channels but matric) going public within `hours`, not yet uploaded."""
    t0, soon, out = now(), now() + dt.timedelta(hours=hours), []
    for f in sorted(QUEUE.glob("*/*.json")):
        req = json.loads(f.read_text())
        channel = req.get("channel") or f.parent.name
        if channel == "matric" or not (req.get("approved") or {}).get("by"):
            continue
        done = {r["id"] for r in ledger_rows(channel) if r.get("ok")}
        for it in req.get("items", []):
            if it.get("hold") or it["id"] in done:
                continue
            when = it.get("publish_at")
            if when and parse(when) > soon:
                continue
            if when and parse(when) < t0 + dt.timedelta(minutes=20):
                it = dict(it, publish_at=iso(t0 + dt.timedelta(minutes=20)))
            out.append((channel, it, f.name, when or ""))
    return sorted(out, key=lambda x: x[3])


def cmd_publish(hours, dry_run=False, max_per_run=8):
    caps = {k: v.get("daily_cap", DEFAULT_CAP) for k, v in channels().items()}
    workdir = Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "hub-files"
    workdir.mkdir(parents=True, exist_ok=True)
    todo, failed, n = pending(hours), False, 0
    if not todo:
        print("Nothing due for the hub's channels.")
    for channel, it, name, _ in todo:
        if n >= max_per_run:
            break
        if not dry_run and uploads_last_24h(channel) >= caps.get(channel, DEFAULT_CAP):
            print(f"{channel}: daily cap reached; {it['id']} waits for the next run.")
            continue
        try:
            res, ok = upload(channel, it, workdir, dry_run), True
        except (ApiError, SystemExit, SignInNeeded, OSError) as e:
            res, ok, failed = {"error": str(e)[:600]}, False, True
        n += 1
        print(f"\n== {channel} / {it['id']} ({name})\n" + json.dumps(res, ensure_ascii=False, indent=1)[:3000])
        if not dry_run:
            record(channel, {"id": it["id"], "ok": ok, "result": res, "request": name, "at": iso(now())})
    return failed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["add", "add-many", "import-legacy", "status", "remove", "publish"])
    ap.add_argument("channel", nargs="?")
    ap.add_argument("--hours", type=float, default=36)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.action == "add-many":
        if not (a.channel or "").isdigit():
            raise SystemExit("Say how many codes, like: add-many 7")
        cmd_add_many(int(a.channel))
    elif a.action in ("add", "import-legacy", "remove"):
        if not a.channel or not a.channel.replace("-", "").replace("_", "").isalnum():
            raise SystemExit("Give a short channel name, like matric or chombe.")
        {"add": cmd_add, "import-legacy": cmd_import_legacy, "remove": cmd_remove}[a.action](a.channel.lower())
    elif a.action == "status":
        cmd_status()
    else:
        sys.exit(1 if cmd_publish(a.hours, a.dry_run) else 0)


if __name__ == "__main__":
    main()
