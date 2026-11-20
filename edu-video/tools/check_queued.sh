#!/bin/bash
# Dry-run (no frames) both cuts of every authored-but-unbuilt episode, to catch shared-kit changes that break them.
#   tools/check_queued.sh            → prints OK/BROKEN per episode; exit 1 if any is broken
cd "$(dirname "$0")/.."
bad=0
for ep in episodes/2017_*; do
  n=$(basename $ep)
  [ -f out/$n/${n}_tiktok_9x16.mp4 ] && [ out/$n/${n}_tiktok_9x16.mp4 -nt $ep/scenes.py ] && continue
  [ -f $ep/scenes.py ] || continue
  for cut in YouTube TikTok; do
    asp=""; [ $cut = TikTok ] && asp="9:16"
    if ! ( cd $ep && ASPECT=$asp timeout 600 nice -n 10 manim --dry_run scenes.py $cut > /tmp/edu_dry_${n}_${cut}.log 2>&1 ); then
      echo "BROKEN $n $cut: $(grep -E 'Error' /tmp/edu_dry_${n}_${cut}.log | tail -1)"; bad=1
    fi
  done
  [ $bad = 0 ] && echo "OK $n"
done
exit $bad
