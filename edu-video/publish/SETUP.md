# Matric publisher: one-time setup

Everything here is free. You do each step yourself; no password or secret goes into a chat.
After this, a post goes up only when you say yes to it, and the record of your yes is a small file in
`publish/requests/`. The workflow `.github/workflows/matric-publish.yml` uploads exactly what that file names.

## 1. YouTube (about 5 minutes, on your Mac)

Already done in Google Cloud (project "My Project 11792"): YouTube Data API v3 is on, your account is a
test user, and there is a Desktop client named **Matric uploader**. Its client ID is
`217776188149-82or3149mgg6sq265183avaguhsuudmk.apps.googleusercontent.com` (not secret).

1. On your Mac, open Google Cloud > Google Auth Platform > Clients > **Matric uploader**, press the
   information button at the top right, then **Add secret**. Copy the new secret. Then **disable** the
   first secret (the one ending in O_Vm), because it was shown in Claude's browser when the client was made.
2. In Terminal, from the repo's `edu-video` folder (needs `gh`, signed in with `gh auth login`):
   `python3 publish/youtube.py auth 217776188149-82or3149mgg6sq265183avaguhsuudmk.apps.googleusercontent.com mengistumikiyas2022-beep/exp`
   Paste the secret when it asks (it stays hidden), then sign in with the account that owns ማትሪክ በዓይን.
   It saves `YT_CLIENT_ID`, `YT_CLIENT_SECRET` and `YT_REFRESH_TOKEN` as repo secrets.
   Without `gh`, leave off the repo name; it prints the values for Settings > Secrets and variables > Actions.
3. Optional check: with those three set in Terminal, `python3 publish/youtube.py list` shows every video on the channel.
   Chombe Kids needs its own sign-in later (pick that channel at step 2); its videos count against its own daily limit.

The project is in Testing mode, so Google ends the sign-in after 7 days. Until the app is switched to
production (Google Auth Platform > Audience > Publish app, which first needs the Branding page finished),
step 2 has to be run again once a week.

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
