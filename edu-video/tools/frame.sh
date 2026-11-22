#!/bin/bash
# Grab one full-resolution frame (optionally cropped) from a built cut, to check a detail the contact sheet is too small
# to show (an overline, a subscript, a tag edge).
#   tools/frame.sh EP SECONDS [yt|tt] [crop=w:h:x:y]   → prints the PNG path
cd "$(dirname "$0")/.."
ep=$(basename "$1"); t=$2; cut=${3:-yt}; crop=$4
f=out/$ep/${ep}_youtube_16x9.mp4; [ "$cut" = tt ] && f=out/$ep/${ep}_tiktok_9x16.mp4
o=/tmp/claude-0/-home-user-exp/6f15df28-a04e-55fb-8275-8e3b8f66717d/scratchpad/frames; mkdir -p $o
out=$o/${ep}_${cut}_${t}s.png
vf="scale=iw:ih"; [ -n "$crop" ] && vf="crop=${crop#crop=}"
ffmpeg -v error -ss "$t" -i "$f" -frames:v 1 -vf "$vf" -y "$out" && echo "$out"
