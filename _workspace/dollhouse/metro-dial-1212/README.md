# The site's metronome as a dial (her 12 Dec 18:58-19:06; Director's notes 18:59 and 19:25), Dollhouse

Spec: claude/idea-queue.md "Stand-alone metronome, her design". Builds on the 18:59 run's site view (`../metro-site-1212/`, 9c53172):
its CSS, the sound helper, the pills' menus (popover on a computer, bottom sheet on a phone, Escape / outside tap) and its
fixes (English first, `site=1` kept, recorder's last word "and", 내 목소리). Only `drills.html?tool=metronome&site=1` changes.

**State: prepared and checked, NOT applied.** drills.src.html is inside the January plan task's 24 hours (bf199e4, 11 Dec 09:52 UTC,
until 12 Dec 20:52 Sydney). One command (stops unless drills.src.html is still a877574's): `bash _workspace/dollhouse/metro-dial-1212/apply.sh`.
Run this one, not `metro-site-1212/apply.sh` (this includes it).

## What it is
- A dial on cream: a still navy ring; inside "BPM" in coral, the tempo large in navy, the Italian word small in italics.
- A faint navy needle behind the number: pivot 47 units above the ring's bottom, swing ±28°, tip 41 units inside the ring's inner
  edge at the widest swing. Its angle comes from the audio clock, so it reaches a side exactly as a beat sounds. Weight high when slow,
  low when fast (moves smoothly, 0.35 s). Still for prefers-reduced-motion. Drag up / down on the dial for big tempo changes.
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
  Needle at 40 and 240 bpm: widest 28.0°, at its side when each beat sounds (lowest 27.6° at 240).
- t4: the app's own metronome (`?tool=metronome`) pixel-identical to a877574's at 390 and 1280.
- Pictures: `Claude outputs/_nightly-1212j/for-her/metro-dial-01..19-*.png`.

Not checked: real speakers / Bluetooth latency on her devices (the dots and needle use the browser's reported output latency).
Triplet shuffle and swing quavers sound the same (long-short on the triplet grid); they differ only in how they are written.
