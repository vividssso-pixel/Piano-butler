# The Butler's Metronome (her 12 Dec 20:53-21:02; Director's note 21:48), Dollhouse

Only `drills.html?tool=metronome&site=1` changes. Built on the dial without its needle (`../metro-dial-1212/`, 5c08df4 + 1d6623e), which
carries 9c53172's menus and site-view fixes (`../metro-site-1212/`). The app's own metronome (`?tool=metronome`) is unchanged.

**State: prepared and checked, NOT applied.** drills.src.html had a877574 (12 Dec 07:57 UTC). One command, which stops unless
drills.src.html is still a877574's (md5 b66b1d33…) and the three drills files are clean: `bash _workspace/dollhouse/butler-metro-1212/apply.sh`.
Run **this one only** (not metro-dial-1212's or metro-site-1212's). It patches, compiles and commits drills.src.html, drills.html, drills.app.js.
The Metronome card in practise.html stays hidden (data-held) until her look; the page <title> ("Practice Drills | Piano Butler") and the
card name stay as they are; only the on-screen heading reads "The Butler's Metronome" / "버틀러의 메트로놈".

## What it looks like
- Panel: the site's cream (#f8f1de, the cream of the shelf cards on printables.html), a thin navy edge. Dial face a lighter cream (#fffbf1).
- The dial as a pocket watch: a thick navy ring (8 units) and a thin inner ring, 60 ticks (every fifth longer and thicker), a watch bow
  on top (a small ring, the crown and its collar). No needle, no pendulum.
- Inside, top to bottom: the ORIGINAL side-profile cameo, `_workspace/book-v3/level/cameo.svg` byte for byte (make_all.py inlines it as a
  data URI; vector, so crisp at any size): 42 px wide on a phone (47 at desktop); "BPM" in coral; the number in Playfair Display 900
  (lining figures) with its ink centred on the dial's centre (measured: 150.0 of 150 at 40, 88, 120, 208); the tempo word in Playfair
  italic. Room left: top ticks to cameo 7 units, cameo to BPM 9, BPM to number 7, number to word 17-18, word to the bottom ticks 49-52
  (nothing near the bottom ticks).
- Buttons and pills: navy line and navy text on cream (Inter, as before). Start / Stop filled navy, cream text, spaced capitals.
- Menus (time signature, the split of each beat incl. Custom 1-9 and each-beat, sound incl. My voice): cream sheet with a navy edge, navy
  text, options outlined in navy, the chosen one filled navy with cream text; the custom panel outlined; the switch navy.
- Coral only for "BPM" and the sounding beat dot.

## Checks (Chromium in the cloud, the patched copy compiled; React from npm; real Inter and Playfair Display from @fontsource)
- t1: 390 and 1280, no sideways scroll, no console errors.
- t2 (390 and 1280): each menu opens, stays on screen, closes on Escape (focus back) and an outside tap; 6/8, 7/8; custom (5 a beat, each
  beat, pulses L/S/L, remembered after a reload, Reset); My voice recorder ("and"); playing: one coral dot; Start → Stop; Korean;
  site=1 kept; reduced motion; and the watch itself (no needle; bow, face, two rings, 60 ticks, the cameo, 3 texts): ALL OK.
- t3: scheduler 84 cases × 60 s exact; live 60 s at 60 bpm (252 sounds) and 200 bpm (1226), 0.0000 ms drift, none late.
- t4: the app's own metronome pixel-identical to a877574's at 390 and 1280.
- t5: lit dot sequence 1 2 3 4 1 at 88, English and Korean, phone and desktop.
- t6 (new): balance inside the dial (numbers above), fonts in use: Playfair Display for the number and the word.
- apply.sh on a scratch git copy of a877574's files: commits once, the compiled drills.app.js equals the tested one (md5 2aaef973…);
  a second run stops.
- Pictures: `Claude outputs/_nightly-1212q/for-her/`.

Not checked: real speakers / Bluetooth latency on her devices. Korean heading: the Hangul falls back from Playfair to the system serif/sans.
