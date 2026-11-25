# Unveil

**Invitations people open twice.** A host adds a logo and answers four questions. Guests get one link to a 3D world built for that event, which they press and hold to open.

## What's in this prototype

### For hosts: the studio (`#/create`)
1. **Occasion.** Ten event types: birthday, wedding, graduation, product launch, conference, baby shower, anniversary, party, gala, reunion. Each has its own *world*: an object to open, particles in the air, a palette and a verb ("hold to *ignite*", "hold to *break the seal*").
2. **Details.** Name, host, date, length, place, online link and message. "Write it for me" cycles through starter copy for the occasion. Uploading a logo or photo:
   - redraws it on a canvas, which strips EXIF and GPS data;
   - pulls up to three brand colours from it, weighted toward saturated colours;
   - mints it into a 3D medallion, wax seal, gift tag or rocket porthole.
3. **Look.** Seven designed palettes, plus a palette generated from the logo in a night or day version. Hosts can swap the object (gift, envelope, grad cap, rocket, monolith, mirror orb) and the particles (confetti, petals, stars, sparks, bubbles), and turn the ambient sound on or off.
4. **Share.** Replies go to a WhatsApp number or an email address. Includes a reply-by date, the link, a copy button, the native share sheet, WhatsApp sharing, a QR code, and **personal links** that greet each guest by name and pre-fill their reply.

A live 3D preview on the right updates with every change. Drafts autosave to the browser.

### For guests: the invitation (`#/i/<payload>`)
- **Sealed.** "Sara, you're invited, from Northwind Labs" and a press-and-hold button. While held, the object shakes, glows and hums, using synthesised audio and the vibration motor. Keyboard users press Enter to open instantly.
- **Reveal.** Each object has its own choreography: the gift lid flies off and light pours out, the wax seal pops and the card slides out of the envelope, the cap is tossed and spins, the rocket ignites and launches, the monolith splits along a seam of light, the mirror orb rises and throws beams. Particles burst from the centre and a medallion bearing the host's logo settles above the title. A chord plays, followed by a soft ambient pad.
- **Details.** A live countdown, Google Calendar and `.ics` (with a reminder the day before), maps link, online link, dress code and a one-tap RSVP that opens WhatsApp or email pre-filled. The page also has share and replay buttons and a "made with Unveil" link, which is how the product spreads.

### Engineering choices
- **No backend.** The whole invitation is JSON, compressed with lz-string into the URL fragment. Links work the moment they are made, nothing is stored, and the fragment is never sent to any server.
- **No downloaded 3D assets.** Every object is built in code from Three.js geometry, and lighting comes from a generated environment. The first load needs no models or HDRI files.
- **Plain HTML first.** The 3D chunk is lazy-loaded, and all text lives in the page's HTML rather than in the canvas.
- **Quality tiers.** A starting quality is guessed from device memory and CPU cores. `PerformanceMonitor` lowers the resolution, then turns off post-processing, if the frame rate drops. Without WebGL the page shows a still CSS poster, and if the scene crashes an error boundary falls back to it. With `prefers-reduced-motion` set, the page goes straight to the details.
- **Stack:** React 19, Three.js r187, React Three Fiber 9, drei, postprocessing (bloom and vignette), Vite.

## Run it

```bash
cd unveil
npm install
npm run dev      # http://localhost:5173
npm run build    # static site in dist/, deployable to any static host
```

## Layout

```
src/
  lib/       events catalog, themes and brand-palette generator, URL codec,
             logo processing, calendar export, Web Audio synth
  three/     Stage (canvas, lights, environment, camera rig, post-processing),
             Medallion, Particles, heroes/ (one file per object)
  ui/        HoldButton, SafeStage (lazy load, WebGL check, fallback), icons
  pages/     Landing, Create (studio), Invite (guest view)
docs/        RESEARCH.md (market research), STRATEGY.md (product direction and roadmap)
```

## Known limits of this prototype
- RSVPs are delivered to the host by WhatsApp or email. There is no dashboard yet, because that needs the backend described in `docs/STRATEGY.md`.
- Links with a logo are about 6K characters long, which works in chat apps but is too long for a QR code. Short links need the backend.
- Link previews (Open Graph images) are the same for every invitation because the site is static. Per-invite preview images are the first item on the roadmap.
