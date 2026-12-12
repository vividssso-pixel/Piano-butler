# The site's metronome as a dial (her 12 Dec 18:58-19:06; Director's notes 18:59 and 19:25), Dollhouse

Spec: claude/idea-queue.md "Stand-alone metronome, her design". Builds on the 18:59 run's site view (`../metro-site-1212/`, 9c53172):
its CSS, the sound helper, the pills' menus (popover on a computer, bottom sheet on a phone, Escape / outside tap) and its
fixes (English first, `site=1` kept, recorder's last word "and", 내 목소리). Only `drills.html?tool=metronome&site=1` changes.

**State: prepared and checked, NOT applied.** drills.src.html is inside the January plan task's 24 hours (bf199e4, 11 Dec 09:52 UTC,
until 12 Dec 20:52 Sydney). One command (stops unless drills.src.html is still a877574's): `bash _workspace/dollhouse/metro-dial-1212/apply.sh`.
Run this one, not `metro-site-1212/apply.sh` (this includes it).

## What it is
- A dial on cream: a still navy ring; inside "BPM" in coral, the tempo large in navy, the Italian word small in italics.
- **No needle (her 12 Dec 20:27 "메트로놈 바늘은 없애자 일단. 깔끔하게 갈래."; Director's note 20:28):** the pendulum needle, its weight and
  pivot are taken out, stopped and playing; inside the ring only BPM, the tempo and the Italian word (centred: within 1 px across,
  2-3 px of the ring's centre down). The beat dots are the one motion. Drag up / down on the dial for big tempo changes.
- Beat dots: only the sounding beat's dot is coral. −1, Tap, +1 (hold repeats). Pills "4/4 ▾", the split's notation "▾", "Click ▾" / "Voice ▾".
  Navy Start / Stop.
- Split menu, grouped, each item with its own little notation: Even (beat only, quavers 1 +, triplets 1 + a, semiquavers 1 e + a) ·
  Dotted and swing (swing quavers, dotted quaver and semiquaver, semiquaver and dotted quaver, triplet shuffle) · Groups (quaver and
  two semiquavers, two semiquavers and quaver, quintuplets, sextuplets) · Custom (every beat split 1-9, or different for each beat with
  − n + under each dot; each pulse tapped loud / normal / silent; remembered on the device, `pb_metro_custom_v1`; Reset = beat only).
  First pulse of a beat loudest; with a voice, + is said "and".
- Time menu: the 11 time signatures with 5/8 and 7/8 groupings as their own items; compound time keeps "every quaver" or "dotted crotchets".
- Sound menu: Click (woodblock, tick, beep) · Voice (Female US, Female UK, Male, My voice); My voice opens the recorder under the card.

## Checks (Chromium, the patched copy compiled on the Mac; React from npm, fonts stubbed) — `tests/`
- t2: 390 and 1280: each menu opens, stays on screen, closes by Escape (focus back on its pill) and by an outside tap; 6/8 → 6 dots and
  88 → 176; 7/8 (3+2+2) → 7 dots; custom (5 a beat, then each beat, pulse cycling L/S/L, remembered after a reload, Reset);
  My voice panel with "and"; playing: one coral dot, Stop; Korean; site=1 kept; no sideways scroll; no console errors; reduced motion.
- t3: the scheduler, 84 cases (4/4, 6/8, 7/8 × 60 and 200 bpm × 14 splits incl. swing and two custom set-ups), 60 s each: every sound on
  its ideal time (0 error; times are computed from the start, not added up). Live with the real audio clock, 60 s side by side:
  60 bpm semiquavers 252 sounds, 200 bpm sextuplets 1226 sounds, 0.0000 ms from the ideal grid, none scheduled late.
- t4: the app's own metronome (`?tool=metronome`) pixel-identical to a877574's at 390 and 1280.
- Pictures: `Claude outputs/_nightly-1212j/for-her/metro-dial-01..19-*.png`.

Not checked: real speakers / Bluetooth latency on her devices (the dots and needle use the browser's reported output latency).
Triplet shuffle and swing quavers sound the same (long-short on the triplet grid); they differ only in how they are written.

## Needle taken out (her 12 Dec 20:27; nightly rooms run 12 Dec 20:41-21:05), still NOT applied
- metro-dial.jsx: the needle group (rod, weight, pivot), its animation effect, its constants and refs removed; nothing else changed.
  build.sh on a copy compiled (v=1923c26740); drills.src.html untouched (still a877574's, so apply.sh's md5 check still holds).
- t2 (390 and 1280, every menu, 6/8, 7/8, custom, My voice, Korean, site=1, reduced motion): all OK, plus "no needle, weight or pivot in the
  dial" (the dial holds only the two circles and the three texts). t3 without its needle part: scheduler 84 cases exact; live 60 s at 60 and
  200 bpm, 0 drift, none late. t5: the number and the word centred in the ring (English and Korean, 390 and 1280); lit dot 1 2 3 4 1 at 88.
- Pictures: `Claude outputs/_nightly-1212m/for-her/metro-noneedle-01..09-*` (phone and desktop; stopped, playing, the beat menu; Korean).
