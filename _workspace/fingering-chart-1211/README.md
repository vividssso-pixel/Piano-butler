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
