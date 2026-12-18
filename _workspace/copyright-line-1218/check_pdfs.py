"""Nothing but the notice changed: words, page count and size, fonts embedded, and pixels outside the notice's own band."""
import sys, os, re, pymupdf, numpy as np
A, B = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); bad = 0
OLD = [r'© 2026 Clara Music Pty Ltd.*?in a review\.', r'© 2026 (?:Clara Sohyun Park · )?Piano Butler\. Free to print as many.*?not the file\.', r'Free for personal and classroom use\. Share the link, not the file\. © Piano Butler']
NEW = '© 2026 Piano Butler. All rights reserved.'; nn = 0
words = lambda p: re.sub(r'\s+', ' ', ' '.join(w[4] for w in sorted(p.get_text('words'), key=lambda w: (round(w[3]), w[0]))))
for rel in filter(None, open(H + '/pdfs.txt', encoding='utf8').read().split('\n')):
    a, b = pymupdf.open(os.path.join(A, rel)), pymupdf.open(os.path.join(B, rel)); e = []
    if len(a) != len(b): e.append('pages')
    for n, (p, q) in enumerate(zip(a, b)):
        if p.rect != q.rect: e.append(f'{n+1} size')
        x, y = words(p), words(q); has = '©' in x
        if has:
            for o in OLD: x = re.sub(o, NEW, x)
            nn += y.count(NEW)
            if 'not the file' in y or 'Clara Music' in y or NEW not in y: e.append(f'{n+1} notice')
        if sorted(x.split()) != sorted(y.split()): e.append(f'{n+1} words {set(x.split()) ^ set(y.split())}')
        i, j = (np.frombuffer(z.get_pixmap(dpi=80).samples, np.uint8).reshape(z.get_pixmap(dpi=80).h, -1) for z in (p, q))
        d = np.where((np.abs(i.astype(int) - j) > 24).any(1))[0]
        if len(d) and not has: e.append(f'{n+1} pixels changed')
        if has and len(d) and (d.max() - d.min()) * .9 > 100: e.append(f'{n+1} band {d.min()}-{d.max()}')
    for q in b:
        for f in q.get_fonts():
            if f[1] in ('n/a', '') and f[2] != 'Type3': e.append('font ' + f[3])
    if e: bad += 1; print('BAD', rel[-60:], e[:5])
print('new lines:', nn, 'files bad:', bad)
