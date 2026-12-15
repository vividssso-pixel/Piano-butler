# Piece analysis: three free sample pages, HELD (15 Dec 2026)

Library, rooms run fired with the Director's note of 15 Dec 16:55 (her 16:53 "아 곡 분석이 낫겠다!", 16:54, 16:55 "너무 좋다.").
Plan: claude/whole-plan-2026-12-14.md ("The name and the standard"); fun rule: claude/fun-rule-2026-12-15.md.

## Pages (all HELD: robots noindex, nofollow; not in sitemap.xml; no link from any page)
- `analysis/bach-fantasia-c-minor-bwv-906.html`: Bach: Fantasia in C minor BWV 906 — analysis, background and how to play it
- `analysis/mozart-rondo-sonata-c-major-k545.html`: Mozart: Rondo from Sonata in C K. 545 — …
- `analysis/chopin-nouvelle-etude-1-f-minor.html`: Chopin: Nouvelle Étude No. 1 in F minor — …
- Media: `analysis/media/<slug>/` (three storybook clips as mp3, `clips.json` with line times, the engraved examples as navy
  SVG and their sound as mp3).

Folder: `analysis/` at the site root rather than `printables/analysis/`: these are reading-and-listening pages, not
sheets to print (the printables viewer, PDF routing and card scripts do not apply), and the short address matches the
product name, "Piece analysis", and the words people search ("<piece> analysis").

## Each page (the 'Know your piece' standard)
Listen first (the Butler and Clara, three clips, 2-3 minutes; the line being said shown under the player) · 1 who, when,
where, why, with one true story in a tinted box · 2 the period and four things you can hear · 3 the plan: a strip that
lights part by part, a table with bar numbers, engraved examples with ▶ Listen, a moving picture (Bach: the crossing
hands; Chopin: three against four on a twelve-step grid; Mozart: the rondo strip) · 4 at the piano, and why · 5 every
term and sign in the piece · three likely questions with answer outlines · "Explain it in your own words" (the five
points) · Bach: a link to Styles through time, Baroque 1 (held). No exam board, exam, grade or series named (checked by
the test). GA4: `analysis_play` {clip}, `analysis_example` {ex}, `analysis_done`, each with `piece` and `held: true` while
the page is noindex.

## Build (cloud workspace; Python 3.12+, LilyPond 2.24+ from PyPI `lilypond`, Kokoro, FluidSynth + FluidR3_GM)
1. `engrave.py out` → examples (.svg navy, .midi). Notes typed by us from the public-domain scores in SOURCES.md.
2. `build_audio.py <book-v3 dir> out <site>/analysis` → clips (the book's audio.py voices; one voice per sentence with
   the Italian and French words in the speaker's own voice).
3. `make_pages.py out <site>/analysis` → the three pages. ONE generator: add a dict to pieces.py, examples to
   engrave.py, clips to scripts.py.
4. `node serve.js <site> 8765 & node t-analysis.js` → checks at 390 and 1280.

## Checked (15 Dec)
- Facts: SOURCES.md (34 rows + periods); bar numbers counted on the cited scores (rendered in her Chrome, read only) and
  computed by LilyPond from the Mutopia files (count-bars.txt).
- Fresh reviewer: review.md (6 blockers fixed, 9 points applied).
- t-analysis.js, cloud Chromium, all three pages at 390 (2x) and 1280: robots noindex, nofollow; no sideways scroll;
  every picture loads; no page errors; no failed request; no exam word; clip 1 plays and the shown line follows the
  audio (it reaches the example line); the example ▶ Listen plays and stops; the plan strip and the moving pictures move.
  ALL OK. Not checked: a real phone, Safari, her ear (the voices, the Italian words).

## For the Director
1. Folder `analysis/` (above). Rec. keep.
2. Titles use an em dash, as in the note (“… — analysis, background and how to play it”). Rec. keep.
3. The Chopin page does not say where it was written (no source read today). Rec. add with a source when the series grows.
4. Bach's dynamics: the page says the 1890 score prints none and asks the player to choose and explain. Rec. keep.
5. Storybook audio is a page-only player (not in Read & listen). Rec. as Baroque 1: move later if the series opens.
