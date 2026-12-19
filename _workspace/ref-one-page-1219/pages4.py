#!/usr/bin/env python3
"""python3 pages4.py <repo root> <pdf dir>: the three drawn sheets into printables/ (PDF without the page number, page and card pictures). The web pages stay as they are."""
import sys, shutil, subprocess
R, D = sys.argv[1:3]; P = R + '/printables/'
for slug, page in (('cadences-and-melody',) * 2, ('non-chord-notes',) * 2, ('chromatic-and-transposition', 'chromatic-chords-and-transposition')):
    f = f'{D}/{slug}.pdf'; shutil.copy(f, f'{P}pdf/sheets/{slug}.pdf')
    for dpi, q, out in ((110, 82, page + '-page-1'), (73.3, 85, slug)):
        subprocess.run(['pdftoppm', '-r', str(dpi), '-jpeg', '-jpegopt', f'quality={q}', '-singlefile', f, f'{P}img/sheets/{out}'], check=True, stderr=subprocess.DEVNULL)
