#!/bin/bash
# Block until the build queue logs a result (ok|FAIL) for an episode's LATEST build, then print it.
#   tools/wait_ep.sh 2017_economics_q04_sras_curve      (run in the background, long timeout)
# Re-queued episodes: if a q.sh for the episode is still waiting/running, it waits for that new build's result,
# not the earlier FAIL already in the log.
Q=${QUEUE_LOG:-/tmp/claude-0/-home-user-exp/6f15df28-a04e-55fb-8275-8e3b8f66717d/scratchpad/queue.log}
ep=$(basename "$1")
last() { awk -v e="=== $ep " 'index($0,e)==1{b=$0; r=""; next} b!="" && r=="" && /^    (ok|FAIL)/{r=$0} END{print b; print r}' "$Q"; }
n0=$(grep -c "^=== $ep " "$Q")
need=$n0; [ "$need" -lt 1 ] && need=1
# Only when the latest logged build already has a result AND another q.sh for it is queued, wait for that next one.
if [ "$n0" -ge 1 ] && last | tail -1 | grep -qE "^    (ok|FAIL)" && pgrep -f "q.sh episodes/$ep" >/dev/null; then need=$((n0 + 1)); fi
until [ "$(grep -c "^=== $ep " "$Q")" -ge "$need" ] && last | tail -1 | grep -qE "^    (ok|FAIL)"; do sleep 60; done
last | cut -c1-400
