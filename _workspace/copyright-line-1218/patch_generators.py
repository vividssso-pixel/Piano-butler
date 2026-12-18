"""The generators behind the pages and sheets, so the next build keeps the one line. Run once from the repo root."""
import re, sys
LINE = '© 2026 Piano Butler. All rights reserved.'
LONG = '© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.'
FOOT = '© 2026 Piano Butler. Made for everyone learning the piano, by a practising piano teacher. Free for personal practice and teaching; please share a link to the page rather than the files.'
CLS = 'Free for personal and classroom use. Share the link, not the file. © Piano Butler'
SMALL = re.compile(r'[ \t]*<p class="small">Free\. No sign-up\. Print it at home or in the studio\.</p>\n')
W = '_workspace/'
J = {'page-frame-1215/patch.py': [('please share a link to the page rather than the files.</div>', LINE + '</div>')],
 'printables-doors/make-pages.py': [(FOOT, LINE), SMALL], 'scales-pieces/make-no3-page.py': [('Free. No sign-up. A4 PDF.', 'A4 PDF.')],
 'diary-sheets-1211/make-sheets.py': [(LONG, LINE)], 'weekly-practice-sheet/make-page.py': [SMALL],
 'pdf-viewer-1215/pocket.tmpl.html': [('© 2026 Piano Butler. Made by a piano teacher for lessons and home practice.', LINE)],
 'diploma-planner/make-pages.py': [SMALL], 'technical-checklists/make-pages.py': [SMALL], 'blank-paper-sheets/make-page.py': [SMALL],
 'blank-paper-sheets/make-blank.py': [(LONG, LINE)], 'blank-paper-sheets/make-blank-bc.py': [(LONG, LINE)], 'blank-paper-sheets/make-manuscript-1211.py': [(LONG, LINE)],
 'blank-paper-sheets/make-big-grand-1212b.py': [(LONG, LINE)], 'scales-key-pages-1213/make-key-pages.py': [(FOOT, LINE)],
 'book-v3/diary-line.py': [(LONG, LINE)], 'book-v3/diary.py': [(LONG, LINE)], 'book-v3/fun.py': [(CLS, LINE)], 'book-v3/pgames.py': [(CLS, LINE)], 'book-v3/bank.py': [(CLS, LINE)],
 'fingering-chart-1211/make-chart-1211b.py': [("© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. '\n        'Please share the link, not the file.", LINE)],
 'book-v3/practice-diary-src-1212c.html': [(LONG, LINE)], 'scale-fingering-chart-src-1211d.html': [(LONG, LINE)]}
for g in ('book-v3/gen.py', 'book-v3/printables-gen.py'):
    J[g] = [(' Free for personal and classroom use: please don’t sell or re-upload it, share this page’s link instead.', ''), ('© Piano Butler. Made by a piano teacher for lessons and home practice.', LINE)]
for f, rs in J.items():
    s = open(W + f, encoding='utf8', newline='').read(); n = 0
    for r in rs:
        if isinstance(r, tuple): k = s.count(r[0]); s = s.replace(*r)
        else: s, k = r.subn('', s)
        assert k >= 1, (f, r); n += k
    open(W + f, 'w', encoding='utf8', newline='').write(s); print(f, n)
