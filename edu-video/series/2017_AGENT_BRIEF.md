# Brief: one 2017 E.C. EUEE episode (Question 1 of one subject)

Internal working note for episode agents. Never publish anything from this file.

You are authoring ONE episode of an Amharic-narrated, 3Blue1Brown-style animated Q&A series for Ethiopian
Grade 12 (matric / EUEE) students. The pipeline lives in `/home/user/exp/edu-video`. Read first, in this order:

1. `/home/user/exp/.claude/skills/amharic-manim-qa/SKILL.md`: the full pipeline, style rules, platform specs, quality gates.
2. The reference episode, which you copy and adapt: `episodes/2018v1_q02_distance_displacement/`
   (`script.json`, `scenes.py`, `thumbnails.py`, `kit.json`, `question.md`), plus its finished output
   `out/2018v1_q02_distance_displacement/` (look at the PNG thumbnails and `upload_kit.html`).
3. `pipeline/qa_kit.py` (the `QAScene` beats: `build_question`, `beat_card_in`, `beat_read_option`,
   `beat_countdown`, `beat_answer`, `beat_card`, `beat_next`, `beat_outro`, `phrase`, `mark`, `clear`, `frozen`) and
   `pipeline/voicesync.py` (the `cue()` timing API).
4. Your series manifest `series/<SID>.json` (exact question text, options, key) and `series/<SID>_playlist.json`.

## What you produce: `episodes/<EP>/` (EP = `<SID>_q01_<short_slug>`)
- `script.json`:
  - `question` holds `n`, `stem`, `options`, `key`. Copy them verbatim from the manifest, including the paper's own grammar and typos.
  - `cues` as `{id: {sub, tts}}`, `timelines.youtube`, `timelines.tiktok`, `chapters`. Same format as the reference.
  - Keep it lean: about 18–24 cues in total. Aim for a YouTube cut of about 2:00–3:00 and narration ≤ 55 s on the TikTok timeline. TikTok must be ≤ 60 s. Use dedicated short `tt_*` cues where needed. Check with `python tools/tt_budget.py episodes/<EP>` (must say OK) and `python tools/lint_script.py episodes/<EP>` (0 errors; fix warnings where you can).
  - Voice pitfalls seen so far (each cost a re-build): strings of one-word questions ("ኬቭ? ዴን?") get repeated or
    garbled — write one flowing sentence; long chemistry/English terms mid-sentence get dropped — keep them in short,
    plain sentences. `tools/lint_script.py` warns about the first.
  - Narration (`tts`) is Amharic. Technical terms are transliterated into Ge'ez script; numbers and units are spelled out in words; use `፣` and `።`.
  - Subtitles (`sub`) are Amharic with technical terms in English/Latin.
  - For English-subject or SAT questions, the English words being tested stay in English in `sub`. In `tts`, read them in Ge'ez transliteration.
  - The hook may contrast the answer with the trap as a question ("5/8 or 8/5?") but must not colour or single out
    the correct one (no green on the right answer before the reveal).
  - Story arc: hook (the trap, as a question) → brand → read the question and options → 3-2-1 pause → the tempting wrong answer → animated explanation → reveal → why the others fail → exam tip → **recap** → "next: Question N+1" → outro.
  - Recap (YouTube only): a `recap` cue of three short spoken phrases separated by `፣`/`።`, animated with
    `self.beat_recap(c, [line1, line2, line3])` (each line ≤ ~40 characters, Amharic with Latin terms).
- Reusing audio: after writing `script.json`, run `python tools/reuse_audio.py episodes/<EP>`. It copies every cue whose
  `tts` text is identical to an already-voiced cue in any episode (wav + its durations.json entry, cache hash intact).
  Reuse saves about 2 minutes of CPU per cue, so keep stock lines (pause, lab, outro, tt_pause, next, tt_cta) word-for-word
  identical to earlier episodes. `python tools/stock_lines.py` lists every voiced stock line with how many episodes share it:
  copy the most-shared wording (for `next`/`tt_cta` pick the line for YOUR next question number). Never hand-edit durations.json.
- `scenes.py`: subclass `QAScene` (`class Q01(QAScene)`).
  - Set `BADGE = "EUEE 2017 E.C. · <Subject> · Q1"`, `CHANNEL = "ማትሪክ በዓይን"` and `TAGLINE = "Matric Q&A you can SEE · EUEE prep"`.
  - Define `class YouTube(Q01)` and `class TikTok(Q01)`, a `VERDICT` dict, and at the bottom `from thumbnails import ThumbTrap as Thumbnail`.
  - The animation must actually *show* the idea, not just display text:
    - a lever with effort/load arrows
    - a molecule or glass-making furnace
    - a graph of y = a·x^n versus a^x
    - an Ethiopia map or timeline
    - a supply/demand diagram
    - an analogy diagram, and so on
  - One colour per idea. Live readouts where something changes.
  - Portrait (`ASPECT=9:16`) layout must stay inside the safe box defined in `qa_kit.L`.
- `build_question` now typesets `$…$` maths in stems and options itself — don't override it for maths.
- Shared helpers in `qa_kit` (use them, don't copy them): `tex_line()` / `texwrap(text, width, size, hl=(...))` for
  text with `$inline maths$` (maths never breaks, `hl` phrases coloured and in `.hl`), `self.at(c, "word")` = seconds
  into the cue where the narrator says that word (for `c.until(...)`), `self.beat_recap(c, lines)`, and after the answer reveal `self.beat_why_wrong(c, {"A": "short reason", ...})`
  (one chip per wrong option, one spoken phrase each) or `self.row_chip(i, content)` for custom chips; pass `cover=0.6` when the options are full sentences.
  Live numbers: `self.readout("F_B", tracker, "N")` (digits stay in front of boxes). To remove things mid-scene use `self.drop(a, b, ...)` (fades out and removes leftover wrapper groups too).
  These beats advance on each spoken pause: in their cue's `tts`, separate items with `።`/`፣` and use no extra commas
  inside an item, or they step forward too early.
- `thumbnails.py`: copy the reference and change the `exam_band` to year 2017 and your subject (Amharic · English), keeping the red `Q1` tag. Provide:
  - `ThumbTrap`, `ThumbVersus` and `ThumbGrid` at 1280×720
  - `ShortsCover` at 9:16
  - ≤ 4 big words, bright gradient, curiosity gap, NEVER show the answer, keep the bottom-right corner empty.
- `kit.json`: same keys as the reference, plus `"series": "<SID>"` and `"n": 1`.
  - Fill every field for this subject: 3 titles (Amharic search words first: "2017 ማትሪክ <subject>"), `desc_hook`, `learn` bullets, `next` ("ጥያቄ 2"), hashtags, tags (≤ 450 characters total), pinned comment, poll text and options, reply, Shorts title and description, TikTok caption, Telegram post.
  - `topic_title` (short English topic) and `playlist_hook` (short Amharic hook).
  - `thumbs` list exactly like the reference (img names thumb_A_trap.png / thumb_B_versus.png / thumb_C_grid.png / shorts_cover.png).
- `question.md`: internal solution notes. Include the verbatim question, your own full solution, why each wrong option fails, and the numbers you chose for the animation.
  - **Answer check:** if the manifest key is missing, or you disagree with it, or the wording is ambiguous, write a clear `## ⚠️ Answer check` section with your reasoning and confidence.

## Hard rules
- **Public-copy rule (owner's standing instruction).** Nothing public may ever mention:
  - the question source (kehulum, temari, any website or archive)
  - the Ministry of Education, EAES, NEAEA
  - "not affiliated" style disclaimers
  - AI, TTS, or how the video was made
  This applies to everything in `kit.json`, every `sub` and `tts`, every on-screen text and every thumbnail. `pipeline/make_kit.py` will refuse banned words; don't rely on it.
- **Answers.** Solve the question yourself; the manifest key is a third-party key, not gospel. Social-science papers have NO key, so you must determine the answer.
  - If the question is genuinely ambiguous, still pick the best answer.
  - Make the video explain why (honestly, e.g. "the textbook definition is …").
  - Flag it in `question.md` and in your final report.
- **Images.** If the question has an `[IMG:url]` figure, download it (kehulum.com is reachable) into your episode folder, look at it with the Read tool, and redraw the figure in Manim. Don't paste the image into the video.
- **CPU is shared by about 9 agents on 4 cores.**
  - Do NOT run `pipeline/tts_amharic.py`, `pipeline/qa_asr.py` or `pipeline/build.sh`. The orchestrator runs TTS and the final builds one episode at a time.
  - You MAY run fast draft renders, which estimate cue lengths from the text:
    `cd episodes/<EP> && manim -ql --media_dir /tmp/claude-0/-home-user-exp/6f15df28-a04e-55fb-8275-8e3b8f66717d/scratchpad/drafts/<EP> scenes.py YouTube`
    and `ASPECT=9:16 manim -ql -r 540,960 --media_dir <same> scenes.py TikTok`.
  - Thumbnails: `manim -s -r 1280,720 --media_dir <same> thumbnails.py ThumbTrap ThumbVersus ThumbGrid` and `ASPECT=9:16 manim -s -r 1080,1920 --media_dir <same> thumbnails.py ShortsCover`.
  - Always use your own media_dir, never the episode's `media/`. After your last edit, if you have no renders left,
    run `manim --dry_run --media_dir <same> scenes.py YouTube` (and TikTok): it renders no frames but still prints the sync drift. Scale any
    fixed sequence of plays at the end of a cue to `c.left()` instead of hard-coding run_times. Render each at most 3 times. Check the log says `sync drift ... none` and has no `[qa_kit] WARNING` lines.
  - Make a contact sheet with ffmpeg (`fps=1/5,scale=480:-1,tile=4x6`) and LOOK at it with Read: no overlaps, nothing clipped, Ge'ez renders, TikTok inside the safe box, the answer never visible before the reveal.
- **Short maths options** ("$20$ and $6$", "$\sqrt{29}$") are drawn big by `build_question` itself now — do not add a
  local `enlarge_opts` (that doubled the size).
- **Questions with a figure** (stem contains `[IMG:…]`): never show, download or reference the original image or its URL. The
  orchestrator describes the figure in your prompt (exact axes, ticks, key points); redraw it yourself in Manim (Axes/shapes),
  put it in the question card, and strip the `[IMG:…]` placeholder from everything shown and spoken.
- **Shell pitfall (twice now):** a shell variable is NOT kept between your Bash calls. Define it in the same command that
  uses it, e.g. `D=/tmp/q05_$$; mkdir -p $D; manim ... --media_dir $D/m > $D/tt1.log 2>&1`. An unset `$D` writes to `/tt1.log` at the
  filesystem root, which you then cannot delete. Prefer literal /tmp paths.
- **Thumbnails:** keep the bottom-right ~20 % × 16 % of every 1280×720 thumbnail empty (YouTube's duration stamp). The ThumbGrid
  template copied between episodes put tile D there — scale the 2×2 tiles to `top − bottom − 1.75` and align them to the top.
  Check with `python tools/thumb_check.py <your thumbnail pngs>`.
- Render YouTube and TikTok drafts into **separate** media dirs (`/tmp/x/yt`, `/tmp/x/tt`): two renders sharing one media dir race
  on the text cache (missing .svg).
- Before reporting, run `python tools/scene_lint.py episodes/<EP>` (static checks for the pitfalls below) and fix every WARN.
- **Never grow a word that sits inside a line of text** (`Indicate(word)` default scale 1.2, `.animate.scale(…)` on a stem
  word): it runs into its neighbours ("wordcontentas", "Themagnetic fieldcreated"). Use `Indicate(word, scale_factor=1)`,
  `Circumscribe(word)` or a colour flash; the kit's `beat_highlight_word` already does a box + wiggle.
- **Manim pitfalls (each cost an agent a render):** `Indicate`/`LaggedStart` over the children of an `always_redraw` group
  leaves stale copies on stage — indicate the whole group inside `self.frozen(...)`. Animating a box's stroke with `.animate`
  lifts it above text that has no z-index — give labels drawn on boxes `set_z_index(5)`.
- **Manim pitfall:** never assign `.color = …` on a VGroup/group (it silently recolours every child, e.g. labels vanish into
  their pillar). Call `set_color` on the exact parts you mean, or keep the colour in your own variable.
- **Do not edit shared files:** `pipeline/*`, `series/*.json`, other episodes, the reference episode. Put any helpers inside your own `scenes.py` / `thumbnails.py`. If you think the shared kit needs a change, say so in your report.
- Do not commit or push; the orchestrator does that.

## Final report (your last message, ≤ 200 words)
- EP folder name, the answer letter you chose, and whether it matches the manifest key (or "no key").
- Any ⚠️ about the question or answer.
- Cue count, estimated YouTube/TikTok narration lengths, and whether the drafts showed `sync drift: none`.
- Which audio files you reused.
- Anything the orchestrator must fix in shared code.
