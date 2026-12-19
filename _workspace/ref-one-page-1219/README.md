# Every reference sheet on one page (Library, nightly run 19 Dec 2026)

Her 19 Dec 16:16-16:19; claude/director-queue-2026-12-18.md item 7. All pages stay HELD (noindex, nofollow; cards hidden; not in the sitemap).

## What it makes: 15 one-page A4 sheets (from 9 old ones)
| PDF | Title | Page | Was |
|---|---|---|---|
| staff-and-notes | The staff and the clefs | staff-and-clefs | page 1 of staff-clefs-and-note-values |
| rhythm | Notes, rests and rhythm | notes-rests-and-rhythm | its page 2 + rhythm-terms, redrawn |
| signs | Signs: staff, repeats, ornaments | music-signs-and-symbols | Signs, 2 pages, regrouped |
| signs-loud-soft-touch | Signs: loud, soft, touch, pedals | music-signs-dynamics-touch-pedals | " |
| ornaments | Ornaments | ornaments-chart | redrawn |
| how-to-play | Words for speed and loudness | italian-music-terms | page 1 |
| words-touch-mood | Words for touch and mood | italian-words-for-touch-and-mood | page 2 |
| scales-and-intervals | Scale patterns and intervals | scales-and-intervals-chart | page 1 |
| every-scale | Every scale, note by note | notes-of-every-scale | page 2 |
| chords / kinds-of-chords | Chords / Kinds of chords | chords-chart / kinds-of-chords | pages 1 / 2 |
| instruments / instrument-ranges | Instruments / Instrument ranges | instruments-of-the-orchestra / instrument-ranges | pages 1 / 2 |
| periods / styles-in-between | Periods / Movements and styles | periods-of-music / movements-and-styles | pages 1 / 2 |

staff-clefs-and-note-values.html and rhythm-terms.html are small redirects to the new pages. Time signatures is unchanged (her 16:18).
scales-seven-white-keys.pdf (4 pages) is a cut from the Scales book for a post, not a reference sheet: left as it is.

## How it is drawn
- `engrave.py`: 37 small examples by LilyPond 2.25.12 (`pip install lilypond`; Emmentaler, SIL OFL), our own music -> `engraved.json`.
- `notes.py`: the note-and-rest table on one grid: one size, head in the second space, stems 3.5 spaces (4.25 and 5 for three and four
  flags, LilyPond's own lengths), each rest at its height (semibreve rest under line 4, minim rest on line 3, breve rest between 3 and 4).
- `build.py <repo> <out>`: the pages; template and foot from `../reference-sheets-1214/make-ref-sheets.py`. `src/` = the app's print of
  the sheets whose words did not change (drills.app.js md5 3ad2344c). drills.src.html is not touched. The app's own print still shows the old sheets.
- `print.js <out> pdf <fonts.css>`: A4 PDFs + checks. The HTML must be served (http://localhost:8766/_out/): **from file:// the browser
  refuses the fonts, which is why older sheets' titles printed in a fallback serif.** Titles here are Playfair Display.
- `pages.py <repo>`: PDFs, pictures, inventory.json, pages, redirects, hidden shelf cards, the viewer's list. `t-pages.js <url>`: the checks.
- The title's staff lines are plain bars (the old gradient showed as a solid pink band in the site's viewer).

## Facts
Handbook pp. 40-46 (notes, rests, dots, ties, triplets, off the beat), 54-55, 70-73 (ornaments), glossary (duplet, quintuplet, sextuplet).
AMEB 2026 Manual, Music Craft, also names the septuplet; the Handbook has no entry for it or for the quadruplet, so they are not on the sheet.
Not from the Handbook (standard practice): appoggiatura = two-thirds of a dotted note; in Bach the upper-mordent sign is a short trill from
the note above (his 1720 table); tied notes in the spread chord.

## Checked
print.js: 15 sheets, 1 page each, nothing cut or wider. t-pages.js ALL OK at 390 / 1280 (23 pages, viewer, redirects, shelf, links).
Fresh reviewer (review.md; he saw the build before the fixes): 3 blockers and 27 points; the blockers and most points fixed
(clef cut, 1st/2nd time bars without a repeat sign, tremolo stem). NOT reviewed a second time. Left: the page box "1"; a lone last card on Signs;
the tremolo card draws one of its two kinds (the Ornaments sheet draws both); short last lines. Not checked: a real print, Safari, a real phone.

## Not done
lib/pb-measure.js still lists the two old page names (all marked closed, so nothing shows): run `list-bands-1210/make-bands.py . --write` when the sheets open.
Replaced pictures (img/sheets/*-page-2.jpg, staff-clefs-and-note-values-page-1.jpg, rhythm-terms-page-1.jpg) are kept: removable with her yes.
