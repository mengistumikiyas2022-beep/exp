#!/bin/bash
# Pipeline status at a glance: what is building, what is queued, and authored episodes NOT yet queued (so none is forgotten).
cd "$(dirname "$0")/.."
Q=${QUEUE_LOG:-/tmp/claude-0/-home-user-exp/6f15df28-a04e-55fb-8275-8e3b8f66717d/scratchpad/queue.log}
last=$(tail -1 "$Q"); case "$last" in "=== "*) echo "BUILDING  ${last#=== }";; *) echo "BUILDING  (idle)";; esac
for ep in episodes/2017_*; do
  n=$(basename $ep); [ -f $ep/scenes.py ] || continue
  [ -f out/$n/${n}_tiktok_9x16.mp4 ] && [ out/$n/${n}_tiktok_9x16.mp4 -nt $ep/scenes.py ] && continue
  case "$last" in "=== $n "*) continue;; esac
  if pgrep -f "q.sh episodes/$n" >/dev/null; then echo "QUEUED    $n"; else echo "NOT QUEUED $n   <-- tools/q.sh episodes/$n"; fi
done
