#!/bin/bash
# After a build: gate checks, contact sheets, mark the question done, re-render the playlist cover, stage kit images.
#   tools/finish_episode.sh <series_id> <episode_name> <n> [sheet_dir]
# Exits non-zero (and changes nothing) if a quality gate fails.
set -e
cd "$(dirname "$0")/.."
SID=$1; EP=$2; N=$3; SHEETS=${4:-/tmp/edu_sheets}; mkdir -p "$SHEETS"
O=out/$EP; LOG=$O/build.log
fail(){ echo "GATE FAIL: $*"; exit 1; }
grep -q "flagged: none" $LOG || fail "ASR flagged cues"
[ $(grep -c "sync drift (animation longer than voice): none" $LOG) -ge 2 ] || fail "sync drift"
TT=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/${EP}_tiktok_9x16.mp4)
python3 -c "import sys; sys.exit(0 if float('$TT') <= 59.5 else 1)" || fail "TikTok ${TT}s > 59.5s (python tools/tt_budget.py episodes/$EP names the cues to shorten)"
ffmpeg -loglevel error -y -i $O/${EP}_youtube_16x9.mp4 -vf "fps=1/5,scale=320:-1,tile=6x7" -frames:v 1 $SHEETS/${EP}_yt.png
ffmpeg -loglevel error -y -i $O/${EP}_tiktok_9x16.mp4 -vf "fps=1/3,scale=180:-1,tile=9x2" -frames:v 1 $SHEETS/${EP}_tt.png
python3 - "$SID" "$N" <<'PY'
import json,sys
p=f"series/{sys.argv[1]}.json"; d=json.load(open(p))
for q in d["questions"]:
    if q["n"]==int(sys.argv[2]): q["status"]="done"
json.dump(d,open(p,"w"),ensure_ascii=False,indent=2)
PY
( cd series && SERIES=$SID nice manim -s -r 1280,720 --media_dir /tmp/edu_cover_$SID -o ${SID}_cover playlist_cover.py PlaylistCover >/dev/null 2>&1 \
  && cp "$(find /tmp/edu_cover_$SID -name "${SID}_cover*.png" | head -1)" ${SID}_playlist_cover.png )
mkdir -p $O/img
for t in thumb_A_trap thumb_B_versus thumb_C_grid; do cp $O/${EP}_$t.png $O/img/$t.png; done
cp $O/${EP}_shorts_cover_9x16.png $O/img/shorts_cover.png
python3 - "$O/${EP}_youtube_16x9.mp4" "$O/${EP}_tiktok_9x16.mp4" <<'PY' || fail "true peak above -1 dBFS (re-run pipeline/mix.py on the render)"
import re, subprocess, sys
for f in sys.argv[1:]:
    v = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", v)[-1])
    if tp > -1.0:
        print(f"{f}: true peak {tp} dBFS"); sys.exit(1)
PY
grep -E "\[mix\]" $LOG | sed 's/.*_\(youtube\|tiktok\)/\1/' | cut -c1-90
echo "TikTok ${TT}s · sheets in $SHEETS · OK"
# Ready-to-paste publish/send lists (absolute paths) for the kit artifact and the file delivery.
A=$(cd $O && pwd)
echo "KIT  $A/upload_kit.html"
echo "FILES {\"img/thumb_A_trap.png\": \"$A/img/thumb_A_trap.png\", \"img/thumb_B_versus.png\": \"$A/img/thumb_B_versus.png\", \"img/thumb_C_grid.png\": \"$A/img/thumb_C_grid.png\", \"img/shorts_cover.png\": \"$A/img/shorts_cover.png\"}"
echo "SEND [\"$A/${EP}_youtube_16x9.mp4\", \"$A/${EP}_tiktok_9x16.mp4\", \"$A/${EP}_youtube_am.srt\", \"$A/${EP}_thumb_A_trap.png\", \"$A/${EP}_shorts_cover_9x16.png\", \"$(cd series && pwd)/${SID}_playlist_cover.png\"]"
echo "SHEETS $SHEETS/${EP}_yt.png $SHEETS/${EP}_tt.png"
python3 tools/thumb_check.py $O/${EP}_thumb_*.png || echo "(thumbnail corner warning: not fatal — fix in the next episode's template)"
echo "--- queue ---"; "$(dirname "$0")/status.sh" || true
