# The site's metronome redesigned (her 12 Dec 18:58; Director's note 18:59), Dollhouse

Her words: "메트로놈 디자인 바꾸자. 모던하고 심플하지만 세련되게. 그리고 영어를 기본으로. 박자표나 한 박 나누기 이런 기능들 눌러서 선택하는 걸로 바꾸면 좀 더 심플해지지 않을까. 버튼이 너무 많이 나와 있어서."

**State: prepared and checked, NOT applied.** drills.src.html had a877574 (12 Dec 07:57 UTC) within 24 hours, and her request
reached the run only inside the fire note, so (as with 424c7e1) the run leaves one command: `bash _workspace/dollhouse/metro-site-1212/apply.sh`
(stops unless drills.src.html is still a877574's; patches, compiles, commits the three drills files).

## What changes (only `drills.html?tool=metronome&site=1`)
- One card, centred: "Metronome" and one short line; the tempo as the hero (large number, BPM, the Italian word under it in Playfair italic),
  − and + either side (tap = 1, hold = repeats after 0.4 s, 14 a second), a thin navy slider.
- Settings as three pills: **Time 4/4 ▾** (the 11 time signatures; for 6/8, 9/8, 12/8 also how to count), **Beat ♩ ▾** (beats only,
  quavers, triplets, semiquavers as note symbols with a word; "Groups 2+3 ▾" for 5/8 and 7/8), **Sound Woodblock ▾** (Click: woodblock,
  tick, beep; Voice: Female US, Female UK, Male, My voice). A popover on a computer, a bottom sheet on a phone; closes on a choice,
  a tap outside or Escape (focus back on its pill).
- The beat dots (downbeat coral when it sounds), one large Start (navy) / Stop (coral), a quiet "Tap tempo".
- Gone from the site view: the drawn metronome, the TRY IT box, the teaching paragraph and the line under the buttons, the 4/4 sign
  beside the number, the ±1/±5 chips, the rows of chips, the "How it counts" block.
- My voice opens the recorder under the card (the record circles, the voices list, the device-only line); the last circle reads "and" (앤).
  The first voice's stored name "My voice" shows as 내 목소리 in Korean (also in the app's recorder).
- English first: the page opens in English unless this visitor switched to Korean on this page before (`pb_metro_lang_v1`).
- Found and fixed: switching language rewrote the address without `site=1`, so a reload opened the whole app (before as after a877574).

## Same as before
Every function and store: tap tempo, all time signatures and splits, accents (bar / beat / split), the compound counting modes,
the voices and recorded voices (`pb_sound_v1`, the voice store). The timing code is not touched (MetronomeDial's state and scheduler
are shared; only what it draws differs on the site).

## Checks (Chromium, cloud build of the patched source; React and fonts served locally)
- 390 and 1280: no page errors, no sideways scroll.
- Each menu: opens by click and by keyboard (Enter), focus moves into it, aria-expanded true; closes by a tap outside and by Escape, focus back on the pill.
- 6/8 → bpm 88 → 176 and dots 1-6 (as the chips did); triplets → 1 + a ×4; + once 88 → 89; hold − 1.2 s → 77 and stops on release; keyboard Enter on + → one step.
- Timing at 120 bpm: downbeat every 2000 ms (1998-2002) over four bars at both widths.
- My voice: panel opens, last circle "and"; Korean: 시작, remembered after a reload, English after switching back; every button has a name for screen readers.
- The app's own metronome (`?tool=metronome`, no site=1): pixel-identical to a877574 at 390.
- Pictures: `Claude outputs/_nightly-1212i/for-her/4-13*`.
