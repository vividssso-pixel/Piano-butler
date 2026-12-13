# Scales page at 320 px (Library; found by the 13 Dec nightly rooms run)

`printables/scales.html` (open, live) scrolled 12 px sideways on a 320 px phone: under 760 px the page is one grid column
`1fr`, and the two "Open the PDF →" buttons (`white-space:nowrap`, 14 px, padding 16 px; 142 px each) set that column's
minimum to 312 px in a 280 px content box. Under 360 px the buttons now take 12.5 px type and 10 px side padding.

Checked in Chromium (Inter from Google Fonts), before / after: 320 px scrollWidth 332 → 320, buttons 4 px inside their
cards; 340, 360, 390 and 1280 px unchanged (no sideways scroll; 390 and 1280 the same button sizes as before); no page
errors. The other 52 site pages carrying the Books & Sheets menu (practise.html, printables.html, the sheet and book pages,
the home) had no sideways scroll at 320 px; on practise.html and printables.html the menu wraps to two lines at 320 and 360.
Pictures: `Claude outputs/_nightly-1213f/for-her/`.

Apply: `bash _workspace/scales-page-320-1213/apply.sh` (md5 guard before and after; commits printables/scales.html alone).
