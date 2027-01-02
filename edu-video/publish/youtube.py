#!/usr/bin/env python3
"""YouTube uploader for ማትሪክ በዓይን. Standard library only, so nothing to install.

One-time, on Mike's Mac (he types every secret himself; nothing is pasted into chat):
    python3 publish/youtube.py auth CLIENT_ID.apps.googleusercontent.com mengistumikiyas2022-beep/exp
        -> asks for the client secret (hidden), opens Google sign-in, saves the three secrets with gh.
    python3 publish/youtube.py auth path/to/client_secret.json
        -> opens Google sign-in in his browser, then prints the refresh token to put in GitHub secrets.
    python3 publish/youtube.py auth path/to/client_secret.json mengistumikiyas2022-beep/exp
        -> same, but saves the three secrets straight into the repo with the gh CLI (gh auth login first).

Check what's already on the channel (read-only):
    python3 publish/youtube.py list

Used by run.py:
    upload(meta_part, privacy="private", publish_at=None, dry_run=True)

Env (GitHub secrets): YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
"""
import base64
import hashlib
import http.server
import json
import os
import secrets
import sys
import threading
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.force-ssl"
TOKEN_URL = "https://oauth2.googleapis.com/token"
API = "https://www.googleapis.com/youtube/v3"
UPLOAD = "https://www.googleapis.com/upload/youtube/v3"


def _post_form(url, data):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode(), method="POST")
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def _call(method, url, token, body=None, ctype="application/json", headers=None):
    h = {"Authorization": f"Bearer {token}"}
    if body is not None:
        h["Content-Type"] = ctype
    h.update(headers or {})
    data = json.dumps(body).encode() if isinstance(body, (dict, list)) else body
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req) as r:
            raw = r.read()
            return (json.loads(raw) if raw else {}), dict(r.headers)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"YouTube API {method} {url.split('?')[0]} -> {e.code}: {e.read()[:600].decode(errors='replace')}")


# ---------- one-time auth on the Mac ----------
def _gh_secret(name, value, repo):
    import subprocess
    subprocess.run(["gh", "secret", "set", name, "--repo", repo], input=value.encode(), check=True)


def auth(client_secret_path, repo=None):
    if client_secret_path.endswith(".apps.googleusercontent.com"):
        # A client ID instead of a JSON file: the secret is typed (hidden) at the prompt, never on the command line.
        import getpass
        c = dict(client_id=client_secret_path,
                 client_secret=getpass.getpass("Paste the client secret (it stays hidden), then press Return: ").strip())
    else:
        c = json.loads(Path(client_secret_path).read_text())
        c = c.get("installed") or c.get("web")
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    got = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            got.update(urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query))
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write("Done. You can close this tab and go back to the terminal.".encode())

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    redirect = f"http://127.0.0.1:{srv.server_address[1]}"
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(dict(
        client_id=c["client_id"], redirect_uri=redirect, response_type="code", scope=SCOPES,
        access_type="offline", prompt="consent", code_challenge=challenge, code_challenge_method="S256"))
    t = threading.Thread(target=srv.handle_request)
    t.start()
    print("Opening Google sign-in. Pick the ማትሪክ በዓይን channel's account.")
    webbrowser.open(url)
    t.join()
    if "code" not in got:
        raise SystemExit(f"No code came back: {got}")
    tok = _post_form(TOKEN_URL, dict(code=got["code"][0], client_id=c["client_id"], client_secret=c["client_secret"],
                                     redirect_uri=redirect, grant_type="authorization_code", code_verifier=verifier))
    if repo:  # save straight into GitHub with the gh CLI, so nothing has to be copied by hand
        for k, v in (("YT_CLIENT_ID", c["client_id"]), ("YT_CLIENT_SECRET", c["client_secret"]),
                     ("YT_REFRESH_TOKEN", tok["refresh_token"])):
            _gh_secret(k, v, repo)
        print(f"Saved YT_CLIENT_ID, YT_CLIENT_SECRET and YT_REFRESH_TOKEN as secrets of {repo}.")
        return
    print("\nAdd these three as GitHub repository secrets (Settings > Secrets and variables > Actions):")
    print("  YT_CLIENT_ID      =", c["client_id"])
    print("  YT_CLIENT_SECRET  = (the client secret you used above)")
    print("  YT_REFRESH_TOKEN  =", tok["refresh_token"])


def _hub():
    """The multi-channel YouTube hub (youtube-hub/hub.py), when this run has it checked out."""
    hub_dir = ROOT.parent / "youtube-hub"
    if os.environ.get("HUB_CHANNEL") and (hub_dir / "hub.py").exists():
        sys.path.insert(0, str(hub_dir))
        import hub  # noqa: E402
        return hub
    return None


def access_token():
    hub = _hub()
    if hub:  # the hub's saved sign-in for this channel, falling back to the old YT_REFRESH_TOKEN secret
        try:
            return hub.access_token(os.environ["HUB_CHANNEL"])
        except hub.SignInNeeded as e:
            raise SystemExit(str(e))
    return _post_form(TOKEN_URL, dict(client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                                      refresh_token=os.environ["YT_REFRESH_TOKEN"], grant_type="refresh_token"))["access_token"]


def _old_token():
    """Access token from the older YT_REFRESH_TOKEN sign-in, or None if it's missing or no longer works."""
    if not os.environ.get("YT_REFRESH_TOKEN"):
        return None
    try:
        return _post_form(TOKEN_URL, dict(client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                                          refresh_token=os.environ["YT_REFRESH_TOKEN"], grant_type="refresh_token"))["access_token"]
    except (SystemExit, Exception):
        return None


def caption_token():
    """A token that can add captions: the hub's if it has the scope, else the older sign-in's, else None."""
    if _can_caption():
        return access_token()
    return _old_token()


def add_captions(video_id, srt_bytes, tok):
    boundary = "matric" + secrets.token_hex(8)
    meta = json.dumps({"snippet": {"videoId": video_id, "language": "am", "name": "አማርኛ", "isDraft": False}})
    payload = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
               f"--{boundary}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + \
        srt_bytes + f"\r\n--{boundary}--".encode()
    _call("POST", f"{UPLOAD}/captions?part=snippet&uploadType=multipart", tok, payload,
          f"multipart/related; boundary={boundary}")


def _can_caption():
    hub = _hub()
    return not hub or hub.has_scope(os.environ["HUB_CHANNEL"], "force-ssl")


# ---------- upload ----------
def video_body(part, privacy, publish_at):
    status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True,
              "embeddable": True, "license": "youtube"}
    if publish_at:  # YouTube only schedules private videos
        status.update(privacyStatus="private", publishAt=publish_at)
    return {"snippet": {"title": part["title"], "description": part["description"], "tags": part["tags"],
                        "categoryId": part["category_id"], "defaultLanguage": part["language"],
                        "defaultAudioLanguage": part["language"]},
            "status": status}


def schedule(video_id, publish_at, dry_run=True):
    """Set when an already-uploaded private video goes public (videos.update, part=status)."""
    body = {"id": video_id, "status": {"privacyStatus": "private", "publishAt": publish_at,
                                       "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True,
                                       "embeddable": True, "license": "youtube"}}
    if dry_run:
        return {"PUT": f"{API}/videos?part=status", "body": body}
    r, _ = _call("PUT", f"{API}/videos?part=status", access_token(), body)
    return {"video_id": video_id, "url": f"https://youtu.be/{video_id}", "publish_at": r["status"].get("publishAt"),
            "privacy": r["status"].get("privacyStatus")}


def upload(part, privacy="private", publish_at=None, dry_run=True):
    """Upload one video (main or Short). Returns {"video_id", "url"} or, in a dry run, the request it would send."""
    body = video_body(part, privacy, publish_at)
    f = ROOT / part["file"]
    plan = {"POST": f"{UPLOAD}/videos?uploadType=resumable&part=snippet,status", "body": body,
            "file": part["file"], "bytes": f.stat().st_size}
    extras = []
    if part.get("thumbnail"):
        extras.append(f"thumbnails.set <- {part['thumbnail']}")
    if part.get("captions"):
        extras.append(f"captions.insert (am) <- {part['captions']}")
    if part.get("playlist"):
        extras.append(f"playlistItems.insert -> {part['playlist']}")
    plan["then"] = extras
    if dry_run:
        return {"dry_run": plan}

    tok = access_token()
    _, hdr = _call("POST", plan["POST"], tok, body, "application/json; charset=UTF-8",
                   {"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(plan["bytes"])})
    loc = hdr.get("Location") or hdr.get("location")
    res, _ = _call("PUT", loc, tok, f.read_bytes(), "video/mp4")
    vid = res["id"]
    out = {"video_id": vid, "url": f"https://youtu.be/{vid}", "privacy": res["status"]["privacyStatus"],
           "upload_status": res["status"].get("uploadStatus"), "publish_at": res["status"].get("publishAt")}
    # The video is on YouTube now. A failed extra is noted, never allowed to mark the upload failed
    # (that would upload the same video again on the next run).
    notes = []
    if part.get("thumbnail"):
        try:
            _call("POST", f"{UPLOAD}/thumbnails/set?videoId={vid}&uploadType=media", tok,
                  (ROOT / part["thumbnail"]).read_bytes(), "image/png")
        except SystemExit as e:
            notes.append(f"thumbnail failed: {str(e)[:200]}")
    cap_tok = tok
    if part.get("captions") and not _can_caption():
        cap_tok = _old_token()  # the older sign-in can add captions while it lasts
        if not cap_tok:
            notes.append("captions skipped: this channel's sign-in can't upload captions")
    if part.get("captions") and cap_tok:
        try:
            boundary = "matric" + secrets.token_hex(8)
            meta = json.dumps({"snippet": {"videoId": vid, "language": "am", "name": "አማርኛ", "isDraft": False}})
            payload = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
                       f"--{boundary}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + \
                (ROOT / part["captions"]).read_bytes() + f"\r\n--{boundary}--".encode()
            _call("POST", f"{UPLOAD}/captions?part=snippet&uploadType=multipart", cap_tok, payload,
                  f"multipart/related; boundary={boundary}")
        except SystemExit as e:
            notes.append(f"captions failed: {str(e)[:200]}")
    if part.get("playlist"):
        try:
            _call("POST", f"{API}/playlistItems?part=snippet", tok,
                  {"snippet": {"playlistId": part["playlist"], "resourceId": {"kind": "youtube#video", "videoId": vid}}})
        except SystemExit as e:
            notes.append(f"playlist failed: {str(e)[:200]}")
    if notes:
        out["notes"] = notes
    return out


def list_uploads():
    """Read-only: every video on the signed-in channel, to fill already_posted.txt."""
    tok = access_token()
    ch, _ = _call("GET", f"{API}/channels?part=snippet,contentDetails&mine=true", tok)
    c = ch["items"][0]
    print("Channel:", c["snippet"]["title"])
    pl, page, private = c["contentDetails"]["relatedPlaylists"]["uploads"], "", []
    while True:
        r, _ = _call("GET", f"{API}/playlistItems?part=snippet,status&maxResults=50&playlistId={pl}{page}", tok)
        for it in r["items"]:
            sn = it["snippet"]
            print(sn["publishedAt"][:10], it["status"]["privacyStatus"], sn["resourceId"]["videoId"], sn["title"])
            if it["status"]["privacyStatus"] == "private":
                private.append(sn["resourceId"]["videoId"])
        if not r.get("nextPageToken"):
            break
        page = "&pageToken=" + r["nextPageToken"]
    print("\nScheduled (private until):")
    for i in range(0, len(private), 50):
        r, _ = _call("GET", f"{API}/videos?part=status,snippet&id={','.join(private[i:i+50])}", tok)
        for v in r["items"]:
            print(v["status"].get("publishAt") or "not scheduled", v["id"], v["snippet"]["title"][:60])


def ensure_playlists(series_names, dry_run=True):
    """Create a public playlist for each series that has none in publish/config.json yet, then record its id.
    Title and description come from series/<series>_playlist.json."""
    cfg_path = Path(__file__).with_name("config.json")
    cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
    have, made = cfg.setdefault("playlists", {}), {}
    existing = None  # the channel's playlists, read once, so nothing already there is made twice
    for s in sorted(set(series_names)):
        if have.get(s):
            continue
        src = ROOT / "series" / f"{s}_playlist.json"
        if not src.exists():
            continue
        info = json.loads(src.read_text())
        if existing is None:
            existing = channel_playlists() if not dry_run or _has_token() else []
        key = info["title"].split("—")[0].split("|")[0].strip()  # e.g. "2017 ማትሪክ ታሪክ"
        match = next((pid for pid, t in existing if t.split("—")[0].split("|")[0].strip() == key), None)
        if match:
            have[s] = made[s] = match
            if not dry_run:
                cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n")
            continue
        body = {"snippet": {"title": info["title"][:150], "description": info.get("intro", "")[:5000],
                            "defaultLanguage": "am"}, "status": {"privacyStatus": "public"}}
        if dry_run:
            made[s] = {"POST": f"{API}/playlists?part=snippet,status", "body": body}
            continue
        r, _ = _call("POST", f"{API}/playlists?part=snippet,status", access_token(), body)
        have[s] = made[s] = r["id"]
        cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n")
    return made


def _has_token():
    return bool(os.environ.get("YT_REFRESH_TOKEN") or (os.environ.get("HUB_CHANNEL") and _hub()))


def channel_playlists():
    """[(id, title)] of every playlist on the channel, private ones included."""
    tok, page, out = access_token(), "", []
    while True:
        r, _ = _call("GET", f"{API}/playlists?part=snippet&mine=true&maxResults=50{page}", tok)
        out += [(p["id"], p["snippet"]["title"]) for p in r["items"]]
        if not r.get("nextPageToken"):
            return out
        page = "&pageToken=" + r["nextPageToken"]


def list_playlists():
    """Read-only: the channel's playlists with their ids and video counts."""
    tok, page = access_token(), ""
    while True:
        r, _ = _call("GET", f"{API}/playlists?part=snippet,contentDetails,status&mine=true&maxResults=50{page}", tok)
        for p in r["items"]:
            print(p["id"], p["status"]["privacyStatus"], p["contentDetails"]["itemCount"], p["snippet"]["title"])
        if not r.get("nextPageToken"):
            break
        page = "&pageToken=" + r["nextPageToken"]


# ---------- playlist covers ----------
def playlist_images(pid, tok):
    r, _ = _call("GET", f"{API}/playlistImages?part=snippet&parent={pid}", tok)
    return r.get("items", [])


def covers(action, series_names=()):
    """list: show each playlist's custom cover image (if any).
    set: upload series/<series>_playlist_cover.png (1280x720) as the cover of that series' playlist
    (insert, or update the one already there)."""
    cfg = json.loads(Path(__file__).with_name("config.json").read_text())["playlists"]
    tok = access_token()
    names = list(series_names) or sorted(cfg)
    for s in names:
        s, _, only = s.partition(":")   # "2017_physics:_sq.png" tries only that file
        pid = cfg.get(s)
        if not pid:
            print(s, "no playlist yet")
            continue
        have = playlist_images(pid, tok)
        print(s, pid, "covers:", json.dumps([{"id": i.get("id"), **i.get("snippet", {})} for i in have], ensure_ascii=False))
        if action != "set":
            continue
        imgs = [ROOT / "series" / f"{s}_playlist_cover{x}" for x in (".png", ".jpg", "_1080.jpg", "_716.png", "_sq.png")]
        imgs = [i for i in imgs if i.exists() and (not only or i.name.endswith(only))]
        if not imgs:
            print("  no cover file")
            continue
        hero = next((i for i in have if i.get("snippet", {}).get("type") == "hero"), None)
        meta = {"snippet": {"playlistId": pid, "type": "hero"}}
        if hero:
            meta["id"] = hero["id"]
        for img in imgs:
            ctype = "image/jpeg" if img.suffix == ".jpg" else "image/png"
            raw = img.read_bytes()
            boundary = "matric" + secrets.token_hex(8)
            payload = (f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{json.dumps(meta)}\r\n"
                       f"--{boundary}\r\nContent-Type: {ctype}\r\n\r\n").encode() + raw + f"\r\n--{boundary}--".encode()
            try:
                r, _ = _call("PUT" if hero else "POST", f"{UPLOAD}/playlistImages?part=snippet&uploadType=multipart", tok, payload,
                             f"multipart/related; boundary={boundary}")
                print("  set:", img.name, "updated" if hero else "added", json.dumps(r.get("snippet", r), ensure_ascii=False))
                break
            except SystemExit as e:
                msg = str(e)
                print("  refused:", img.name, msg[msg.find('"message"'):][:160].replace("\n", " "))


# ---------- description links ----------
LINK_PREV, LINK_NEXT, LINK_ALL = "⏮️ ያለፈው ጥያቄ፦ ", "⏭️ ቀጣዩ ጥያቄ፦ ", "🗂️ ሁሉም የትምህርት ዓይነቶች፦ "
BY_HAND_IDS = {"2017_biology_q01_gene_bank": "no1tXO76kLk", "2017_history_q01_primary_source": "6IKE1n7Xf5Q"}


def _lesson_ids():
    """{ep: video_id} for every long lesson on the channel (ledger, plus the two posted by hand)."""
    ids = dict(BY_HAND_IDS)
    led = Path(__file__).with_name("published.jsonl")
    for x in led.read_text().splitlines() if led.exists() else []:
        r = json.loads(x) if x.strip() else {}
        vid = (r.get("result") or {}).get("video_id")
        if r.get("ok") and r.get("target") == "youtube_main" and vid:
            ids[r["ep"]] = vid
    return ids


def _series_q(ep):
    """('2017_physics', 9) from '2017_physics_q09_diode_iv'. From the name alone, because the upload job
    checks out only publish/, not the episode folders."""
    import re
    m = re.match(r"(.+)_q(\d+)_", ep)
    return (m.group(1), int(m.group(2))) if m else (None, None)


def link_block(desc, prev_url, next_url, playlist, all_url):
    """desc with one links block after the 'next lesson' line: previous / next lesson, the series playlist,
    every subject. Lines this function wrote before are replaced, so running it again changes nothing."""
    lines = [ln for ln in desc.split("\n") if not ln.startswith((LINK_PREV, LINK_NEXT, LINK_ALL))]
    block = []
    if prev_url:
        block.append(LINK_PREV + prev_url)
    if next_url:
        block.append(LINK_NEXT + next_url)
    if playlist and not any(("list=" + playlist) in ln for ln in lines):
        block.append(f"📚 ሙሉ ተከታታይ፦ https://www.youtube.com/playlist?list={playlist}")
    if all_url:
        block.append(LINK_ALL + all_url)
    at = next((i for i, ln in enumerate(lines) if ln.startswith("▶️")), None)
    if at is None:  # no 'next lesson' line: put the links before the hashtags
        at = max((i for i, ln in enumerate(lines) if ln.strip()), default=len(lines) - 1)
        lines[at:at] = block + [""]
    else:
        lines[at + 1:at + 1] = block
    return "\n".join(lines)


def refresh_links(max_units=4000, dry_run=True):
    """Every long lesson's description gets clickable links to the previous and next question of its subject
    (only once that video is public), its playlist and the channel's playlists page.
    videos.update costs 50 units; stops before max_units. Returns a summary for the ledger."""
    import datetime as dt
    cfg = json.loads(Path(__file__).with_name("config.json").read_text()).get("playlists", {})
    ids = _lesson_ids()
    by_series = {}
    for ep, vid in ids.items():
        s, q = _series_q(ep)
        if s:
            by_series.setdefault(s, {})[q] = (ep, vid)
    tok = access_token()
    vids, live = list(ids.values()), {}
    for i in range(0, len(vids), 50):
        r, _ = _call("GET", f"{API}/videos?part=snippet,status&id={','.join(vids[i:i+50])}", tok)
        for v in r["items"]:
            live[v["id"]] = v
    units = (len(vids) + 49) // 50
    ch = next((v["snippet"]["channelId"] for v in live.values()), None)
    all_url = f"https://www.youtube.com/channel/{ch}/playlists" if ch else None
    public = {v for v, x in live.items() if x["status"].get("privacyStatus") == "public"}
    url = lambda v: f"https://youtu.be/{v}"  # noqa: E731
    updated, skipped = [], []
    for s, qs in sorted(by_series.items()):
        for q, (ep, vid) in sorted(qs.items()):
            v = live.get(vid)
            if not v:
                skipped.append(f"{ep}: not on the channel")
                continue
            prev = qs.get(q - 1, (None, None))[1]
            nxt = qs.get(q + 1, (None, None))[1]
            sn = v["snippet"]
            desc = link_block(sn.get("description", ""), url(prev) if prev in public else None,
                              url(nxt) if nxt in public else None, cfg.get(s), all_url)
            if desc == sn.get("description", ""):
                continue
            if len(desc) > 5000:
                skipped.append(f"{ep}: description would pass 5000 characters")
                continue
            if units + 50 > max_units:
                skipped.append(f"{ep}: left for the next run (quota)")
                continue
            body = {"id": vid, "snippet": {k: sn[k] for k in ("title", "categoryId", "tags", "defaultLanguage",
                                                                "defaultAudioLanguage") if k in sn}}
            body["snippet"]["description"] = desc
            if dry_run:
                updated.append(ep)
                print(f"--- {ep} ({vid})\n{desc}\n")
                continue
            try:
                _call("PUT", f"{API}/videos?part=snippet", tok, body)
                units += 50
                updated.append(ep)
            except SystemExit as e:
                skipped.append(f"{ep}: {str(e)[:160]}")
    return {"units": units, "updated": updated, "skipped": skipped,
            "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}


if __name__ == "__main__":
    if len(sys.argv) in (3, 4) and sys.argv[1] == "auth":
        auth(sys.argv[2], sys.argv[3] if len(sys.argv) == 4 else None)
    elif len(sys.argv) > 2 and sys.argv[1] == "ensure-playlists":
        print(json.dumps(ensure_playlists(sys.argv[2:], dry_run=False), ensure_ascii=False, indent=1))
    elif len(sys.argv) > 2 and sys.argv[1] == "covers":
        covers(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) > 1 and sys.argv[1] == "refresh-links":
        res = refresh_links(int(sys.argv[2]) if len(sys.argv) > 2 else 4000, dry_run="--dry-run" in sys.argv)
        print(json.dumps(res, ensure_ascii=False, indent=1))
        if "--dry-run" not in sys.argv and (res["updated"] or res["skipped"]):
            with Path(__file__).with_name("published.jsonl").open("a") as f:
                f.write(json.dumps({"ep": "_description_links", "target": "links", "ok": True, "result": {
                    "units": res["units"], "updated": len(res["updated"]), "skipped": res["skipped"][:20]},
                    "at": res["at"]}, ensure_ascii=False) + "\n")
    elif sys.argv[1:] == ["list"]:
        list_uploads()
        print("\nPlaylists:")
        list_playlists()
    else:
        sys.exit(__doc__)
