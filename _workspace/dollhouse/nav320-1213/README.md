# The site views of drills.html at 320 px (Dollhouse; board item 8, found 13 Dec)

Prepared and checked by the nightly rooms run, 13 Dec 2026 18:30-19:00 Sydney. **NOT applied**: drills.src.html had
4b916e9 (the metronome fix, applied 13 Dec 18:18 Sydney) within 24 hours. Free after 14 Dec 18:18 Sydney, or by her.

## The faults (measured in Chromium, Inter from Google Fonts)
1. The site head's menu (Find pieces · Learn & Practise · Books & Sheets; `SfSiteHead`, used by `?tool=scale-finder`,
   `?tool=metronome&site=1` and the site's Ear training) was one `nowrap` row 339 px wide: at 320 px every site view
   scrolled 19 px sideways and "Books & Sheets" was cut.
2. The Butler's Metronome's −1 / Tap / +1 row (72 + 96 + 72 px and two 10 px gaps) was wider than the cream panel's
   content box below about 370 px: 23 px over on each side at 320, 3 px at 360.

## The change (two exact-once replacements in drills.src.html; patch.py stops otherwise)
1. The menu may wrap (`flexWrap:'wrap'`, 4 px between lines, 14 px between links; each link stays whole).
2. Under 380 px: −1 and +1 56 px, Tap 72 px, 44 px tall, 15 px type, 6 px gaps. 380 px and wider unchanged.

## Checked (tests/: t.js, f.js, open.js; React 18.2 from npm, outside requests stubbed except fonts; builds in before/ and after/)
- 320 / 360 / 375 / 390 / 1280 px, the committed build ("before") and the patched build ("after"), on the metronome,
  the Scale finder and Ear training (Prelim): before, 19 px sideways scroll at 320 on all three; after, none at any width;
  the menu takes two lines at 320 only (one at 360 and wider, as before); the metronome row sits inside the panel with
  9 / 29 / 37 px to spare at 320 / 360 / 375; 390 and 1280 px identical to before; the dial still centred (17 px each side).
- At 320: +1 → 89, −1 → 88, Tap works; no page errors anywhere.
- The Mac's own build: src fc105e92…, drills.app.js 5d273d2c…, drills.html e17ea34e… (apply.sh checks these).
- Pictures: `Claude outputs/_nightly-1213f/for-her/04-09*`.

## Apply
`bash _workspace/dollhouse/nav320-1213/apply.sh` (guards on 4b916e9's drills.src.html, 03beab14…). The Ear training fix
(`_workspace/dollhouse/ear-site-1213/apply.sh`) guards on the same file: whichever goes second must be re-guarded by a run
(the two touch different lines). Test build `out/` (~17 MB) and `tests/open-stub.js` (a stray copy), untracked: removable with her yes.
