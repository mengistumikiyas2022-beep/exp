#!/bin/bash
# Block until the build queue logs a result (ok|FAIL) for an episode, then print it.
#   tools/wait_ep.sh 2017_economics_q04_sras_curve      (run in the background, long timeout)
Q=${QUEUE_LOG:-/tmp/claude-0/-home-user-exp/6f15df28-a04e-55fb-8275-8e3b8f66717d/scratchpad/queue.log}
ep=$(basename "$1")
until grep -A1 "=== $ep " "$Q" | grep -qE "^    (ok|FAIL)"; do sleep 60; done
grep -A1 "=== $ep " "$Q" | cut -c1-400
