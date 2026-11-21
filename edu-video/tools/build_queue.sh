#!/usr/bin/env bash
# Build episodes one at a time (TTS and renders are CPU-bound; parallel runs only slow each other down).
#   tools/build_queue.sh episodes/A episodes/B ...      logs -> out/<ep>/build.log
cd "$(dirname "$0")/.."
export HF_HUB_DISABLE_XET=1
for EP in "$@"; do
  NAME=$(basename "$EP"); mkdir -p "out/$NAME"; LOG="out/$NAME/build.log"
  echo "=== $NAME  $(date +%T)"
  { python tools/reuse_audio.py "$EP"; nice -n -5 python pipeline/tts_amharic.py "$EP" && nice -n -5 python pipeline/qa_asr.py "$EP" && pipeline/build.sh "$EP"; } > "$LOG" 2>&1 \
    && echo "    ok   $(date +%T)  $(grep -E 'sync drift|mean CER|\[mix\]' "$LOG" | tr '\n' ' ' | cut -c1-400)" \
    || echo "    FAIL $(date +%T)  see $LOG"
done
