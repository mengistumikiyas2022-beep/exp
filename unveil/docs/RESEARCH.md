# Market research: digital invitations (November 2026)

This is a summary of desk research done before building Unveil. It draws on about 25 web searches. Two sources could not be fetched from the build environment: a Substack essay on Partiful's problems and the Product Hunt page for NIMNTRN. Market-size reports contradict each other by almost 10x, for example $780M in [Verified Market Research](https://www.verifiedmarketresearch.com/product/electronic-invitation-software-market/) against $5.8B in [DataHorizzon](https://datahorizzonresearch.com/electronic-invitation-software-market-44212), so no TAM figure is used here.

## Who is in the market

| Player | What they do well | Where they fall short |
|---|---|---|
| **Partiful** | Casual, meme-friendly design. Guests RSVP by text message with no app. About 500K MAU in Q1 2025, up 400% year on year ([NBC/CNBC](https://www.nbcmiami.com/news/business/money-report/meet-partiful-the-gen-z-party-planning-staple-thats-taking-on-apple/3595614/)) | The design is a flat cover image. Not suited to weddings or corporate events. Did not strip GPS data from uploaded photos ([TechCrunch, Oct 2025](https://techcrunch.com/2025/10/04/event-startup-partiful-wasnt-stripping-gps-locations-from-user-uploaded-photos/)) |
| **Apple Invites** | Polished, with AI-generated backgrounds. Guests can RSVP on the web ([TechCrunch](https://techcrunch.com/2025/02/04/apple-launches-invites-a-new-app-for-creating-custom-invitations)). Updated almost every month through 2026 | Hosts need a paid iCloud+ subscription. No Android app for hosts |
| **Paperless Post** | Designer stationery and an animated envelope | Coin-based pricing that reviewers call "nickel-and-diming" ([Trustpilot](https://ca.trustpilot.com/review/paperlesspost.com)) |
| **Evite / Punchbowl** | Everyone knows them. Free tiers | Guests see ads. Fees pile up. Invites go missing (details below) |
| **Greenvelope** | An "opening experience" that guests love, and hosts can turn the animation off | Paid per event. Built for weddings and formal events |
| **Canva** | The best general design tool | RSVP only through third-party add-ons, so design and logistics live in different places |
| **Luma** | Clean event pages that work as a light CRM. The default for tech events | Every page looks the same. No brand identity |
| **Posh** | Ticketing for nightlife | High fees: 10% + $0.99 per ticket, per [Luma's comparison](https://help.luma.com/p/luma-vs-posh) |
| **3D / AR niche** | Framer wedding templates with 3D rings and envelopes, custom Fiverr builds, AR apps you point at a printed card | Single-use, wedding-only, or app-dependent. **No product found that generates interactive 3D invitations for any event type** |

## What people complain about

- **Ads shown to guests.** Evite guests are "bombarded with loud ads popping up" ([ComplaintsBoard](https://www.complaintsboard.com/evite-b126536)).
- **Fees on top of fees.** One host paid to remove ads, then was charged another $40 for 40 invites ([Trustpilot](https://www.trustpilot.com/review/evite.com?page=2)).
- **Invites that never arrive.** "Over half of my guests told me they never received the evite" ([Trustpilot](https://www.trustpilot.com/review/evite.com?page=3)). Email lands in spam. Partiful avoids this by using text messages.
- **Broken on phones and hard for older guests.** Invite links open to blank pages ([WeddingWire](https://www.weddingwire.com/wedding-forums/site-not-working-on-mobile/72963d6d84705fd7.html)). Grandparents need help to RSVP.
- **Privacy and scams.** Photo location leaks, and the FTC and AARP warn about fake invitations ([AARP](https://www.aarp.org/money/scams-fraud/fake-party-invitation/)). Guests are wary of unfamiliar links.
- **Everything looks the same.** Luma pages are interchangeable, and Canva separates the design from the RSVP.

## Trends

- **Viral loops.** Every Partiful invite is seen by people who don't use Partiful yet, and its voice reads like a group chat ([Marketing Brew](https://marketingbrew.com/stories/2026/03/09/partiful-marketing-strategy-organic-mentions-the-pitt)).
- **AI backgrounds are becoming standard** (Apple Image Playground). AI images alone no longer set a product apart.
- **3D on the web is ready.** WebGPU ships by default in Safari 26 ([web.dev](https://web.dev/blog/webgpu-supported-major-browsers)), and CSS scroll-driven animations are now Baseline ([web.dev, Oct 2026](https://web.dev/blog/web-platform-10-2026)). Gaussian splats run on phones only at reduced splat counts ([PlayCanvas](https://blog.playcanvas.com/new-in-supersplat-webgpu-and-streaming-bring-huge-performance-wins)).
- **The opening moment is the signature.** Animated envelopes are the best-loved feature of both Greenvelope and Paperless Post.

## Where the opportunity is

1. **Generated, interactive 3D for every event type from one short form.** Today it is either custom work or wedding-only templates.
2. **The brand becomes the object.** For launches and corporate events, the host's logo should be minted into the scene itself.
3. **Free for guests, forever:** no app, no account, no ads.
4. **Delivered by chat, not email,** with a strong link preview, because the preview in WhatsApp or iMessage is the first thing a guest sees.
5. **Built-in sharing,** so every guest is a potential host.

## Design principles this research led to

- The key facts and RSVP are plain HTML and are never blocked by the 3D scene.
- Quality tiers: the full scene, a reduced scene, then a still poster. Respect `prefers-reduced-motion`.
- One signature reveal, under 3 seconds, always skippable.
- Strip photo metadata. Keep guest data private by default.
- Plain pricing: no coins, no trials that turn into charges.

## Risks

- Performance and battery inside in-app browsers (Instagram, WhatsApp).
- Novelty fatigue: 3D that gets in the way of the details fails the guest.
- Apple and Partiful ship quickly. The defensible edge is working on every platform, covering every event type, and branded 3D.
- Lookalike phishing makes a trusted domain and link preview essential.
- Hosts may upload logos they don't own, so moderation is needed at scale.

## Not verified

Partiful's 2026 user count, Luma's 2025 funding, Paperless Post's current coin prices, whether WebGPU on iOS needs an iPhone 15 Pro, and any evidence about how music or haptics affect invitations.
