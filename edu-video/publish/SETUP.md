# Matric publisher: one-time setup

Everything here is free. You do each step yourself; no password or secret goes into a chat.
After this, a post goes up only when you say yes to it, and the record of your yes is a small file in
`publish/requests/`. The workflow `.github/workflows/matric-publish.yml` uploads exactly what that file names.

## 1. YouTube (about 15 minutes, on your Mac)

1. In Google Cloud Console, make a project (any name), turn on **YouTube Data API v3**.
2. OAuth consent screen: External, add your own Google account as a test user.
   Test-mode tokens stop working after 7 days, so once it works, press **Publish app** on that screen
   (Google may show an "unverified app" warning when you sign in; that's expected for your own app).
3. Credentials > Create OAuth client ID > **Desktop app**. Download the JSON.
4. In Terminal, from the repo's `edu-video` folder:
   `python3 publish/youtube.py auth ~/Downloads/client_secret_XXXX.json`
   Sign in with the account that owns ማትሪክ በዓይን. It prints three values.
5. GitHub repo > Settings > Secrets and variables > Actions: add `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.
6. Optional check: with those three set in Terminal, `python3 publish/youtube.py list` shows every video on the channel.
   Chombe Kids needs its own sign-in later (pick that channel at step 4); its videos count against its own daily limit.

Uploads through the API can be kept private until YouTube audits the project. The first test upload shows
whether that applies to yours. If it does, YouTube's API audit form is free; until it passes you can
still upload privately and switch each video to public in YouTube Studio.

## 2. TikTok (about 20 minutes)

1. developers.tiktok.com > log in with the channel's TikTok > Manage apps > Connect an app.
2. Add products **Login Kit** and **Content Posting API**; ask for scopes `user.info.basic` and `video.upload`.
3. Set a redirect URI: any https page you own (it can be a blank page; you only copy the code from the address bar).
4. On your Mac set `TT_CLIENT_KEY`, `TT_CLIENT_SECRET`, `TT_REDIRECT_URI` in Terminal, then
   `python3 publish/tiktok.py auth-url` > open the link > approve > copy `code=...` from the address bar >
   `python3 publish/tiktok.py exchange THE_CODE`
5. Add `TT_CLIENT_KEY`, `TT_CLIENT_SECRET`, `TT_REFRESH_TOKEN` as GitHub secrets.

TikTok videos land in your TikTok inbox. You open the app, paste the caption and press Post.
TikTok only allows fully automatic public posting for audited apps, and it doesn't approve apps made
only for your own accounts.

## 3. Videos you already posted by hand

List their episode folder names, one per line, in `publish/already_posted.txt` so they're never uploaded twice.

## Day to day

- `python3 publish/plan.py --days 7` proposes the next week: each day a Short at 12:30, a long video at 17:00,
  a Short at 19:00 and a long video at 20:30 (Addis Ababa time). Each Short follows its long video by a day.
- After your yes, the request file is committed and the workflow uploads them as private videos
  scheduled to go public at those times. `publish/published.jsonl` keeps the record.
- `python3 publish/run.py --dry-run --ep <episode>` checks an episode and shows exactly what would be sent.
