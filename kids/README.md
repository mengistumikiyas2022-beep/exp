# Chombe Kids

Amharic learning cartoons for little children, starring **Chombe** (a fluffy blue monster)
and **Bubu** (a kid goat). Everything is made from code and free, open tools, and every file
lives in this branch, so nothing is lost when a cloud computer goes away.

```
pipeline/
  art.py      characters, props and scenery, drawn with cairo (original art)
  sound.py    original music bed (Tizita major pentatonic) and sound effects
  tts.py      Amharic voices with OmniVoice-Amharic (Apache-2.0); one designed voice per character
  qa_asr.py   automatic listener: flags lines the voice said badly
  build.py    timeline -> voice track -> animation (lip-synced) -> mix -> MP4 + thumbnail
  short.py    tall 1080x1920 Short cut from the episode (the letter run)
episodes/<id>/
  script.json lines (Amharic + English), voices, and the scene timeline
  audio/      narration made on GitHub (+ durations.json, qa_asr.json)
assets/       fonts (OFL), voices, music, sfx
queue.txt     episodes to narrate and render on GitHub
```

How an episode is made:
1. Write `episodes/<id>/script.json`.
2. Preview locally with `python kids/pipeline/build.py kids/episodes/<id> --draft` (estimated timing).
3. Add `<id>` to `queue.txt` and push. The `chombe-kids` workflow makes the voice, checks it,
   saves it here, renders 1080p and attaches the video to the release `chombe-<id>`.
4. Nothing is posted. Uploading to YouTube waits for Mike's yes.

Fonts: Noto Sans Ethiopic and Fredoka, both under the SIL Open Font License.
