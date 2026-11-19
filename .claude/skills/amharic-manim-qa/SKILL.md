---
name: amharic-manim-qa
description: Produce 3Blue1Brown-style animated question-and-answer videos (Manim) narrated in Amharic for Ethiopian EUEE / ESSLCE students, as a YouTube 16:9 cut and a TikTok/Shorts 9:16 cut, with voice and picture in exact sync, using only free/open models. Use when asked to make, script, animate, narrate, re-render or extend an exam-question explainer video, or to add a new episode to edu-video/.
---

# Amharic Manim Q&A video pipeline

Everything lives in `edu-video/`. The pipeline is **audio-first**: narration is synthesized and
measured *before* any animation runs, and each animated beat is fitted to the measured length
of its voice cue. That one rule keeps picture and voice in sync.

```
script.json ──▶ tts_amharic.py ──▶ audio/*.wav + durations.json
                                         │
scenes.py (VoiceScene) ◀─────────────────┘  cue() blocks timed to the audio, subtitles + .srt from the same clock
     │ manim 1920x1080 / 1080x1920
     ▼
mix.py: music bed ducked under voice → loudnorm -14 LUFS / -1 dBTP → out/*.mp4
```

One command: `edu-video/pipeline/build.sh episodes/<ep> [draft]`.

## Public copy rule (owner's standing instruction)
Never put any of these in anything viewers see: titles, descriptions, pinned comments, captions, Telegram posts, channel or playlist text, thumbnails, or the video itself.
- where the questions came from (no Temari or any archive or website name)
- the Ministry of Education, EAES or any "not affiliated" line
- AI, the TTS model, or how the video was made
Keep source notes only in internal files (`script.json.source`, `question.md`, the series manifest).

## Free stack (no paid APIs)
| Job | Tool | License |
|---|---|---|
| Amharic voice | `african-low-resource/omnivoice-amharic` (OmniVoice, 612M, CPU OK, ~90 s/cue on 4 cores) | Apache-2.0 |
| Fallback voice | `facebook/mms-tts-amh` | CC-BY-NC (non-commercial only, no monetized channel) |
| Animation | Manim Community 0.22 + LaTeX | MIT |
| Ge'ez font | Noto Sans Ethiopic / Abyssinica SIL | OFL |
| Music + SFX | `pipeline/sound_design.py` (generated from code, Tizita pentatonic bed) | yours |
| Mix/master | ffmpeg sidechaincompress + 2-pass loudnorm | LGPL |

Network: the environment must allow `huggingface.co` and `us.aws.cdn.hf.co` (plus `cas-bridge.xethub.hf.co`);
set `HF_HUB_DISABLE_XET=1`. apt: `fonts-noto-core fonts-sil-abyssinica texlive-latex-extra texlive-science dvisvgm libpango1.0-dev sox`;
pip: `manim omnivoice soundfile librosa` and CPU torch.

## Making a new episode
1. **Pick a real past-paper item** (EUEE/UEE/ESSLCE). Record the source and year in `script.json.source`.
   Never invent statistics ("90 % fail"). Say "ብዙዎች" (many) instead.
2. **Solve it yourself first** and check the physics numerically. Choose concrete numbers for the animation
   (e.g. v₀ = 20 m/s) and say on screen that they are chosen for the demo when the question doesn't give them.
3. **Write `script.json`.** Copy `episodes/ep01_projectile_top/script.json`. Each cue has:
   - `sub`: on-screen Amharic subtitle. Technical terms stay in English/Latin (`acceleration`, `vₓ`, `v_y`, `g`).
     These words are colour-coded automatically.
   - `tts`: what the voice reads. Technical terms are **transliterated into Ge'ez** (አክስለሬሽን, ቬሎሲቲ, ግራቪቲ,
     ፕሮጀክታይል, ስሎፕ, ግራፍ). Numbers and units are **spelled out** (ሃያ ሜትር በሰከንድ ስኩዌር). Use `፣` and `።`,
     because the pauses they create become the phrase onsets the animation locks onto.
   - One idea per cue, 1–2 sentences, at most about 12 s. Short cues mean tighter sync.
   - `timelines.youtube` (about 2–3 min) and `timelines.tiktok` (≤ 60 s) list cue ids. Shared cues reuse the same audio.
4. **Story beats** (3b1b structure, proven retention):
   hook (first 2 s: the trap, as a question) → brand → read question + options → **pause & think countdown** →
   name the common wrong answer and why it's tempting → *experiment*: animate it, decompose vectors, live
   readouts → reveal at the key moment → "what if?" counterfactual (fun, wrong world) → second representation
   (graph) → key idea card → answer with ✓ → why the other options fail → exam tip → CTA.
   TikTok: same arc but hook2 → question → 3-2-1 → trap → animation → reveal → answer → CTA.
5. **Synthesize:** `python pipeline/tts_amharic.py episodes/<ep>`. It is cached per cue by text hash, so edit one
   cue and only that cue regenerates. `--only id1,id2` to redo a few, `--force` to redo all. The voice is designed once
   (`NARRATOR_VOICE="male, young adult, moderate pitch"`, seed 7), then cloned for every cue, so it stays the same person.
   Then run the **automatic listener**: `python pipeline/qa_asr.py episodes/<ep>`. An Amharic Whisper fine-tune
   (`chappM/whisper-amharic-small-v2`) transcribes every cue and scores character error rate against the `tts` text.
   It flags any cue above 0.35. EP01: all 31 cues passed, mean CER 0.088, worst 0.23 (long single utterances are re-heard in halves to avoid Whisper's early-stop false alarms). Regenerate flagged cues with another `NARRATOR_SEED`, or respell them.
6. **Animate** in `scenes.py`, subclassing `VoiceScene` (`pipeline/voicesync.py`):
   ```python
   with self.cue("vx") as c:                    # starts that cue's audio now, shows its subtitle
       self.play(Write(eq), run_time=c.t(0.35))  # 35 % of the cue's spoken length
       c.until(c.onset(1))                      # wait for the 2nd spoken phrase
       self.play(Indicate(eq), run_time=c.left(0.8))   # 80 % of what's left
   # exiting waits out the remaining audio, so picture never cuts the voice
   ```
   `subtitle=False` when the same words are already on screen (question card). `self.sfx("pop")` for accents.
   Wrap animations on mobjects with live counters in `self.frozen(mob, ...)`.
7. **Draft → look → fix → final.** `build.sh <ep> draft` renders 480p fast. Make a contact sheet and LOOK at it:
   `ffmpeg -i media/videos/scenes/480p15/YouTube.mp4 -vf "fps=1/5,scale=480:-1,tile=4x7" -frames:v 1 sheet.png`.
   The render log prints `sync drift`. It must say `none`; any listed cue has animations longer than its voice.
8. **Final:** `build.sh <ep>` → `out/<ep>/…_youtube_16x9.mp4`, `…_tiktok_9x16.mp4`, `…_youtube_am.srt`, `…_thumbnail.png`.
   The mix prints integrated LUFS (target −14) and true peak (≤ −1 dBFS).

## Series workflow (2018 E.C. Physics, Version 1: one episode per question, in order)
- **Manifest:** `edu-video/series/2018_ec_physics_v1.json` holds the exact question text (stem, options, key) copied
  verbatim from the source paper, plus each question's episode dir and status. Never paraphrase the exam
  wording on screen; the narrator translates and explains in Amharic. Solutions are always worked out
  independently (do not copy the archive's explanations).
- **Next question N:**
  1. Take Q N from the manifest. If it is in `missing_publicly`, ask the user for the booklet page (photo/PDF) first.
  2. Solve it and verify it numerically. If the key looks wrong or ambiguous, say so in `question.md` and in the video.
  3. `cp -r episodes/2018v1_q01_uniform_motion episodes/2018v1_qNN_<topic>`. Delete `audio/`, `durations.json` and `media/`.
     Rewrite `script.json` (`question` block verbatim from the manifest; cues; `next` cue announces Q N+1).
  4. In `scenes.py`, keep the YouTube/TikTok skeleton (kit beats: `build_question`, `beat_card_in`,
     `beat_highlight_word`, `beat_read_option`, `beat_countdown`, `beat_answer(key, verdicts)`, `beat_card`,
     `beat_next`, `beat_outro`) and replace only the **lab** beats with this question's physics.
  5. `pipeline/build.sh episodes/2018v1_qNN_<topic>`, then `qa_asr.py`, then contact sheets. Set the manifest status to `done`.
- **Shared kit:** `pipeline/qa_kit.py` (layout, safe zones, question card with word-wrap for the exact English text,
  "not" highlighting, ✓/✗ marks, ANSWER tag, cards, next-question card, CTA). Fix layout bugs there once, for all episodes.
- **One narrator for the whole series:** `assets/voice/narrator.wav` + `.txt` are cloned for every cue
  (`OWN_VOICE=1` to design a new one).

## Visual style rules
- Dark canvas `#0E1116`, **one colour per physical idea, everywhere** (picture, equations, subtitles):
  velocity green, vₓ blue, v_y red, acceleration/g yellow, wrong red, right green, brand violet.
- Show, then name: the vector appears before the word. Minimal on-screen text; let the narrator carry it.
- One new thing moves at a time. Fade/dim what is not being discussed.
- Live numeric readouts (DecimalNumber) beside any motion, so students *see* vₓ stay constant and v_y hit 0.
- Every claim gets a picture (e.g. stamp the yellow `a` arrow at 3 positions to *show* it is identical).

## Platform specs
- **YouTube:** 1920×1080, 30 fps, H.264 high, AAC 192k, −14 LUFS. Upload the Amharic `.srt` as CC. Chapters: first at 0:00,
  at least 3 chapters, each at least 10 s. Thumbnail 1280×720 with ≤ 4 big Amharic words plus the visual trap.
- **TikTok/Shorts:** 1080×1920, ≤ 60 s, hook in second one. Safe box: keep content within x 60–900 px, y 240–1440 px
  (right rail and bottom caption area are covered by the app UI). Captions are burned in, bold and large.

## Thumbnails + upload kit (every episode)
- `episodes/<ep>/thumbnails.py`: copy from Q1, change `QNO`/`TOPIC` and the circled exam line.
  - Render the three Test & Compare variants with `manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid`.
  - Render the Shorts/TikTok cover with `ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover`.
  - Rules:
    - Use a bright background, because dark thumbnails vanish in dark mode.
    - Keep to 4 words or fewer, in heavy type with a black outline.
    - Make a curiosity gap: circle the trap word and never show the answer.
    - Put the full-width yellow exam banner at the top ("YEAR ማትሪክ | ENTRANCE EXAM · subject | QN", from `exam_band()`) and leave the bottom-right empty for the duration stamp.
    - Check every variant at phone size (about 170 px wide).
- `out/<ep>/upload_kit.html`: copy from Q1 and replace the question, chapters (from `…_chapters.txt`), title, description, tags, pinned comment, Shorts/TikTok captions and Telegram post.
  - Title rules: search words first ("2018 ማትሪክ ፊዚክስ ጥያቄ N"), then the hook, then English keywords. Keep it under 70 characters.
  - Description rules: the first 2 lines are the hook plus keywords, then the verbatim question, timestamps, what you'll learn, next question and playlist. Add 8 hashtags; YouTube shows the first 3 above the title.
  - Publish it as an artifact with the PNGs as `files`.

## Quality gates (do not ship without)
- [ ] Physics answer verified
- [ ] `sync drift: none` for both cuts
- [ ] Contact sheet reviewed: no overlaps, nothing clipped, Ge'ez renders (no tofu boxes), TikTok inside safe box
- [ ] `qa_asr.py` passes (no cue flagged)
- [ ] Listen to a few cues: names of technical terms pronounced acceptably. If not, respell the `tts` field (not `sub`)
- [ ] LUFS ≈ −14, peak ≤ −1 dBTP
- [ ] Have an Amharic-speaking teacher proofread `sub` and `tts` before publishing
