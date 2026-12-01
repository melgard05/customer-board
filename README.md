# Steve's Sanitation — front office customer board

Customer slideshow for the Samsung 32" in the front office. It runs on **the same code as the break room board (`crew-board`)**: same engine, logo box, clock, trucks, fades and lite mode. It has **no employee data**.

## Editing (same steps as crew-board)
1. Open `src/board.tpl.html`. Everything you'd normally change is in the **EDIT THIS SECTION** block at the top of the script: hours, phone, recycling lists, notices (`ANNOUNCE`), crew start dates (`STARTS`) and how far ahead the holiday slide shows.
2. Thank-you cards: put photos (JPG/PNG) in `src/img/thanks/`. Each photo becomes its own slide.
3. Run `python3 src/build.py` from the repo root. It embeds the images into `index.html`.
4. Bump `const BUILD` near the bottom, then commit **both** `src/` and `index.html`. Never hand-edit only `index.html`.
5. Every push to `main` redeploys through Cloudflare Pages.

## Slides
Welcome (with Tippy) · office hours with open/closed status and the next closed day · holiday slide 3 weeks ahead · 40th-anniversary countdown (60 days before Dec 15, then 45 days after) · recycling (Otter Tail County guide) · batteries · by the numbers (crew experience, from start dates only) · Best of the Lakes 2019–2026 · thank-you cards · notices · call or text, with a website QR code.

## TV
Standard picture mode · homepage = board address + Autorun Last App · press OK once for full screen · SmartThings on/off routine. Add `#lite` or `#full` to the address to force either mode in a desktop browser.
