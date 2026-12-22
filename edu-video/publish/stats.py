#!/usr/bin/env python3
"""Read-only channel numbers for ማትሪክ በዓይን: channel totals and every upload's views, likes, comments.
Writes stats.json and prints a table. Changes nothing on YouTube."""
import json
import sys
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtube as yt  # noqa: E402

tok = yt.access_token()
ch, _ = yt._call("GET", f"{yt.API}/channels?part=snippet,statistics,contentDetails,brandingSettings&mine=true", tok)
c = ch["items"][0]
out = {"channel": {"id": c["id"], "title": c["snippet"]["title"], "created": c["snippet"].get("publishedAt"),
                   "description": c["snippet"].get("description", ""), "stats": c["statistics"],
                   "keywords": c.get("brandingSettings", {}).get("channel", {}).get("keywords")}, "videos": []}
pl, page, ids = c["contentDetails"]["relatedPlaylists"]["uploads"], "", []
while True:
    r, _ = yt._call("GET", f"{yt.API}/playlistItems?part=contentDetails&maxResults=50&playlistId={pl}{page}", tok)
    ids += [it["contentDetails"]["videoId"] for it in r["items"]]
    if not r.get("nextPageToken"):
        break
    page = "&pageToken=" + r["nextPageToken"]
for i in range(0, len(ids), 50):
    r, _ = yt._call("GET", f"{yt.API}/videos?part=snippet,statistics,contentDetails,status&id={','.join(ids[i:i+50])}", tok)
    for v in r["items"]:
        out["videos"].append({"id": v["id"], "title": v["snippet"]["title"], "published": v["snippet"]["publishedAt"],
                              "privacy": v["status"]["privacyStatus"], "publishAt": v["status"].get("publishAt"),
                              "duration": v["contentDetails"]["duration"], "stats": v.get("statistics", {}),
                              "tags": v["snippet"].get("tags", [])[:15]})
# Analytics needs a scope the sign-in may not have; try, and say so if refused.
try:
    end = __import__("datetime").date.today().isoformat()
    req = (f"https://youtubeanalytics.googleapis.com/v2/reports?ids=channel==MINE&startDate=2026-01-01&endDate={end}"
           "&metrics=views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained"
           "&dimensions=video&sort=-views&maxResults=200")
    import urllib.request
    rq = urllib.request.Request(req, headers={"Authorization": f"Bearer {tok}"})
    with urllib.request.urlopen(rq) as resp:
        out["analytics_by_video"] = json.load(resp)
    for dim in ("insightTrafficSourceType", "day", "country", "ageGroup"):
        m = "views,estimatedMinutesWatched" if dim != "ageGroup" else "viewerPercentage"
        rq = urllib.request.Request(req.split("&metrics")[0] + f"&metrics={m}&dimensions={dim}", headers={"Authorization": f"Bearer {tok}"})
        with urllib.request.urlopen(rq) as resp:
            out[f"analytics_{dim}"] = json.load(resp)
except urllib.error.HTTPError as e:
    out["analytics_error"] = f"{e.code}: {e.read()[:300].decode(errors='replace')}"
except Exception as e:  # noqa: BLE001
    out["analytics_error"] = repr(e)[:300]
Path("stats.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
s = out["channel"]["stats"]
print("Channel:", out["channel"]["title"], s)
for v in sorted(out["videos"], key=lambda v: v["published"]):
    st = v["stats"]
    print(v["published"][:16], v["privacy"][:4], v["duration"], st.get("viewCount", "-"), st.get("likeCount", "-"),
          st.get("commentCount", "-"), v["id"], v["title"][:70])
print("analytics:", "ok" if "analytics_by_video" in out else out.get("analytics_error"))
print("customUrl:", c["snippet"].get("customUrl"))
for pid, title in yt.channel_playlists():
    print("playlist", pid, title)
