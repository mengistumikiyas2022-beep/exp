# Product strategy: how Unveil becomes the default for invitations

## The bet

Every invitation product today sells one of two things: **logistics** (Evite, Luma, Partiful: a form with a cover image) or **stationery** (Paperless Post, Greenvelope: a beautiful flat card). Nobody sells **a moment**. An invitation is the first part of the event a guest experiences, and today that first part is a screenshot.

Unveil's bet is that the invitation itself should be an experience. It is a small world built for this event, which you open with your own hands, which carries the host's identity, and which still gets you to the RSVP faster than an email does.

## What makes it new

| Others | Unveil |
|---|---|
| A template you decorate | A world **generated** from a logo and four answers |
| A flat image or a looping animation | An object you **press and hold** to open, felt through motion, sound and vibration |
| A logo pasted in a corner | The logo **minted into** the seal, medallion, porthole or tag, and the scene lit in its colours |
| Same for everyone | Personal links: "Sara, you're invited", with the RSVP pre-filled |
| App or account for guests, ads for guests | One link. No app, no account, no ads |
| Your data on their servers | The invitation lives in the link itself (in this prototype) |

## Principles we will not break
1. **Guests never pay, never sign up and never see an ad.**
2. **The details come first.** Date, place and RSVP are readable in under 5 seconds on a slow phone, with or without 3D.
3. **One signature moment, and it can always be skipped.**
4. **Accessible by default:** keyboard support, screen-reader text, reduced motion, colour contrast.
5. **Private by default:** strip metadata, keep guest lists private, no tracking pixels.
6. **Plain pricing.** No coins, no trials that turn into charges.

## Roadmap

### Phase 1: make it shareable at scale (next)
- **A small backend** (Cloudflare Workers + D1/R2, or Supabase) for short links (`unveil.to/x7Kq`), logo storage and private RSVP storage.
- **Per-invite link previews.** Render an Open Graph image at the edge (the seal on the theme gradient with the title) so the WhatsApp or iMessage preview is the hook. Test on real devices, because iMessage handles previews differently.
- **A host dashboard:** live RSVP counts, guest list export, reminders by SMS or WhatsApp, and updates sent to everyone who is going.
- **Co-hosts and plus-ones**, plus meal choices for weddings.

### Phase 2: generation
- **Scenes from a prompt.** "A jazz night in a 1920s speakeasy" picks the object, palette, particles and copy. Claude handles the language and structure; image and 3D models (for example image-to-3D) produce bespoke objects for premium invitations.
- **A real place as the backdrop.** Hosts scan a venue with a phone and the scan plays as a Gaussian splat behind the invitation. Use it only where performance allows, with WebGPU first and a fallback.
- **Voice and music.** A recorded personal message from the host, or generated music in the event's mood.
- **More worlds:** cake (birthday), lanterns (Diwali or Lunar New Year), stadium (sports), stage curtain (premiere), coffee ceremony (Ethiopian traditions). Cultural depth is a real advantage, so build worlds with communities, not about them.

### Phase 3: the event loop
- **After the event:** the same link becomes a shared memory wall where guests add photos, and the medallion turns into a keepsake.
- **Every guest is a future host:** the "Made with Unveil" moment plus a shareable "I'm going" card.
- **Business tier:** brand kits, custom domains, ticketing, check-in QR codes and analytics for product launches and conferences. This is where the revenue is.

## Business model
- **Free:** every world, unlimited guests, WhatsApp and email RSVP.
- **Plus (one price per event):** custom domain or short link, dashboard, reminders, generated scenes, voice message.
- **Business (monthly):** brand kits, team seats, ticketing, analytics, single sign-on.

## Metrics
- **Open rate:** share of link clicks that complete the reveal.
- **Time to RSVP** after opening. The target is a median under 30 seconds.
- **Viral coefficient:** new hosts who arrive from a guest view.
- **Frame-rate health:** share of sessions on the full scene, the reduced scene and the poster.
