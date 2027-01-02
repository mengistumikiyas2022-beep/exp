# Production loop — 2017 matric series

Internal working note. Never publish anything from this file.

## Each iteration
1. **Status.** `tail -5 $SCRATCH/queue.log` and `pgrep -af "q.sh|build_queue"`. If the container restarted, re-queue any episode
   that has `episodes/<EP>/` but no `out/<EP>/*_tiktok_9x16.mp4` (`setsid nohup tools/q.sh episodes/<EP> >> $SCRATCH/queue.log 2>&1 < /dev/null &`).
2. **Finish what built.** For each newly finished episode: `tools/finish_episode.sh <SID> <EP> <n> $SCRATCH/sheets`
   (gates: ASR clean, no sync drift, TikTok ≤ 59.5 s). On an ASR flag: add `"seed": 11` (then 13, 17…) to the flagged cue
   in script.json, or respell its `tts`, and re-queue (if a second seed fails on the SAME words, the wording is the
   problem: rephrase into shorter, plainer sentences instead of trying more seeds) the episode with tools/q.sh (only that cue is re-voiced). LOOK at both contact sheets and thumb A. Then publish
   `out/<EP>/upload_kit.html` (files img/thumb_A_trap.png, thumb_B_versus.png, thumb_C_grid.png, shorts_cover.png),
   SendUserFile the two MP4s, the srt, thumb A, the Shorts cover and the playlist cover, run
   `python tools/record_kit.py EP <kit url>` (records the URL + rebuilds the catalogue), republish the catalogue, commit + push.
   After every 10 episodes: `python tools/make_playlists_kit.py` and republish the playlists artifact.
3. **Keep the queue fed.** At most 2 episodes waiting to build. If fewer, spawn authoring agents (general-purpose, background)
   for the next subjects in the rotation, each with `series/2017_AGENT_BRIEF.md` + the "Quality bar" below + the current
   best reference episode. Agents draft-render only; the orchestrator queues the build when the agent reports.
4. **One upgrade.** Take the top item of the backlog (or something the last contact sheets showed), implement it in the
   shared kit / tools / skill, test it with a draft render, log it below. Upgrades to `pipeline/*` must not break
   already-authored episodes: run `tools/check_queued.sh` after every pipeline change, and keep shared method
   signatures backward compatible (episodes override them locally).
5. Schedule the next wake-up (agent/build notifications wake the loop earlier).

## Rotation and next question
physics → chemistry → biology → maths_natural → maths_social → english → sat → economics → geography → history, then n+1.
Next n per subject = smallest question without `"status": "done"` and without an `episodes/2017_<subj>_q<NN>_*` folder.

## Quality bar (raise it every iteration)
- **Hook in 2 s** with a visual question, not text. The trap is shown, not told.
- **Show the mechanism**: a real diagram that moves (waves oscillating, electrons flowing, curves drawn, maps), live readouts,
  one colour per idea, the counterfactual "what if" world.
- **Playfulness**: little surprises (a wrong answer that visibly breaks, a "pop" when the idea clicks, a quick recap card),
  but never clutter. One new thing moves at a time.
- **Speech**: short cues (≤ 12 s), natural Amharic; respell any term the ASR mishears (see `pipeline/lexicon.md` once it exists).
- **Explanation**: why the tempting answer is tempting, why each wrong option fails, a one-line exam rule to remember.
- **Public-copy rule**: nothing public mentions sources/websites, the Ministry/EAES/NEAEA, AI/TTS, or how videos are made.

- **Right answer, always** (Mike, 2026-12-14): every video teaches the answer that is actually correct, checked
  against reliable references (textbook, worked reasoning), never just the published key. Where the published key
  differs, the video and description say so plainly ("some answer keys say X, but…"), without naming the source.
- **Never-ending review** (Mike, 2026-12-14): each cycle re-reviews and improves what is already made and what is
  scheduled (answers, explanations, thumbnails, titles, descriptions, playlists, schedule, ads) and logs the fixes
  here. Nothing is ever "final".

## Upgrade backlog (top = next)
1. Shared pronunciation lexicon (`pipeline/lexicon.md` + automatic respelling in tts_amharic.py) built from ASR mishears.
3. Mascot reactions: the brand dial logo blinks/nods on correct reveal and shakes on the trap (playfulness, consistent identity).
4. Subtle animated background (slow drifting grid/particles at 4 % opacity) behind every scene.
8. `[IMG:]` stems in `build_question` natively, plus a 2×2 grid option layout that beat_answer and
   the ✗ chips understand (maths episodes override locally; TikTok option text ends up small).
10. `beat_answer` should restore the dimmed rows' opacity/colour afterwards; shared `pulse()` (Indicate repaints filled chips).
13a. Shared icon set (rope, shirt, stocking, switch, pan, window…) + 2×2 "property → use" card grid.
11d. `readout()`: Indicate on a live readout crashes when the digit count changes mid-play (pulse the label instead).
13. Shared Ethiopia map helper (`EthMap`, lat/lon → scene `ll()`): the outline is copied in 3 episodes.
13b. Shared `readout()` (DecimalNumber digits drop to z-index 0 on every set_value and hide behind boxes; re-set it) / `gear()` helpers for maths "machine" explanations.
14. Scene clock in qa_kit: `.animate`/FadeIn on mobjects with updaters freezes them; a shared clock ValueTracker fixes waves.

- Backlog: a runtime warning when an episode assigns `.color = …` on a VGroup (do it between builds; the brief rule is in).

- Backlog: promote History Q4's `GeoMap`/`china_map(w, center)` (lon/lat window map in its thumbnails.py) to a shared map helper.

- Backlog: promote Chemistry Q5's `Particles` box (gas/solid, collision flashes, piston) to the shared kit for gas-law/kinetics episodes.
- Backlog: `readout()` sans-serif digit option (digits look small/serif beside Amharic labels).

- Backlog: promote Biology Q5's nutrient meter (labelled bars, particles flying to a bar, per-row tick, "n / 4" counter) to the kit.

- Backlog: promote Maths natural Q5's fraction machine (`build_machine`, `feed`, `shelve`, `beat_jam`) for number-classification questions.

- Backlog: promote English Q5's substitution machine (sentence slot, option tags, live fit meter) and parametric `face(w)` (fresh→haggard) to the kit for every "closest in meaning / as used in ¶X" question (English + SAT).

- Backlog: a shared "closest in meaning" kit: SAT Q5's meter/tile/fly + English Q5's substitution machine + parametric face.

- Backlog: kit `regroup()` (parts added one by one via GrowArrow / LaggedStart / child Transform stay on stage after the parent group is faded — Physics Q6 fixed locally) and an `arc_arrow` helper.

- Backlog: `beat_why_wrong` chips over the shared part of options when every row is full (Chemistry Q6 local `beat_why`); `readout` trailing-label alignment as digits change; Indicate on groups with a BackgroundRectangle recolours the plate.

- Backlog: promote Biology Q6's `GutMap` / `villus()` (gut.py) for later digestion questions.

- Backlog: 2×2 rule grid with option tokens for two-part options (Economics Q6: claim ✓/✗ per cell, "half right breaks").

- Re-render candidates (published, minor brief glitch where an episode scaled a stem word ×1.2, words touch for <1 s): Geography Q5, English Q6, Physics Q6. Re-render only if the user asks.

- Backlog: promote HornMap (4th copy of map code) and a numberless `meter()` progress bar to the kit.

- Backlog: `readout(label_font="sans")` (labels are serif MathTex; Physics Q7 worked around it). Promote Physics Q7's `Lattice` / `Slab` (semiconductor lattice, drifting carriers) for Q8 onward.

## Upgrade log
- 2026-11-22 · `clear()`: updater-driven / always_redraw objects are swapped for a frozen snapshot before the fade (FadeOut
  on a live always_redraw Arrow crashed Chemistry Q7's draft). Brief: separate media dirs per cut (shared dir raced on the
  text cache).
- 2026-11-22 · `tools/build_times.py`: per-episode build minutes from the queue log, the recent median and an ETA for
  the queue — tells when to start the next author so a script is ready just as a build slot frees.
- 2026-11-22 · `tools/thumb_check.py`: measures the bottom-right duration-stamp corner of each thumbnail. Found the grid
  thumbnail (ThumbGrid, copied across episodes) covered there in 50 of 58 episodes; fixed the template rule in the brief,
  patched History Q6 before its build, and `finish_episode.sh` now warns. (Grid is thumbnail C — A is the default upload.)
- 2026-11-22 · `tools/scene_lint.py`: static checks on an episode's scenes.py (growing a stem word via Indicate/scale,
  `.color =` on groups). Run by `check_queued.sh` and required in the brief before an author reports. First sweep found the
  pattern in many built episodes (History Q2–Q5 …) — explains the occasional "words touch" frame; new episodes are clean.
- 2026-11-22 · Traced the last "words run together" glitch (English Q6 "wordcontentas") with full-res frames to an
  episode's own `Indicate(stem_word)` (default ×1.2). Brief rule: never scale a word that sits in a line — Circumscribe,
  colour flash or `scale_factor=1` instead.
- 2026-11-22 · Brief: two more Manim pitfalls from Economics Q6 (Indicate on always_redraw children leaves ghosts;
  `.animate` stroke changes lift boxes over un-indexed labels), so the next author avoids both without a wasted render.
- 2026-11-22 · `status.sh` shows how long the current build has run and which step it is in (tts / asr / render YouTube|TikTok /
  mix), so a stuck step is visible at a glance instead of inferred from ps.
- 2026-11-22 · `build_question`: one-word ALL-CAPS stems (SAT synonym items: PHONEY, THEFT) get the section instruction
  natively — a SYNONYM chip, "Choose the word closest in meaning to:" and the word big — instead of a bare word card.
- 2026-11-22 · `build_question`: a highlight phrase that wraps over a line break ("small | intestine" in 9:16) falls back to
  word-by-word matching instead of silently highlighting nothing; with the per-line boxes each piece gets its own box.
- 2026-11-22 · `build_question`: found why short maths options stayed small (three episodes enlarged them locally): TeX
  at a given font size draws ~30 % smaller than Pango text, so ×1.8 only matched a plain row (measured 0.39 vs 0.41).
  Short bare-maths options now ×2.2 (×2.5 looked oversized beside the stem in a test still), longer maths options ×1.4 — they read as the big answers they are.
- 2026-11-22 · Brief + playbook: figure questions (`[IMG:…]` stems, first one Maths natural Q6) — the orchestrator views the
  figure privately and describes it exactly; the author redraws it in Manim and strips the placeholder. No original image is
  ever shown or linked.
- 2026-11-22 · `readout()`: a unit starting with °, %, ′ or ″ sits tight against the number ("θ = 90°", not "90 °"); degree
  and prime signs ride at the top of the digits like printed text.
- 2026-11-22 · `beat_highlight_word`: no size pulse at all (×1.1 still ran "magnetic field" into its neighbours in Physics
  Q6); the box draws on and wiggles, the word itself stays put.
- 2026-11-22 · `texwrap`: a closing bracket (or !) after a maths span glues to it, so "(Atomic number of $O = 8$)" no
  longer renders with a stray space before ")" — and never wraps onto a line of its own.
- 2026-11-22 · `tools/teacher_check.py` → `series/TEACHER_CHECK.md`: every episode's ⚠️ Answer check gathered in one
  review list (episode, the answer the video teaches, the nuance) so a teacher can confirm them in one sitting.
- 2026-11-22 · `beat_highlight_word` pulse ×1.1 instead of ×1.25: the bigger pulse swallowed the spaces next to the word
  for a moment ("aboutshort-run equilibriumin", "eatsonly", "haggardas" on contact sheets); the box + wiggle carry the emphasis.
- 2026-11-22 · `beat_highlight_word` draws one box per stem line the highlight sits on, so a wrapped phrase
  ("in | common", History Q5) no longer gets one box spanning both full lines.
- 2026-11-22 · `mix.py` true-peak guard re-trims anything above -1.5 dBFS (was -1.2): SAT Q5's YouTube cut landed at
  -1.2, a hair from the -1.0 gate; the wider margin keeps every cut clearly inside the platform limit.
- 2026-11-22 · `beat_answer` border tag: capped at 0.28 tall and lifted to sit mostly above the row's top edge, so it
  dips only into padding, never into a two-line option's first line (Economics Q5 9:16 "…of aggregate").
- 2026-11-22 · `tools/frame.sh EP SECONDS [yt|tt] [w:h:x:y]`: full-resolution (optionally cropped) frame from a built cut,
  for details the contact sheet can't show (used to confirm Maths social Q5's 0.(25) overline survived in the stem).
- 2026-11-22 · Brief: shell pitfall rule (shell variables don't persist between agent Bash calls; an unset `$D` put
  `/tt1.log` at the filesystem root in Physics Q5 and SAT Q5). Literal /tmp paths, defined in the same command.
- 2026-11-22 · `finish_episode.sh` ends with `status.sh`, so every finish shows what is building/queued and flags any
  authored episode not yet queued — the check now happens without having to remember it.
- 2026-11-22 · `tools/status.sh`: building / queued / authored-but-NOT-queued at a glance. Maths natural Q5 sat authored
  but unqueued and the machine idled; run status.sh after every finish so that can't recur.
- 2026-11-22 · `finish_episode.sh` ends by printing ready-to-paste KIT / FILES / SEND / SHEETS lines (absolute paths) for the
  kit publish and the file delivery, so no path is retyped (and none mistyped) per episode.
- 2026-11-21 · `tools/record_kit.py EP URL`: records the published kit URL and rebuilds the catalogue in one step
  (replaces an inline python edit of kit_urls.json + a separate make_catalog run each episode).
- 2026-11-21 · `wait_ep.sh` follows an episode's LATEST build: when a re-queued q.sh is pending it waits for the new
  result instead of returning the earlier FAIL at once (History Q4 re-voice). Fixed same night: it first also counted
  the *running* build as a re-queue and never fired (Physics Q5); now it waits for a new build only when the latest logged one
  already has a result.
- 2026-11-21 · `beat_highlight_word`: the stem highlight box hugs the word horizontally (0.03 per side instead of 0.08),
  so it no longer touches the next word ("good governance|of" in Geography Q4).
- 2026-11-21 · `tools/stock_lines.py`: lists every voiced stock line (pause, outro, next, tt_cta, answer …) with how many
  episodes share it, so authors copy the exact wording and `reuse_audio` skips the TTS (≈2 CPU-min saved per cue).
- 2026-11-21 · `beat_answer`: when the option text runs under the ANSWER tag, the tag now rides on the row's top border
  (smaller, opaque plate) instead of covering the answer's own last words ("Hwang Ho Vall…", "…positive x-axis").
  First seen live in Economics Q4's TikTok; verify on its contact sheet.
- 2026-11-21 · `tools/wait_ep.sh EP`: one reusable build waiter (matches the exact episode name, so a prefix like
  `q04` can never catch a sibling's result), replacing hand-typed until-loops.
- 2026-11-21 · Brief: new Manim pitfall rule, no `.color = …` on groups (it recoloured a Geography Q4 draft's pillar labels
  into their pillars); authors get it from the start instead of finding it in a render.
- 2026-11-21 · `check_queued.sh`: skips the episode being built, dry-runs into a scratch media dir (never an episode's
  `media/` mid-build), reports each episode separately (one failure no longer hid the rest) and calls a timeout SLOW, not BROKEN.
- 2026-11-21 · Brief: the dry-run sync check now passes `--media_dir <own dir>`, so agents' checks never write into an
  episode's `media/` (which the build uses) and need no clean-up.
- 2026-11-21 · `build_queue.sh` runs TTS and the ASR check at nice -5 (agents' drafts run at nice 15): a heavy draft render
  had stretched one Maths Q4 cue from ~100 s to 1,404 s; the build now keeps priority over drafts.
- 2026-11-21 · `tex_line`/`texwrap`/`build_question`: formula-only maths spans ($HNO_3$, $V_2O_5$, $Pt$, $CuO$) are set
  upright (\mathrm) as chemistry is written; maths variables ($A$, $f(x)$, $x^2$) stay italic.
- 2026-11-21 · `build_question`: stems with a matrix are split into one block per sentence (the matrix no longer squeezes
  the text into one tiny line), and any short bare-maths answer (−11, 7π, 1/4 …) is drawn ~45 % larger.
- 2026-11-21 · Peak guard margin: mix.py now re-trims at > -1.2 dBFS (to about -1.5), because a re-measurement can
  read 0.1 dB hotter than mix.py's own (Chemistry Q4 TikTok passed mix.py at -1.0 and failed the gate at -0.9).
- 2026-11-21 · `build_question`: fraction answers are typeset as display fractions (`\dfrac`) and bare-fraction
  options are drawn ~45 % larger, so "1/4 · 8/5 · 5/8 · 1/2" style options are readable on a phone.
- 2026-11-21 · `build_question` typesets `$…$` stems and options natively (texwrap; highlight phrases still coloured);
  texwrap never strands trailing punctuation and shrinks an unbreakable maths span instead of overflowing its row.
  Maths/chemistry episodes no longer need a local `_build_question` override.
- 2026-11-21 · `build_queue.sh` runs `tools/reuse_audio.py` right before TTS, so stock lines voiced by the episode just
  ahead in the queue (e.g. a new round's "question N+1" next/tt_cta) are reused instead of re-synthesised.
- 2026-11-21 · `clear()` / `drop()` skip the FadeOut for objects with no points (an always_redraw arrow switched off)
  instead of crashing with "has no points"; they are just removed.
- 2026-11-21 · Peak guard: `mix.py` re-trims the audio (video copied) when AAC encoding pushes the true peak over
  -1 dBFS, and `finish_episode.sh` now fails on any cut above -1 dBFS (Economics Q3 TikTok was -0.5 → fixed to -1.4).
- 2026-11-21 · `tools/make_catalog.py` → out/catalog/index.html (published as the "Matric Episode Catalogue" artifact):
  every built episode with answer, paper-key status, teacher-check flag, lengths and upload-kit link. Add each new kit
  URL to `series/kit_urls.json`, rerun, republish (same file path / artifact URL).
- 2026-11-21 · Orchestrator now dry-runs (`manim --dry_run`, no frames, ~1 min) any episode whose agent reports an
  unrendered last fix, before queueing. SAT Q3 still drifted 0.28 s; its tail now scales to `c.left()` so it fits
  real audio too. Lesson for briefs: budget fixed-length tails against `c.left()`, don't hard-code run_times.
- 2026-11-21 · `beat_answer`: the ANSWER tag ALWAYS sits inside the answer's own row (scaled to the row, on an opaque
  plate over the end of its own text when needed) — it can no longer hang over a neighbouring option in either aspect.
- 2026-11-21 · `tex_line`: the space after a highlighted phrase is kept (TeX swallowed it: "productsis"), and spaced
  phrases are highlighted when tex_line is called directly (only texwrap handled them before).
- 2026-11-21 · `qa_kit.find_all(line, word)` (every match, ligature-aware) and `readout()` with an empty label.
- 2026-11-21 · `tools/lint_script.py <EP>`: pre-TTS check — banned public terms, Latin letters/digits left in `tts`,
  cues over ~12 s or over 3 sentences, timeline/cue mismatches. Agents run it before reporting.
- 2026-11-21 · QAScene warns at render time when an episode assigns an attribute that shadows a kit method
  (`self.card = …`), so the mistake shows in the first draft log instead of as a crash later.
- 2026-11-20 · qa_kit honours a portrait `-r 540,960` for TikTok drafts (was always 1080×1920): ~4× fewer pixels per
  agent draft render. Final builds still pass `-r 1080,1920` explicitly.
- 2026-11-20 · `QAScene.readout(label, tracker, unit)`: live number display bound to a ValueTracker whose digits keep
  their z-index on every update (DecimalNumber drops them to 0 and they hid behind boxes in Physics Q3).
- 2026-11-20 · `tools/check_queued.sh`: dry-runs both cuts of every authored-but-unbuilt episode. Run it after ANY change to
  `pipeline/*` — the why-wrong `cover=` change broke Economics Q2's local row_chip override (fixed: kit now calls the
  old signature when cover is unused; Economics Q2 re-queued).
- 2026-11-20 · `tools/tt_budget.py <EP>`: TikTok narration budget from real or estimated cue lengths; when over,
  names the cues to shorten (tt_* first). Agents run it before reporting; finish gate failures point to it.
- 2026-11-20 · Per-cue `"seed"` in script.json cues (tts_amharic.py): re-voices one ASR-flagged cue with a new sample
  while every other cue stays cached (a global NARRATOR_SEED change would re-voice the whole episode). Used on SAT Q2 `whynot`.
- 2026-11-20 · `QAScene.drop(*mobs)`: fade out and truly remove mobjects plus any wrapper group left on stage by
  LaggedStart/VGroup, so leftovers never reappear in later scenes (Geography Q2's bug).
- 2026-11-20 · `row_chip(..., cover=0.6)` / `beat_why_wrong(..., cover=0.6)`: readable chips on full-sentence options
  (rows stay dimmed under them); beat_why_wrong fades an ANSWER tag that hangs outside its row first (tested 16:9 + 9:16).
- 2026-11-20 · `wrap()`: lone punctuation (`:` `=` `—` `→`) is glued to its neighbours so lines never end/start with it,
  and `break_at=";"` (used by build_question) splits analogy stems at the semicolon. Fixes the Q1 "____ :" / "Computer" break.
- 2026-11-20 · `QAScene.row_chip(i, content)` + `beat_why_wrong(c, {"A": reason, ...})`: a short "why it's wrong" chip
  lands inside each wrong row, one per spoken phrase, never over the option text (tested 16:9 + 9:16 on SAT Q1).
- 2026-11-20 · `qa_kit.tex_line()/texwrap()` (LaTeX text wrap with highlight phrases) and `QAScene.at(c, word)` moved
  into the shared kit (5 episodes had copies); brief points authors at them.
- 2026-11-20 · `QAScene.beat_recap(c, lines)`: animated 3-line recap card, each line ticked with a popping check on its
  spoken phrase. YouTube cuts should use it in a `recap` cue right after the exam tip (tested 16:9 + 9:16).
- 2026-11-20 · Round stroke joints for every VMobject (patched once in `voicesync.py`): thick text outlines on thumbnails
  no longer grow miter spikes. Re-rendered and republished the Physics Q2 and Maths (Natural) Q1 thumbnails.
- 2026-11-20 · `tools/reuse_audio.py`: copies identical-text cues (wav + hashed durations entry) from any voiced episode;
  the agent brief now uses it instead of hand-copying.
- 2026-11-20 · `beat_answer`: the ANSWER tag now sits inside the correct row when there is room, instead of straddling
  the row above (checked on a SAT Q1 draft).
- 2026-11-20 · Draft length estimate in `voicesync.py` 0.085 → 0.155 s/char (median of 244 real cues), so drafts now
  predict the real cut length and TikTok overruns show up before the hour-long voice build.
- 2026-11-20 · `tools/finish_episode.sh`: one-command finish with hard quality gates (ASR, sync drift, TikTok length),
  contact sheets, status/cover update and kit image staging.
- 2026-11-20 · `qa_kit.lat()` renders Latin text without ligatures and `find_word()` indexes ligature-free text directly,
  so highlights never drift on words like "finds"/"fleeing".
- 2027-01-02 · Advanced features on (Mike's screenshot): descriptions now carry clickable ⏮️ previous / ⏭️ next question
  links (only once that video is public), the series playlist and the channel's playlists page
  (`youtube.py refresh-links`, run after every upload run within the day's API quota and on a push of publish/links.txt);
  a lesson's Short links its full lesson. Proposal `proposals/2027-01-03_lesson_shorts.json`: 72 lesson Shorts,
  6 a day, waiting on Mike's yes. A/B testing (Test & compare) and a Short's Related video are Studio-only (no API).
