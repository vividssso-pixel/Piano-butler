# Page frame sample (15 Dec 2026)

Her words 15 Dec: 13:31, 13:38-13:40 ("위아래", "흰색 바탕이어도 너무 비어 보이지 않아서", "내용이랑 선이 맞아야 해", "제목도 이렇게 오선 안에"); claude/decision-backgrounds-2026-12-15.md item 4. Director's note 16:58.

## The snippet
- `lib/pb-frame.css` and `lib/pb-frame.js` (shared; `?v=1215`).
- HTML, inside the page's content column (`.wrap`):
  - top, first thing in `.wrap`:
    `<header class="pbf-head"><div class="pbf-run"><span><b>Piano Butler</b> · Free printable<span class="pbf-site"> · thepianobutler.com</span></span><span class="pbf-name">PAGE NAME</span></div><div class="pbf-rules" aria-hidden="true"></div></header>`
  - title (in place of the page's h1):
    `<div class="pbf-title"><span class="pbf-stub" aria-hidden="true"></span><h1>TITLE</h1><span class="pbf-fill" aria-hidden="true"></span></div>`
  - bottom, last thing inside the closing note (`<div class="note pbf-note">`):
    `<div class="pbf-foot" aria-hidden="true"><span class="pbf-plaque">Piano Butler</span></div>`
  - `<link rel="stylesheet" href="/lib/pb-frame.css?v=1215">` in the head, `<script src="/lib/pb-frame.js?v=1215" defer></script>` before the page's scripts.
- Measured from the sheet staff-and-notes.pdf p. 1 (200 dpi): running head; thick rule; thin rule with dots hanging from it (dot : period = 7.5 : 14.5); a hairline, then five staff lines, 1 and 5 full width, 2-4 stopped for the title (a short stub on the left), capitals standing on line 4; bottom: thin rule, four rows of checks, thin rule, a double-bordered plaque in the middle.
- Web sizes: rules 3 / 1.5 px, dots 5 x 7 px every 10 px; staff space 12 px (10 px under 600 px), lines 2 px, title Playfair Display 900 at 3.8 staff spaces (45.6 px); checks 6 px, band 27 px; plaque Playfair 700 15 px.
- pb-frame.js shrinks the staff with the title until it fits with two spaces of staff each side; below a 22 px title it wraps (pbf-multi). Never clipped.
- Under 600 px the running head drops " · thepianobutler.com" and is 10 px.

## Sample pages (held, noindex; no public change)
printables/key-signatures-chart.html, printables/practice-diary.html (patch.py, exact-once; the h1 moves out of the left / right column into the staff above both columns; the note loses its grey top line).

## Checked (t-frame.js, cloud Chromium, Playfair Display and Inter from @fontsource)
Content column vs band edges (left, right, CSS px), both pages:
| width | column | head, rules, title, foot |
|---|---|---|
| 320 | 20 / 300 | 20 / 300 |
| 390 | 20 / 370 | 20 / 370 |
| 768 | 20 / 748 | 20 / 748 |
| 1280 | 140 / 1140 | 140 / 1140 |
Title size: 390 px 30.7 px (key signatures) / 31.0 px (diary), staff space 8.1-8.2 px; 320 px 23.8 / 24.0 px; 768 and 1280 45.6 px. No clipping, no sideways scroll, no page errors. Without the fonts (Georgia) the frame also holds.
Pictures: Claude outputs/_nightly-1215w/for-her/.
