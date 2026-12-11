# Scale fingering chart, 11 Dec 2026 (her, relayed by the Director 20:53)

`make-chart-1211b.py <_workspace/scale-fingering-chart-src-1211.html> <_workspace/scale-fingering-chart-src-1211b.html>`, then
`node _workspace/printables-doors/print-chart.js <src-1211b.html> printables/pdf/sheets/scale-fingering-chart.pdf` (Inter installed; the cloud workspace has it),
and the two pictures as make-pictures.sh (`pdftoppm -r 110 … -page-1`, `-r 73.3` card).

Changes: column heads R · L · B (centred on the circles, letter-spacing 0); key line gains "R = right hand · L = left hand · B = both hands";
foot as the four diary sheets (address + "© 2026 Piano Butler. Free to print …" left, QR to `?from=pdf` right, no bow tie); the Scales book line
ends the first side note. To keep one page with the taller foot: row padding 1.05 → 1.0 mm, gap between the tables 5 → 4 mm, key-line gap 6 → 4.5 mm.

Checked: one A4 page, fonts embedded, QR decoded; the two tbody blocks byte-equal to the 1211 source; PDF text lines with finger numbers equal to the
old PDF except the key line; heads centred on their circles (0.00 mm offset); looked at 300 dpi; last ink 8.6 mm above the page edge (as before).
Page: "On the page" line and extras.json / inventory.json say "R, L and B"; the meta / og / ld+json description no longer ends "each time a."

Opening (her word): `bash apply.sh` (robots, its card on the Single pages shelf, sitemap; one commit). Tested on a copy: shelf shows the chart + the
four diary sheets, sitemap parses. List bands are a separate step (see apply.sh).

11 Dec 2026, 21:10-21:40 Sydney (her 20:53-20:54, Director's note 21:07): **both names on the six keys where the circle of fifths overlaps**, as on My circle of fifths:
B / C♭, C♯ / D♭, F♯ / G♭ and G♯m / A♭m, D♯m / E♭m, A♯m / B♭m (C♯m and F♯m one name). `make-chart-1211c.py <src-1211b.html> <src-1211c.html>`, then print and
pictures as above. The second name is 9.5 pt after a thin grey slash; the key column 16 → 22 mm and the two finger columns 36 mm each on one fixed grid
(table-layout fixed), so the major and minor tables now line up exactly (before, auto layout put the minor columns 0.75 mm to the right). Checked:
the 48 finger strings byte-equal to src-1211b; one A4 page; same fonts as 85b8f80; QR decoded; last ink 8.6 mm above the edge (as before); widest
key name 18.1 mm in its 22 mm column, ~4 mm clear of the right-hand numbers; looked at 300 dpi. apply.sh unchanged (it opens the page, card and
sitemap; the file names of the PDF and pictures are the same; dry run after the rebuild: shelf = the chart + the four diary sheets).
Pictures for her: `Claude outputs/_nightly-1211f/for-her/4-*.png` (whole page), `5-*` and `6-*` (key columns enlarged).

11 Dec 2026, ~21:40-22:00 Sydney (her 21:35 "크기 맞춰줘", Director's note 21:36): **both names the same size**. `make-chart-1211d.py <src-1211c.html> <src-1211d.html> 24`,
then print and pictures as above. The second name is now PF 900 12 pt like every single name (the 9.5 pt rule removed); its "m" the ordinary 7 pt Inter small
(the 6 pt rule removed); the slash stays light (weight 400, grey); on the three major rows the empty `<small>` no longer leaves a gap before the slash
(`small:empty{margin-left:0}`). Key column 22 → 24 mm in both tables, so the right- and left-hand columns move 2 mm right in both and still line up.
Checked on the rendered page: widest name (D♯m / E♭m) ends 4.3 mm before the right-hand numbers (as before); right-hand numbers 6.1 mm inside their column,
left-hand 6.1 mm before the circles; the 48 finger strings byte-equal to src-1211c (948b3a6); one A4 page; same fonts as 948b3a6; QR decoded; last ink 8.6 mm
above the edge (as before); looked at 300 dpi. PDF and both pictures rebuilt under the same names, so apply.sh still opens the rebuilt sheet (dry run checked).
Pictures for her: `Claude outputs/_nightly-1211h/for-her/`.
