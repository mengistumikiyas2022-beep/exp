# edu-video: animated Amharic exam-question explainers

3Blue1Brown-style Manim animations, narrated in Amharic by a free open model, for Ethiopian
EUEE / ESSLCE students. Each episode exports a **YouTube 16:9** cut and a **TikTok/Shorts 9:16** cut.
Both are synced to the narration by construction.

```
pipeline/
  sound_design.py   original SFX + Tizita-scale music bed, generated from code (royalty-free)
  tts_amharic.py    OmniVoice-Amharic (Apache-2.0): one designed narrator voice, cloned for every cue, cached
  voicesync.py      VoiceScene: audio-first cue() blocks, phrase-onset bookmarks, Amharic subtitles, .srt, chapters
  mix.py            music ducked under voice + 2-pass loudnorm to -14 LUFS, H.264/AAC export
  build.sh          whole episode in one command
episodes/ep01_projectile_top/
  question.md       source, answer, worked solution
  script.json       cue-by-cue Amharic: on-screen `sub` + spoken `tts`, YouTube/TikTok timelines, chapters
  scenes.py         YouTube, TikTok and Thumbnail scenes
  audio/            synthesized narration (+ durations.json)
out/ep01_projectile_top/   final MP4s, .srt, chapters, thumbnail
research/RESEARCH.md       3b1b + peers, production flow, platform specs, free tools
```

Run: `pipeline/build.sh episodes/ep01_projectile_top` (or add `draft` for a fast 480p preview).
How-to for new episodes is in the project skill `.claude/skills/amharic-manim-qa/SKILL.md`.
