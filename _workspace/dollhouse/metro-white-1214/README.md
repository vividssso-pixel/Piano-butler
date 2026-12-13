# The Butler's Metronome on white (her 14 Dec 00:02; Director's note 00:03)

Her words: "다른건 다 흰바탕이라 메트로놈도 원 안만 저색 남기고 흰색으로 바꾸자" (everything else is on white, so make the metronome white too, keeping that cream only inside the circle).

**Change (`patch.py`, two exact-once replacements in drills.src.html, site view only):**
1. `.md` (the panel around the watch): cream `#f8f1de`, 1.5 px border rgba(38,41,107,.18), radius 28 px → white `#ffffff`, `1px solid #cbcbe0`, radius 10 px: the Scale finder's inner panel (`.try-box`, measured in Chromium: white, 1px solid rgb(203,203,224), radius 10px). The outer white card is unchanged.
2. The watch face inside the ring: `#fffbf1` → `#f8f1de`, the cream the panel had (the old face colour is nearly white and would not read as cream on white).
Not changed: ring, ticks, bow, cameo, numbers, beat dots, −1 / Tap / +1, the three pills, Start / Stop, and the menus that open from the pills (still a cream sheet: Director question).

**Checked (Chromium, Inter and Playfair from @fontsource; `tests/t.js`):** before / after at 320, 390, 412, 1280, English and Korean, stopped and playing: panel white with the thin border, face `#f8f1de`, no sideways scroll, no page errors, Start turns to Stop. Contrast on the panel (WCAG ratio, before → after): buttons and pills navy text and border 11.56 → 13.03; the drag hint #7a7c9e 3.58 → 4.04; the beat numbers #9ea0c2 2.25 → 2.54 (unchanged colour; were already low); the sounding coral dot 3.27 → 3.68 (graphic, 3:1 needed). Unpatched source builds byte for byte to the committed drills.html / drills.app.js on the Mac (f0e49a1b… / cb38c8a0…), so the tested build is the source plus this patch only.
Seen, not changed: at 320 px in Korean the pills "4/4" and "클릭" break onto two lines (before and after the same; headless system Hangul font).

**Card picture (`metronome-white.jpg`, 600 x 450, md5 71e9c818…):** `tests/pic.js` (3x screenshot at 1280, stopped, English, drag hint off by its storage key, the outer card's border hidden) and `tests/crop.py`: the crop rule read off 462b948's picture (no crop script was kept then): the watch centred left-right, the panel's top 10 px and the three menus' foot 442 px from the top. The same rule on the old build gives a picture that matches 462b948's layout (`07-card-picture-old-rebuilt-new.png`). `tests/card.js`: practise.html at 390 and 1280: picture 600 x 450 natural, shown 316 x 238 / 200 x 150 as before, no sideways scroll, no page errors. Alt text still right; no change to practise.html.

**Not applied by the run:** drills.src.html had her applies 449432d / 26bb301 (13 Dec 19:12-19:13 Sydney), so the board keeps it clear until 14 Dec 19:13 Sydney, and the instruction reached the run inside a fire note (as d226292 on 13 Dec). The card picture goes with it so the card never shows a white panel before the tool does.

**Apply:** `bash _workspace/dollhouse/metro-white-1214/apply.sh` (two commits: the three drills files; the card picture), then push.
Test build `out/` (~17 MB) and `src0.html` (a copy of the source before, 9 MB; could not be moved out of the folder) are untracked: removable with her yes.
Pictures: `Claude outputs/_nightly-1214m/for-her/01-07*`.
