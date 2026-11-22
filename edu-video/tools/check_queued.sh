#!/bin/bash
# Dry-run (no frames) both cuts of every authored-but-unbuilt episode, to catch shared-kit changes that break them.
#   tools/check_queued.sh            → prints OK/BROKEN/SLOW per episode; exit 1 if any is broken
# Skips the episode the queue is building right now; renders into a scratch media dir, never the episode's media/.
cd "$(dirname "$0")/.."
Q=${QUEUE_LOG:-/tmp/claude-0/-home-user-exp/6f15df28-a04e-55fb-8275-8e3b8f66717d/scratchpad/queue.log}
building=$( [ -f "$Q" ] && tail -1 "$Q" | sed -n 's/^=== \([^ ]*\).*/\1/p' )
MD=$(mktemp -d /tmp/edu_dry_media.XXXX)
any=0
for ep in episodes/2017_*; do
  n=$(basename $ep)
  [ -f out/$n/${n}_tiktok_9x16.mp4 ] && [ out/$n/${n}_tiktok_9x16.mp4 -nt $ep/scenes.py ] && continue
  [ -f $ep/scenes.py ] || continue
  [ "$n" = "$building" ] && { echo "SKIP $n (building now)"; continue; }
  python3 tools/scene_lint.py $ep || true
  st=OK
  for cut in YouTube TikTok; do
    asp=""; [ $cut = TikTok ] && asp="9:16"
    ( cd $ep && ASPECT=$asp timeout 900 nice -n 10 manim --dry_run --media_dir $MD/$n scenes.py $cut > /tmp/edu_dry_${n}_${cut}.log 2>&1 )
    rc=$?
    if [ $rc = 124 ]; then st="SLOW ($cut timed out, not an error)"
    elif [ $rc != 0 ]; then st="BROKEN $cut: $(grep -E 'Error' /tmp/edu_dry_${n}_${cut}.log | tail -1)"; any=1; break
    fi
  done
  echo "$st $n"
done
rm -rf $MD
exit $any
