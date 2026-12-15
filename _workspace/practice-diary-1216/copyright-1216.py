#!/usr/bin/env python3
# Practice diaries: the copyright line of her 16 Dec 00:10 call (claude/decision-copyright-line-2026-12-16.md), nightly run 16 Dec 04:50 Sydney.
# Old: "© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file."
# 12 weeks (A4, p. 2): "© 2026 Piano Butler. All rights reserved." (p. 2 already says "How to use it, step by step, and a new copy:
#   thepianobutler.com/printables/practice-diary.html" beside its QR, so the reprint line is there).
# Mini (A5, p. 2, no QR or address on the page): two lines, as the decision gives them:
#   "Free to print again: thepianobutler.com/printables/pocket-practice-diary.html" / "© 2026 Piano Butler. All rights reserved."
#
# python3 copyright-1216.py html <src-1212c.html> <mini-1211.py> <workdir>
#     writes diary-old.html / diary-new.html (the 12-week source, before / after) and mini p. 2 alone (p2-old/new.html) and
#     on one A4-landscape booklet sheet (bk-old/new.html). mini-1211.py's inputs as its README says (/tmp/claude-0/diary/new.html,
#     new-1211.html, /tmp/claude-0/eviz/cameo.svg, weeks.json in the cwd from practice-diary-mini-src-1201.tgz).
# then: node ../practice-diary-1211/r.js <abs html> <pdf> for each; python3 ../practice-diary-1211b/booklet-1211b.py diary-new.pdf diary-new-booklet.pdf
# for the booklet: run mini-1211.py itself in <workdir> (also needs /tmp/claude-0/cof/cof.py from the tgz and books/read/index.html at
#   /mnt/user-data/uploads/Piano Butler/books/read/), then booklet.html -> booklet-new.html with OLDM -> NEWM, r.js both (booklet-old.pdf, booklet-new.pdf)
# python3 copyright-1216.py pdf <workdir> <live mini.pdf> <live mini-booklet.pdf>
#     writes mini.pdf (live with p. 2 replaced) and mini-booklet.pdf (live with side 2 replaced by side 2 of booklet-new.pdf).
import re, sys, os
OLD12 = '<p class="sm">© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.</p>'
NEW12 = '<p class="sm">© 2026 Piano Butler. All rights reserved.</p>'
OLDM = '<p style="font-size:11px;color:#8a8cb0;margin-top:6px">© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.</p>'
NEWM = '<p style="font-size:11px;color:#8a8cb0;margin-top:6px">Free to print again: thepianobutler.com/printables/pocket-practice-diary.html<br>© 2026 Piano Butler. All rights reserved.</p>'
if sys.argv[1] == 'html':
    src, mini_py, wd = sys.argv[2:5]
    h = open(src).read(); assert h.count(OLD12) == 1
    open(os.path.join(wd, 'diary-old.html'), 'w').write(h); open(os.path.join(wd, 'diary-new.html'), 'w').write(h.replace(OLD12, NEW12))
    s = open(mini_py).read(); g = {}; exec(s[:s.index('# 3-4 about, goals')], g)
    p2, head, CSS = g['pages'][1], g['head'], g['CSS']; assert p2.count(OLDM) == 1
    BCSS = re.search(r"BCSS = '(.*?)'\n", s).group(1)
    for nm, p in (('old', p2), ('new', p2.replace(OLDM, NEWM))):
        p = p.replace('<div class="foot"><span>0</span>', '<div class="foot"><span>2</span>')
        hh = (head.replace('</head>', CSS + '</head>') + '<body>' + p + '</body></html>').replace('@page { size: A4; margin: 0 }', '')
        open(os.path.join(wd, f'p2-{nm}.html'), 'w').write(hh)
        bh = hh[:hh.index('<body>')].replace('@page{size:A5;margin:0} html{zoom:0.7045}', '') + BCSS + '<body><div class="sheet">' + p + p + '</div></body></html>'
        open(os.path.join(wd, f'bk-{nm}.html'), 'w').write(bh)
    print('html written')
else:
    import fitz
    wd, lm, lb = sys.argv[2:5]
    L = fitz.open(lm); o = fitz.open(); o.insert_pdf(L, to_page=0); o.insert_pdf(fitz.open(os.path.join(wd, 'p2-new.pdf'))); o.insert_pdf(L, from_page=2)
    o.set_metadata(L.metadata); o.save(os.path.join(wd, 'mini.pdf'), garbage=3, deflate=True)
    # booklet side 2 (p. 2 left, p. 31 right) taken whole from mini-1211.py's booklet.html with the line changed (booklet-new.pdf);
    # its unchanged render (booklet-old.pdf) equals the live side 2 pixel for pixel; no clipped copies, so no hidden old text
    B = fitz.open(lb); o = fitz.open(); o.insert_pdf(B, to_page=0); o.insert_pdf(fitz.open(os.path.join(wd, 'booklet-new.pdf')), from_page=1, to_page=1); o.insert_pdf(B, from_page=2)
    o.set_metadata(B.metadata); o.save(os.path.join(wd, 'mini-booklet.pdf'), garbage=3, deflate=True); print('pdfs written')
