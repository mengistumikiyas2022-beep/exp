#!/usr/bin/env bash
# Queue episodes behind any build already running: one build at a time, in arrival order (flock).
#   tools/q.sh episodes/A [episodes/B ...]
cd "$(dirname "$0")/.."
exec 9>/tmp/edu_video_build.lock
flock 9
while pgrep -f "tools/build_queue.sh" >/dev/null; do sleep 30; done   # builds started before the lock existed
tools/build_queue.sh "$@"
