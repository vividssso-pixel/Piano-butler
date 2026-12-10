# The Scales book in nine pieces: ONE sample, No. 3 (Library, 10 Dec 2026 evening run)

Her 10 Dec 17:14 (moved to 20:45), relayed by the Director room: one sample, held (noindex, not in the sitemap, no card). The other eight are NOT built; after her OK each is one dict (PIECE) in make-no3-page.py and one page list in make-no3-pdf.py.

Nothing new is written: the rule, the three "Practise it like this" lines and the pictures are the book's own (printables/pdf/scales.pdf pp. 7-10: p. 7 right-hand rule, p. 8 left-hand rule and "Hands together", p. 9 instruction, pp. 7-8 circle line).

Files: printables/scales-seven-white-keys.html, printables/pdf/sheets/scales-seven-white-keys.pdf (book pp. 7-10 unchanged + a foot line and a QR to the page with ?from=pdf), printables/img/sheets/scales-seven-white-keys*.jpg (page pictures, C major keyboard crop). Download event item `scales-no3`; Scale finder link `drills.html?tool=scale-finder&key=F&from=scales-no3`; whole book `scales.html?from=scales-no3`.
Pin (prepared, not posted): _workspace/pins/scales-seven-white-keys/ (pin.png 1000x1500, pin.txt), all pins on _workspace/pins/index.html.

Build (cloud workspace: Playwright, Inter, pypdf, qrcode): python3 make-no3-pdf.py printables/pdf/scales.pdf printables/pdf/sheets/scales-seven-white-keys.pdf; pictures with pdftoppm (-r 110 page-N, -r 73.3 thumbnail of page 3; the keyboard crop from page 3 at 200 dpi); python3 make-no3-page.py <repo>.

Checked: book pp. 7-10 and the cut pages identical above the foot band (fresh reviewer, pixel compare); 112 + 16 finger numbers correct; every page sentence traced to the book; reviewer's 3 wording points and the foot-band position fixed; QR decoded; fonts embedded; page at 390/1280: no errors, no sideways scroll, one `download` per click.
