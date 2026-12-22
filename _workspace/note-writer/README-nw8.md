# Note Writer Book 8 "F♯, C♯, G♯, F, B♭, E♭ minor and the melodic minor" (Minor keys 2; letters only), 22 Dec 2026

Generator: `nw8.py` (from nw7.py), with `gen.py` gaining the double sharp ('Fx4': sign 'x', glyph U+1D12A from Noto
Music, also in the text fonts through a unicode-range face) and ACC_SHIFT (Book 8 moves a signed note 4 mm right in its
cell). Weeks: harmonic minor, 1 F♯ minor treble (E♯), 2 F minor bass (E♮), 3 C♯ minor treble (B♯), 4 B♭ minor bass
(A♮; = A♯ minor), 5 G♯ minor treble (F double sharp), 6 E♭ minor bass (D♮; = D♯ minor); melodic minor, 7 A minor treble,
8 G minor bass, 9 E minor treble, 10 D minor bass; 11-12 review weeks (F♯ minor treble, B♭ minor bass). 65 pages.

Melodic minor lines: a 6th or 7th that steps up to the next note is raised, one that steps down follows the key
signature; any other move is not used; a raised 6th goes on to a raised 7th; a raised note is never reached by a step
down from the other changing note (no G, F♯, G♯ turn). "Find them first" there colours every 6th and 7th.

Build: `python3 nwfit.py letters 8`; `python3 check_lines8.py` (36 lines, 0 problems; also the melodic rule and the
harmonic minor); print with Chrome; `python3 parts.py "<pdf>" <outdir> 8`; `python3 shelf_nw8.py "<Books - latest>/index.html" <outdir>/parts.json`.

Review: a fresh reviewer found no wrong fact (relative pairs, key signatures incl. six flats, raised 7ths, double sharp,
enharmonic statements, about 110 names, all lines by script). Fixed after it: the G, F♯, G♯ turn (rule above + new
wording "steps up to the next note"), a gap between the key signature and the first cell, signed notes moved further
from the thin lines, the double sharp clear of its head, fewer notes a line, how-to page (week 7, weeks 7-10 colouring),
cover and certificate wording. Not reviewed again. Left: in the busiest name rows a sign can still come close to the
thin line before it; no triplets in this book's lines (the one-count rule rarely allows them).
