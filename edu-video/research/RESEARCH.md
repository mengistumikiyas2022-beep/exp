# Research: Amharic 3Blue1Brown-style Physics Q&A Videos (EUEE / Grade 12)

*Compiled 2026-11-18. Pixel numbers and loudness targets come from third-party guides; check them against a live upload before locking templates.*

## 1. Why 3Blue1Brown works
- **Visuals first, explanation built around them.** Grant Sanderson describes his method as putting the visuals first and letting the explanation form around them. He says this started with *Essence of Linear Algebra* [1][2].
- **"Discover, don't tell."** He gives motivation before explanation. He poses a puzzle and lets viewers rebuild the idea so they feel they could have found it themselves [1][3][4]. For us, open each Q&A with the exam question, ask "what would you try?", then animate the attempt.
- **Consistent colour coding.** Each quantity keeps one colour on screen and in equations (for example v = yellow, F = red, m = blue). Manim's `MathTex` with `tex_to_color_map` / `set_color_by_tex` makes this easy. *This is an observed convention; no primary source states it as a rule.*
- **Little on-screen text.** Narration carries the words and the screen shows only the equation or diagram being discussed. This matters more for us because Ge'ez glyphs render small on phones.
- **Calm pacing.** Animations run 1–3 s with pauses after key reveals. Transforms (`TransformMatchingTex`) show that one equation *becomes* another instead of cutting to it.
- **Music.** Gentle piano scores by **Vincent Rubinetti**, released as *The Music of 3Blue1Brown* [5][6]. They are copyrighted, and his repo explains how they may be used [7]. Use free tracks with a similar mood (§4).
- **Manim CE vs ManimGL.** ManimGL (`manimlib`, `manimgl`) is Grant's own fast-moving version with interactive OpenGL preview. **Manim Community Edition** (`from manim import *`) is a 2020 fork that is better documented and tested, and it has the plugin ecosystem, including manim-voiceover. The two are **not code-compatible** [8][9]. → **Use Manim CE.**
- **Summer of Math Exposition (SoME).** An open contest run by Grant and James Schloss. SoME1 (2021) drew 1,300+ entries, and later rounds ran through SoME4 (2025) [10][11]. Its winners are a good library of what works for independent creators.

## 2. Peers worth studying (one technique each)
| Creator | What to borrow |
|---|---|
| Reducible | Manim-based CS explainers; clear "problem → naive try → insight" arcs |
| Mathologer | Builds excitement with a "too-good-to-be-true" claim, then proves it visually |
| Veritasium | Opens on a misconception, gets the viewer to commit to a wrong answer, then resolves it. Ideal for exam traps |
| minutephysics | Hand-drawn, ultra-compressed explanations; proves a 60–120 s physics explanation works |
| Kurzgesagt | Flat vector style, strong colour palette, sound design under every motion |
| The Organic Chemistry Tutor | Plain worked examples, one problem per video, exam-like. Very high search traffic and the closest to EUEE intent |
| Physics Girl | Real demos and on-camera curiosity; cut to physical intuition |
| Khan Academy | Short single-concept videos with a voice that "thinks aloud" |
| Flammable Maths | Personality and humour keep long derivations watchable |
| Zach Star | Applies concepts to engineering and real careers ("why this matters") |
| Welch Labs | Long series that build a concept step by step from first principles |
| Primer | Simulations instead of equations; lets viewers watch a system evolve |
| SoME winners | Indie Manim and other animation styles; see the results pages [10][11] |
| Short-form physics (e.g. @physicsfun, minutephysics Shorts, Veritasium Shorts) | One surprising visual in the first second, loopable endings |

**Ethiopian / Amharic entrance-exam channels** (lightly verified; check before citing):
- **Elevate Tutorial**: Telegram https://t.me/s/ElevateTutorial. Posts Grade 9–12 notes, EUEE solutions and physics practice. Its YouTube channel shows up only through a mirror site, so the link is *unverified* [12].
- **Natville tutor**: Telegram https://t.me/s/natvilletutor. Announced a Grade 12 physics series on YouTube in 2024; language *unverified* [13].
- **"Ethiopian Education"**: free Grade 7/9/11 physics playlists listed on Class Central [14] (*unverified* channel URL).
- **DeskTutor**: Telegram https://t.me/s/DeskTutor, with TikTok and YouTube links [15].
- **Entrance-prep Telegram groups** (@entrance_zone, @g12_new_carriculum_short_notes). Many are in Amharic and paid [16].
- **Gap:** I found no Amharic channel making animated, Manim-quality physics explainers. Telegram is where students gather, so post vertical cuts and PDFs of the worked solutions there.

## 3. Production flow
**Script → VO → animation → sync → edit → captions → export**
1. **Script** (Amharic, with physics terms in English or SI where students know them): Hook question → "think first" pause → visual solution → exam shortcut or trap → recap. Write one `with self.voiceover(...)` block per beat.
2. **Voiceover, audio first.** With **manim-voiceover**, the TTS clip is generated (and cached) *before* the animation and drives the timing:
   ```python
   with self.voiceover(text='ፍጥነቱ <bookmark mark="v"/> ...') as tracker:
       self.play(Create(arrow), run_time=tracker.duration)
       self.wait_until_bookmark("v"); self.play(Indicate(v_label))
   ```
   `tracker.duration` gives the clip length, `get_remaining_duration()` the time left, and `wait_until_bookmark` / `time_until_bookmark` sync to a word [17][18]. Bookmarks need word boundaries from the speech service; with a custom Amharic TTS, add a SpeechService wrapper and get word times by forced alignment (e.g. Whisper or MMS alignment). Fallback: split sentences into separate voiceover blocks. Known bug: "no bookmark" errors when alignment fails [19].
3. **Animation:** Manim CE. Render landscape (`-r 1920,1080`) and vertical (`-r 1080,1920`) from the same scene code. Set `config.frame_width/height` from the target aspect ratio and lay out with a layout helper, not hard-coded coordinates.
4. **Edit/mix:** ffmpeg. Lay music under the VO at about −20 to −25 dB, with sidechain ducking (`sidechaincompress`) and short SFX on reveals.
5. **Captions:** generate SRT/ASS from the TTS segment timings, styled with an Ethiopic font, and burn them in with `ffmpeg -vf "subtitles=cap.ass:fontsdir=fonts/"`. For YouTube, also upload the SRT as a separate caption track (searchable and accessible).
6. **Loudness:** target **−14 LUFS integrated, −1 dBTP, LRA 11** with two-pass `loudnorm`. Pass 1 uses `print_format=json` to measure; pass 2 feeds the `measured_*` values back in [20][21]. YouTube turns loud audio down but does not boost quiet audio, so −14 is the safe target. *Most sources are secondary.*

**TikTok / Shorts (9:16, 1080×1920, 30 or 60 fps, H.264, AAC)**
- **Hook in the first 1–2 s:** put the exam question on screen right away ("ይህን ጥያቄ በ30 ሰከንድ መፍታት ትችላለህ?"), with motion from frame 1 and no logo intro.
- 30–60 s, one idea per video; a loop-friendly ending that returns to the question; captions always on.
- **Safe zones** (estimates; TikTok's UI changes): keep clear about **top 150–240 px**, **bottom 480–660 px** (caption, username, music bar), and **right 120–180 px** (like/comment/share column). Conservative usable box: about **x 60–900, y 240–1440** (≈840×1200). Put equations in the top-middle third [22][23][24].

**YouTube landscape (1920×1080)**
- 4–10 min for a group of related exam problems. **Chapters:** the first timestamp must be `0:00`, there must be at least 3 chapters, and each must be at least 10 s long [25]. Use one chapter per question.
- **Thumbnail** (1280×720): one bold visual from the animation, at most 3–4 large Amharic words, a face or arrow for attention, high contrast on a dark 3b1b-style background, and an "EUEE" or year tag.
- End with a recap card and point to the Telegram channel for PDFs.

## 4. Free / open tools
**Amharic TTS**
- **OmniVoice-Amharic**: a fine-tune of k2-fsa/OmniVoice with zero-shot voice cloning, trained on about 331 h (including WaxalNLP). The card lists Apache-2.0. The HF page is `Lab-et/omnivoice-amharic`, but the card's snippet loads `african-low-resource/omnivoice-amharic`; check which repo is canonical. Subjective evaluation is still pending, and the base model warns of instability for low-resource languages [26][27]. → **Best first choice; can clone one consistent narrator voice.**
- **facebook/mms-tts-amh**: a VITS model, small and fast on CPU. **CC-BY-NC-4.0, non-commercial**, so it cannot be used on a monetized channel [28][29]. Fine for prototyping.
- Others: `gabar-tech/cosyvoice2-amharic` (check the license), and the VITS fine-tuning recipe `ylacombe/finetune-hf-vits` for training our own voice on licensed data [26][29].
- Ethiopic text needs number and abbreviation normalisation before TTS (e.g. "9.8 m/s²" spelled out in Amharic words).

**Music:** YouTube Audio Library (free for YouTube; check the attribution column, and it is not cleared for TikTok); Pixabay Music (Pixabay Content License, free commercial use, no attribution); Free Music Archive and ccMixter (CC-BY tracks only); Kevin MacLeod / incompetech (CC-BY 4.0, credit required). On TikTok, the in-app Commercial Music Library is the safe option.
**SFX:** Pixabay Sound Effects, freesound.org (filter for CC0 / CC-BY), Sonniss GDC bundles (royalty-free), and short sounds you synthesise yourself.
**Fonts (Ge'ez):** **Noto Sans Ethiopic** (OFL-1.1, multiple weights; use for captions and UI) [30]; **Abyssinica SIL** (OFL, regular weight only, full Unicode Ethiopic coverage; good for a traditional serif look) [31][32]; also Noto Serif Ethiopic. In Manim, put Amharic in `Text(..., font="Noto Sans Ethiopic")` (Pango) and **not** in `MathTex`. Keep LaTeX for the maths only. Pass `fontsdir` when burning captions with ffmpeg.
**Other:** ffmpeg (loudnorm, subtitles, sidechaincompress), Whisper / MMS forced alignment for word timings, Inkscape for SVG assets, and DaVinci Resolve (free) if manual editing is needed.

## Sources
1. https://iaps.info/2025/01/22/exploring-the-path-of-3blue1brown-a-conversation-with-grant-sanderson/
2. https://www.stanforddaily.com/2020/01/24/3blue1brown-creator-grant-sanderson-15-talks-engaging-with-math-using-stories-and-visuals
3. https://www.antoinebuteau.com/lessons-from-grant-sanderson/
4. https://karpathy.ai/lexicap/0064-small.html
5. https://www.3blue1brown.com/about
6. https://vincerubinetti.bandcamp.com
7. https://www.github.com/vincerubinetti/using-the-music-of-3blue1brown
8. https://blog-quantumsketch.pages.dev/manim-ce-vs-manimgl/
9. https://docs.manim.community / https://3b1b.github.io/manim
10. https://www.3blue1brown.com/blog/some1-results ; https://www.3blue1brown.com/blog/some2
11. https://3blue1brown.substack.com/p/some3-results ; https://3blue1brown.substack.com/p/some4-prizes
12. https://t.me/s/ElevateTutorial/1042
13. https://t.me/s/natvilletutor/41
14. https://www.classcentral.com/course/youtube-grade-11-physics-unit-2-vector-91243
15. https://t.me/s/DeskTutor
16. https://telagon.io/zh/c/@entrance_zone
17. https://voiceover.manim.community/en/stable/quickstart.html
18. https://voiceover.manim.community/en/stable/api.html
19. https://www.github.com/ManimCommunity/manim-voiceover/issues/75
20. https://dev.to/javidjamae/ffmpeg-loudnorm-filter-ebu-r128-loudness-normalization-guide-15d4
21. https://convertintomp4.com/blog/how-to-convert-audio-for-youtube
22. https://www.socialync.io/tools/safe-zones/tiktok
23. https://www.poster.ly/tools/tiktok-safe-zone-checker
24. https://rightblogger.com/blog/tiktok-safe-zone-template
25. https://adaptlypost.com/blog/youtube-chapters-requirements
26. https://huggingface.co/Lab-et/omnivoice-amharic
27. https://blog.brightcoding.dev/2026/09/02/k2-fsaomnivoice-600-language-tts-with-voice-cloning
28. https://huggingface.co/facebook/mms-tts-amh
29. https://github.com/ylacombe/finetune-hf-vits
30. https://fontsource.org/fonts/noto-sans-ethiopic/about
31. https://github.com/dyacob/font-abyssinica
32. https://fontsource.org/fonts/abyssinica-sil/about
