# YouTube hub: one pipeline for every channel

One Google Cloud project, one sign-in app, one GitHub workflow (`.github/workflows/youtube-hub.yml`).
It uploads to any number of channels on any number of Google accounts. Nothing runs on Mike's Mac.

## How it works

- **Every 2 hours** the workflow uploads whatever approved posts go public in the next 36 hours, for every
  channel. Each video goes up private with YouTube's own publish time, so a late run never makes a post late.
- **Approvals stay as they are.** Matric posts come from `edu-video/publish/requests/*.json`; other channels
  from `youtube-hub/queue/<channel>/*.json`. Each file is written only after Mike says yes to those posts.
  The workflow never writes one.
- **Sign-ins** are saved in `store.enc`, encrypted with a key made from the `YT_CLIENT_SECRET` GitHub secret.
  The file is useless without the repo's secrets. No token is ever printed in a log.
- **Limits it respects** (checked Dec 28, 2026 on Google's own pages):
  - 100 uploads a day for the whole Google project, all channels together, plus 10,000 units for everything else
    (thumbnail 50, playlist add 50, captions 400). The hub skips extras before that runs out.
  - Each channel has its own daily upload limit set by YouTube (Matric was refused at the 11th in 24 hours).
    `channels.json` holds a `daily_cap` per channel (default 9); the rest waits for the next run.
  - Unverified projects can upload public videos without an audit.

## Mike's part

**Once, ever (about 5 minutes, no terminal):**

1. Google Cloud > Google Auth Platform > **Audience** > **Publish app** > Confirm. This alone stops the weekly
   breakage: apps left in "Testing" get sign-ins that expire after 7 days. An unpublished-but-unverified app shows
   a "Google hasn't verified this app" screen at sign-in (tap Advanced, then Go to the app) and allows up to
   100 accounts, which is plenty for his own channels.
2. Google Cloud > Google Auth Platform > **Clients** > **Create client** > type **TVs and Limited Input devices**,
   any name > Create > **Download JSON**. Then in GitHub: this repo > Settings > Secrets and variables > Actions >
   **New repository secret**, name `YT_TV_CLIENT_JSON`, paste the whole file's text, Save.

**Once per channel:** Claude starts the sign-in (the workflow with action `add`) and sends a short code.
Open google.com/device on any phone or computer, type the code, pick the account (and the channel if asked), Allow.
That channel then uploads by itself with no more sign-ins.

## Commands (the workflow runs these)

```
hub.py add <channel>            sign in a new or renewed channel (prints a google.com/device code)
hub.py import-legacy matric     copy the old YT_REFRESH_TOKEN secret into the store
hub.py status                   which channels work, uploads in the last 24 hours
hub.py remove <channel>         revoke and forget a channel's sign-in
hub.py publish --hours 36       upload approved queue posts for every channel except matric
```

Start an action without the GitHub Run button by committing one line to `youtube-hub/do.txt`, like `add chombe`.

## Queue file for a channel other than Matric

`youtube-hub/queue/<channel>/<date>_<name>.json`:

```json
{
  "approved": {"by": "Mike", "message_id": "cmsg_...", "at": "2026-12-28T19:00:00Z"},
  "channel": "chombe",
  "items": [
    {"id": "ep001",
     "file": "path/in/repo.mp4 or https://github.com/.../releases/download/.../ep001.mp4",
     "title": "...", "description": "...", "tags": ["..."], "category_id": "27", "language": "am",
     "made_for_kids": true, "publish_at": "2026-12-30T15:00:00Z",
     "thumbnail": "path or https URL", "captions": "path or https URL (.srt)", "playlist_id": "PL..."}
  ]
}
```

Videos over 100 MB can't go in git; put them on a GitHub release of this repo and use the download URL.

## Notes

- Channels signed in with a google.com/device code get the full `youtube` permission, which covers uploads,
  thumbnails, playlists and publish times but not caption files (Google only allows that through a different
  permission). Their caption uploads are skipped; subtitles drawn into the video are unaffected.
- Several channels with near-identical, mass-made videos can break YouTube's spam policy ("coordinated networks
  of channels", "high volumes of similar content with minimal changes"). Give each channel its own audience and
  its own made-for-that-channel videos.

## Many channels at once

`add-many 7` (in do.txt or the Run workflow button) starts 7 sign-in codes in one run. Use each code once at
google.com/device and pick a different channel each time. Each channel is saved under its YouTube handle
(for example `offsideollie`, `chombekidstv`) and added to channels.json by itself, with its own queue folder
`youtube-hub/queue/<handle>/`. Picking a channel that's already saved just renews its sign-in.
A YouTube sign-in always belongs to one channel, even when several channels sit on one Google account,
so each channel needs its own code.
