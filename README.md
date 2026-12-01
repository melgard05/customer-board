# Steve's Sanitation — front office customer board

Customer-facing slideshow for the Samsung 32" F6000F in the front office.
Built on the same engine and trucks as `crew-board` (1920x1080 stage that scales to the screen, slide loop, truck timer, lite mode on TVs, build number, reload every 6 hours).
**It has no employee data**: no birthdays, duties or crew names.

## Editing
- `src/board.tpl.html` is the master. Everything you change regularly is in the **EDIT THIS SECTION** block at the top of the script: office open time, closing times, recycling lists, notices (`ANNOUNCE`), slide time and `BUILD`.
- Thank-you cards: put photos (JPG/PNG) in `src/img/thanks/`. Each photo becomes its own slide. Shrink them first (about 1200 px on the long side) so the page stays small.
- Best of the Lakes logos are in `src/img/best/` (copied from crew-board). Add each new year's logo there.
- Logo (`logo.jpg`, `logo-big.jpg`, `logo_t.png`), Tippy (`tippy.png`) and the three trucks all come from crew-board, so both boards look alike.
- Rebuild with `python3 src/build.py`, then commit **both** `src/` and `index.html`. Never hand-edit only `index.html`.
- Bump `BUILD` on every deploy. It shows in the bottom-right corner, so you can check that the TV has the latest version.

## Live data (computed when the board runs)
Clock, open/closed status (once `OPEN` is set), the next 4 holiday dates (Thanksgiving, Christmas Eve/Day, New Year's Eve/Day), and the 40th-anniversary countdown to Dec 15, 2026, followed by "40 years" through the end of 2027.

## TV setup (same as the break room)
Standard picture mode · no `<video>` (use JPEG sequences) · browser homepage = board address + Autorun Last App · press OK once for full screen · SmartThings on/off routine (weekdays; off Mon–Thu 4:30 PM, Fri 2:00 PM).
Add `?lite=1` to the address to force lite mode in a desktop browser.
