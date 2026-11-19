#!/usr/bin/env bash
# One command, whole episode:  pipeline/build.sh episodes/ep01_projectile_top [draft]
#   0 sound design  ->  1 Amharic TTS (audio-first)  ->  2 Manim render 16:9 + 9:16 (synced to audio)
#   ->  3 duck music + loudnorm -14 LUFS  ->  4 thumbnail + SRT  ->  out/
set -euo pipefail
cd "$(dirname "$0")/.."
EP=${1:?episode dir}; MODE=${2:-final}
NAME=$(basename "$EP"); OUT=out/$NAME; MEDIA=$EP/media
mkdir -p "$OUT"
export HF_HUB_DISABLE_XET=1   # plain LFS download path for the TTS weights

[ -f assets/music/bed_tizita.wav ] || python pipeline/sound_design.py
python pipeline/tts_amharic.py "$EP"

if [ "$MODE" = draft ]; then Q=(-ql); RY=(); RT=(-r 540,960); else Q=(--fps 30); RY=(-r 1920,1080); RT=(-r 1080,1920); fi
if [ -z "${SKIP_RENDER:-}" ]; then   # SKIP_RENDER=1 resumes from the mix with the renders already in media/
  ( cd "$EP" && manim "${Q[@]}" "${RY[@]}" --media_dir media scenes.py YouTube )
  ( cd "$EP" && ASPECT=9:16 manim "${Q[@]}" "${RT[@]}" --media_dir media scenes.py TikTok )
fi
# the episode's own Thumbnail scene, unless thumbnails.py provides the variants (variant A doubles as _thumbnail.png)
[ -f "$EP/thumbnails.py" ] || ( cd "$EP" && manim -s -r 1280,720 --media_dir media scenes.py Thumbnail )

YT=$(find "$MEDIA/videos" -name YouTube.mp4 -newer "$EP/scenes.py" | head -1)
TT=$(find "$MEDIA/videos" -name TikTok.mp4 -newer "$EP/scenes.py" | head -1)
python pipeline/mix.py "$YT" "$OUT/${NAME}_youtube_16x9.mp4"
python pipeline/mix.py "$TT" "$OUT/${NAME}_tiktok_9x16.mp4"
cp "$MEDIA/YouTube.srt" "$OUT/${NAME}_youtube_am.srt"; cp "$MEDIA/chapters.txt" "$OUT/${NAME}_youtube_chapters.txt"
[ -f "$EP/thumbnails.py" ] || cp "$(find "$MEDIA/images" -name 'Thumbnail*.png' | head -1)" "$OUT/${NAME}_thumbnail.png"
if [ -f "$EP/thumbnails.py" ]; then   # 3 Test & Compare thumbnails + 9:16 cover
  ( cd "$EP" && manim -s -r 1280,720 --media_dir media thumbnails.py ThumbTrap ThumbVersus ThumbGrid \
      && ASPECT=9:16 manim -s -r 1080,1920 --media_dir media thumbnails.py ShortsCover )
  for v in ThumbTrap:thumb_A_trap ThumbVersus:thumb_B_versus ThumbGrid:thumb_C_grid ShortsCover:shorts_cover_9x16; do
    cp "$(find "$MEDIA/images" -name "${v%%:*}_*.png" | head -1)" "$OUT/${NAME}_${v##*:}.png"; done
  cp "$OUT/${NAME}_thumb_A_trap.png" "$OUT/${NAME}_thumbnail.png"
fi
[ -f "$EP/kit.json" ] && python pipeline/make_kit.py "$EP"
ls -la "$OUT"
