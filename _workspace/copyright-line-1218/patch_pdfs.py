"""ONE copyright line in every book PDF: "© 2026 Piano Butler. All rights reserved." (her 18 Dec 2026 22:52).
Text-only redaction of the old notice; the new line in the notice's own size and colour, at its place, plain zero (Figtree).
Usage: patch_pdfs.py <fonts dir> <src root> <dst root>   (paths from pdfs.txt beside this file)"""
import sys, os, re, pymupdf
F, SRC, DST = sys.argv[1:4]; H = os.path.dirname(os.path.abspath(__file__))
R, Z = os.path.join(F, 'AtkinsonHyperlegible-Regular.ttf'), os.path.join(F, 'zero-r.ttf')
fr, fz = pymupdf.Font(fontfile=R), pymupdf.Font(fontfile=Z)
PARTS = [('AtkR', fr, '© 2'), ('Zero', fz, '0'), ('AtkR', fr, '26 Piano Butler. All rights reserved.')]
BOOK = re.compile(r'^© 2026 Clara Music Pty Ltd, trading as Piano Butler\. All rights reserved\. No part of this book may be copied, stored or shared, in print or online, without written permission, except short quotations in a review\.$')
LONG = re.compile(r'^© 2026 Piano Butler\. Free to print as many copies as you like for yourself, your family or your students\. Please share the link, not the file\.$')
CHDS = re.compile(r'^© 2026 Clara Sohyun Park · Piano Butler\. Free to print as many copies as you like for yourself, your family or your students\. Please share the link, not the file\. (Piano Butler is independent and is not affiliated with AMEB, ABRSM or Trinity College London\.)$')
CLASS = re.compile(r'^Free for personal and classroom use\. Share the link, not the file\.\s*© Piano Butler$')
def lines(p): return sorted(([(s['text'], s['size'], s['color'], s['bbox'], s['origin']) for s in l['spans'] if s['text'].strip()] for b in p.get_text('dict')['blocks'] for l in b.get('lines', [])), key=lambda l: (round(l[0][4][1], 1), l[0][4][0]) if l else (0, 0))
def rgb(c): return tuple(((c >> k) & 255) / 255 for k in (16, 8, 0))
def wid(parts, size): return sum(f.text_length(t, fontsize=size) for _, f, t in parts)
def put(p, x, y, parts, size, col):
    for n, f, t in parts: p.insert_text((x, y), t, fontname=n, fontsize=size, color=rgb(col)); x += f.text_length(t, fontsize=size)
tot = 0
for rel in open(os.path.join(H, 'pdfs.txt'), encoding='utf8').read().split('\n'):
    if not rel: continue
    d = pymupdf.open(os.path.join(SRC, rel)); done = []
    for n, p in enumerate(d):
        L = []
        for l in lines(p):   # join spans of one baseline that belong together (the sheets split a line into two 'lines')
            if l and L and abs(L[-1][0][4][1] - l[0][4][1]) < .2 and 0 <= l[0][3][0] - L[-1][-1][3][2] < 8: L[-1] += l
            elif l: L.append(list(l))
        tx = lambda l: ''.join(('' if i == 0 or l[i][3][0] - l[i-1][3][2] < 1 else ' ') + s[0] for i, s in enumerate(l)).strip()
        hits = [i for i, l in enumerate(L) if '©' in tx(l)]
        for i in hits:
            if tx(L[i]) == '© Piano Butler':   # the activity sheets that print the notice on two lines, right-aligned
                q = next(m for m in L[:i][::-1] if tx(m).endswith('Share the link, not the file.')); q = q[next(j for j, z in enumerate(q) if z[0].startswith('Free for personal')):]
                assert CLASS.match(tx(q) + ' ' + tx(L[i])) and L[i][0][4][1] - q[0][4][1] < 16; L[i] = q + L[i]; two = L[i][-1][4][1]
            else: two = None
            l = L[i]; k = next((j for j, s in enumerate(l) if s[0].startswith(('©', 'Free for personal'))), None); l = l[k:]; x0, y0 = l[0][4]; size, col = l[0][1], l[0][2]
            grp = [l]
            for m in L[i+1:]:
                if len(grp) < 4 and m[0][1] == size and m[0][2] == col and abs(m[0][4][0] - x0) < .6 and 0 < m[0][4][1] - grp[-1][0][4][1] < size * 1.8: grp.append(m)
            full = lambda g: re.sub(r'\s+', ' ', ' '.join(tx(q) for q in g)).strip()
            kind = None
            for c in range(len(grp), 0, -1):
                for nm, rx in (('BOOK', BOOK), ('LONG', LONG), ('CHDS', CHDS), ('CLASS', CLASS)):
                    if rx.match(full(grp[:c])): kind = nm; grp = grp[:c]; break
                if kind: break
            assert kind, (rel, n + 1, full(grp))
            rm = [s for g in grp for s in g]; after = []
            pitch = grp[1][0][4][1] - y0 if len(grp) > 1 else 0
            if kind == 'BOOK':   # the sentence under it moves up by the lines that went
                after = [g for g in L[i+1:] if g[0][4][1] > grp[-1][0][4][1] and g[0][4][1] < grp[-1][0][4][1] + 60]
                rm += [s for g in after for s in g]
            for s in rm: p.add_redact_annot(pymupdf.Rect(s[3]), fill=False)
            p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
            p.insert_font(fontname='AtkR', fontfile=R); p.insert_font(fontname='Zero', fontfile=Z)
            put(p, max(q[3][2] for q in l) - wid(PARTS, size) if kind == 'CLASS' else x0, two or y0, PARTS, size, col)
            if kind == 'CHDS': put(p, x0, y0 + pitch, [('AtkR', fr, CHDS.match(full(grp)).group(1))], size, col)
            for g in after: put(p, g[0][4][0], g[0][4][1] - pitch * (len(grp) - 1), [('AtkR', fr, tx(g))], g[0][1], g[0][2])
            done.append(f'{n+1}{kind}')
    assert done, rel
    d.subset_fonts(); o = os.path.join(DST, rel); os.makedirs(os.path.dirname(o), exist_ok=True); d.save(o, garbage=3, deflate=True); tot += len(done)
    print(rel.split('/')[-1], ' '.join(done)[:120])
print('notices replaced:', tot)
