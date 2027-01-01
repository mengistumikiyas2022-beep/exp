# Clipper

Turns a long video (a campaign's source footage, a podcast, a stream) into finished 9:16 clips for YouTube Shorts
and TikTok. Everything runs on GitHub Actions in this public repo, so it costs nothing. Nothing here posts.

## Flow

1. **Job**: Claude writes `clipping/jobs/<name>.json` for a campaign source and pushes it to `claude/clipping`.
2. **Clips**: the `clipping` workflow downloads the source, transcribes it (faster-whisper), picks the moments,
   renders each clip (face-tracked crop or blurred fill, word-by-word captions, a hook line, -14 LUFS audio) and
   commits `clipping/out/<name>/` with the clips, `clips.json` (titles, descriptions, hashtags) and a contact sheet.
3. **Picks by Claude**: for better picks, run with `"picks"` left out once, read `transcript.txt`, then write
   `"picks": [{"start": 61.2, "end": 98.0, "hook": "...", "title": "...", "channel": "..."}]` and set `"redo": true`.
4. **Approval**: Mike says yes to a batch. Only then does Claude write the youtube-hub queue file
   (`youtube-hub/queue/<channel>/...json` with `"approved"`), which the hub uploads every 2 hours, and send the
   TikTok versions to each TikTok account's inbox, where Mike taps Post.
5. **Campaign submission**: after a clip is public, its link is submitted to the campaign (Content Rewards asks for
   the post link and the raw file). That stays a step Mike approves, in his own campaign account.

## Job fields

| field | meaning |
|---|---|
| `source` | https link, Google Drive share link, YouTube/Twitch/Kick link, `nasa:<search>`, `archive:<search>`, or a repo path |
| `language` | `en`, `am`, ... (left out: detected) |
| `whisper_model` | `small` (default), `medium` for hard audio |
| `max_source_minutes` | only transcribe the first N minutes |
| `max_clips`, `min_len`, `max_len` | how many clips and how long (seconds) |
| `picks` | hand-picked moments (see above); when missing, moments are scored automatically |
| `styles` | caption looks used in turn: `bold-yellow`, `clean-white`, `punch-red` |
| `layout` | `auto` (default), `crop` or `fit` |
| `hook_text` | `false` turns off the top hook line |
| `hashtags`, `required_text`, `credit` | go into every clip's description and TikTok caption (put campaign-required tags here) |
| `channel` | default channel for the clips |
| `redo` | `true` renders again even if clips exist |

## Rules the clipper is built around

- Only clip footage a campaign or rights holder allows. Campaign footage is never committed here, only finished clips.
- Each channel gets its own niche, moments and caption style. Near-identical uploads across channels break
  YouTube's spam rules and TikTok's rule on bulk-run accounts.
- Each clip goes to one campaign submission once (Content Rewards rejects repeats).
