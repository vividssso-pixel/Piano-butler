# The Butler's Metronome: centred watch and a visible drag (her 13 Dec 15:03; Director's note 15:06)

**Cause of the off-centre watch.** `.md-dial` was `width:min(300px,78vw)`. The cream panel's content box is the viewport minus 106 px (page 37 px each side, panel padding 16 px each side), so below about 406 px wide the 300 px dial was wider than the box; `margin:0 auto` cannot go negative, so the dial started at the left edge and ran out to the right. Measured in Chromium (feab9be's build): cream left / right of the ring 33 / 15 px at 390, 32 / 3 at 360, 30 / -7 at 320 (`tests/g.js`). Fix: `width:100%;max-width:300px`. After: equal at every width (28.3 / 28.3 at 320, 30.4 at 360, 32 at 390, 35 at 412, 107.5 at 1280), no sideways scroll.

**The drag.** Unchanged sensitivity (3 px per BPM, 30-240). New: a small navy up mark and down mark just inside the ticks at 12 and 6 o'clock (the cameo moves 4 units lower to make room); one grey line under the dial, "Drag the watch up or down to change the speed" / "시계를 위아래로 끌면 빠르기가 바뀌어요", hidden after the first drag that changes the tempo (localStorage `pb_metro_drag_hint_v1`, read and written in try/catch: if storage fails, the line shows again next visit); the tick ring turns with the drag, one tick (6°) per BPM, up = clockwise, and settles on the nearest upright position on release; cursor ns-resize and touch-action none as before; right-click no longer starts a drag. Coral unchanged (BPM and the beat dots only).

**Checked (Chromium; WebKit could not be installed in the cloud workspace: its download host is blocked).** `tests/f.js`, English and Korean, 412 and 1280: line in the right language, two marks, drag 88 → 60 and → 200 (number live, ticks turned), line gone after the first drag and after a reload, −1 / +1, playing: drag to 112 keeps playing, Tap (4 taps at 500 ms → 116; tap timing in a headless browser), no page errors; storage that throws: line shows, drag works, no errors; touch swipe (CDP) 88 → 48, page did not scroll. Pictures: `Claude outputs/_nightly-1213d/for-her/`.

**Not changed:** at 320 px the site's nav row ("Books & Sheets") is 339 px wide and makes the page scroll sideways (before and after; not part of the metronome).

**4ddc593 (Ear training site=1):** its one line is still found exactly once after this change, but its apply.sh checks for feab9be's drills.src.html and will stop after this is applied. Rebase: change its md5 guard to this build's source (03beab14…) or run its patch.py by hand.

**Apply:** `bash _workspace/dollhouse/metro-centre-1213/apply.sh`, then push.
