#!/usr/bin/env python3
"""TikTok sender for ማትሪክ በዓይን: puts the finished 9:16 video in Mike's TikTok inbox. Standard library only.

He finishes each post in the TikTok app (caption is pre-filled where TikTok allows; otherwise paste it).
This uses the Content Posting API "upload" flow (scope video.upload). Direct posting to a public account
needs TikTok to audit the app, and TikTok's guidelines turn down tools made only for your own accounts.

One-time, on Mike's Mac, after he makes a TikTok developer app (see SETUP.md):
    python3 publish/tiktok.py auth-url      -> open the printed link, log in, copy the `code` from the address bar
    python3 publish/tiktok.py exchange CODE -> prints the refresh token to put in GitHub secrets

Env: TT_CLIENT_KEY, TT_CLIENT_SECRET, TT_REDIRECT_URI, TT_REFRESH_TOKEN.
"""
import json
import math
import os
import secrets
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUTH = "https://www.tiktok.com/v2/auth/authorize/"
TOKEN = "https://open.tiktokapis.com/v2/oauth/token/"
INIT = "https://open.tiktokapis.com/v2/post/publish/inbox/video/init/"
STATUS = "https://open.tiktokapis.com/v2/post/publish/status/fetch/"
USER = "https://open.tiktokapis.com/v2/user/info/?fields=open_id,display_name"
CHUNK = 10_000_000  # TikTok: 5-64 MB chunks; a file under 64 MB may go as one chunk


def _req(method, url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raise SystemExit(f"TikTok {method} {url.split('?')[0]} -> {e.code}: {e.read()[:600].decode(errors='replace')}")


def _token(form):
    return _req("POST", TOKEN, urllib.parse.urlencode(form).encode(),
                {"Content-Type": "application/x-www-form-urlencoded"})


def auth_url():
    print(AUTH + "?" + urllib.parse.urlencode(dict(
        client_key=os.environ["TT_CLIENT_KEY"], scope="user.info.basic,video.upload", response_type="code",
        redirect_uri=os.environ["TT_REDIRECT_URI"], state=secrets.token_urlsafe(8))))


def exchange(code):
    t = _token(dict(client_key=os.environ["TT_CLIENT_KEY"], client_secret=os.environ["TT_CLIENT_SECRET"],
                    code=urllib.parse.unquote(code), grant_type="authorization_code",
                    redirect_uri=os.environ["TT_REDIRECT_URI"]))
    if "refresh_token" not in t:
        raise SystemExit(f"TikTok said: {t}")
    print("Add as GitHub secret TT_REFRESH_TOKEN (good for about a year):\n", t["refresh_token"])


def access_token():
    t = _token(dict(client_key=os.environ["TT_CLIENT_KEY"], client_secret=os.environ["TT_CLIENT_SECRET"],
                    grant_type="refresh_token", refresh_token=os.environ["TT_REFRESH_TOKEN"]))
    if t.get("refresh_token") and t["refresh_token"] != os.environ["TT_REFRESH_TOKEN"]:
        print("::warning::TikTok issued a new refresh token; update the TT_REFRESH_TOKEN secret before it expires.")
    if "access_token" not in t:
        raise SystemExit(f"TikTok didn't accept the keys: {t.get('error_description') or t.get('error') or t}")
    return t["access_token"]


def whoami():
    """Checks the keys: prints the TikTok account they post to, or what TikTok refused."""
    r = _req("GET", USER, headers={"Authorization": f"Bearer {access_token()}"})
    u = r.get("data", {}).get("user", {})
    if not u:
        raise SystemExit(f"TikTok said: {r.get('error')}")
    print("Connected to TikTok account:", u.get("display_name"))


def chunks(size):
    if size <= 64_000_000:
        return size, 1
    n = math.floor(size / CHUNK)  # TikTok folds the remainder into the last chunk
    return CHUNK, n


def send(part, dry_run=True):
    """Upload one video to the TikTok inbox. Returns {"publish_id"} or the dry-run request."""
    f = ROOT / part["file"]
    size = f.stat().st_size
    chunk, count = chunks(size)
    body = {"source_info": {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": chunk, "total_chunk_count": count}}
    if dry_run:
        return {"dry_run": {"POST": INIT, "body": body, "file": part["file"], "caption_to_paste": part["caption"]}}
    tok = access_token()
    r = _req("POST", INIT, json.dumps(body).encode(),
             {"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8"})
    if r.get("error", {}).get("code") not in (None, "ok"):
        raise SystemExit(f"TikTok init refused: {r['error']}")
    url, pid = r["data"]["upload_url"], r["data"]["publish_id"]
    data = f.read_bytes()
    for i in range(count):
        start = i * chunk
        end = size if i == count - 1 else start + chunk
        _req("PUT", url, data[start:end], {"Content-Type": "video/mp4", "Content-Length": str(end - start),
                                           "Content-Range": f"bytes {start}-{end - 1}/{size}"})
    st = _req("POST", STATUS, json.dumps({"publish_id": pid}).encode(),
              {"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8"})
    return {"publish_id": pid, "status": st.get("data", {}).get("status"), "caption_to_paste": part["caption"]}


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["auth-url"]:
        auth_url()
    elif a == ["whoami"]:
        whoami()
    elif len(a) == 2 and a[0] == "exchange":
        exchange(a[1])
    else:
        sys.exit(__doc__)
