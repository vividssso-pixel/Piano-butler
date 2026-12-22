# Nightly rooms run, 23 Dec 2026 (04:50 Sydney): checks of the six unpushed commits + one Dollhouse patch

Read-only checks of HEAD 30eb972 (origin/main..HEAD = 4e1084e, e4f8c06, 26ed0b1, c1dc840, c10d844, 30eb972), in cloud Chromium on a `git archive` of HEAD. Nothing in the product was changed.

## Results
- Studio, teacher-dashboard.html at HEAD: t-j2 and t-j3 at 1280 and 390 ALL OK (10 and 32 checks); t-f19, t-f18, t-f17, t-f13-dash at 1280 and 412 ALL OK; with F19_AUTOTAB=1 FEES_VIEW=cards: t-f16 (39), t-f16-split, t-f14-on18, t-f15-on18 ALL OK. `SCHEDULE_DATA` / `bulkImport` 0 times in the page.
- Dollhouse: `node tools/precompile.js` on HEAD's drills.src.html gives drills.html, drills.app.js and both ear-training pages byte for byte (v=5a2424523d). ear-training/ and ear-training/grade-4/ at 320/390/1280: 0 errors, no sideways scroll. drills.html at 320: sideways scroll (see below).
- Library: the 37 repertoire list pages changed by e4f8c06 / c1dc840, index.html and home-preview.html at 320/390/1280: 0 errors, no sideways scroll (React 18, Babel as each page loads it, Tailwind browser build, Inter/Playfair from @fontsource). The 34 data .js files: node --check OK.

## Patch here, NOT applied: p-aural-chip.py
drills.html (the music map) at a 320 px phone: the chip "♪ Ear training: the aural tests, Beginner to Grade 8" is 374 px wide, so the whole page scrolls sideways. Old (d8aa2f1, 18 Nov), not from tonight. The patch lets the chip wrap (maxWidth 100%, normal white-space, left aligned). Tested on a scratch copy of HEAD: precompile v=6c0fc34e0a; drills.html and ear-training/ at 320/390/1280: 0 errors, no sideways scroll; the chip shows on two lines at 320. Not applied: drills.src.html is under the Dollhouse window's open claim and changed within 24 h (30eb972).

To apply (Dollhouse window, or a run once the claim clears):
    python3 _workspace/night-1223/nightly/p-aural-chip.py && node tools/precompile.js
then re-check at 320/390/1280 and commit drills.src.html, drills.html, drills.app.js and the two ear-training pages.
