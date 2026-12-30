"""One cover for every printed book (Sohyun, 28 Dec 2026: 'no pictures, minimal, like the Handbook', 'everything unified',
the title itself says 'Lesson Book 1'). The geometry is the Practice Diary's and the Handbook's own cover.
Only page 1 changes; run it again after a book is rebuilt:   python3 covers.py            (safe to repeat)"""
import io, os, shutil, sys
import pikepdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
HERE = os.path.dirname(os.path.abspath(__file__)); SHELF = os.path.join(HERE, '..', '..', 'Claude outputs', 'Books - latest')
W, H = 594.96, 841.92; NAVY, CORAL, SOFT = HexColor('#26296b'), HexColor('#e4572e'), HexColor('#4a4d86')
for n, p in (('T', '../placement-1228/pf-lnum.ttf'), ('R', '../level-books/fonts/zero-r.ttf'), ('S', '../level-books/fonts/signs.ttf')):
    pdfmetrics.registerFont(TTFont(n, os.path.join(HERE, p)))
def line(c, y, s, z):   # centred; sharps and flats from the signs font
    parts = []
    for ch in s:
        f = 'S' if ch in '♯♭' else 'R'
        if parts and parts[-1][0] == f: parts[-1][1] += ch
        else: parts.append([f, ch])
    x = W / 2 - sum(pdfmetrics.stringWidth(t, f, z) for f, t in parts) / 2
    for f, t in parts: c.setFont(f, z); c.drawString(x, y, t); x += pdfmetrics.stringWidth(t, f, z)
def spaced(c, y, s, z, k, w0):
    k = (w0 - pdfmetrics.stringWidth(s, 'R', z)) / (len(s) - 1)   # spread to the Diary's width
    w = pdfmetrics.stringWidth(s, 'R', z) + k * (len(s) - 1); o = c.beginText(W / 2 - w / 2, y); o.setFont('R', z); o.setCharSpace(k); o.textOut(s); o.setCharSpace(0); c.drawText(o)
def cover(title, lines, dark=False):   # dark: the Handbook's navy, for the Lesson books (her 28 Dec)
    # dark='coral': the Note Writer (her 29 Dec: 'a red cover, surely?'), as on the shelf
    # dark='white': the same layout on white, for the free practice books: Scales, Chords, Practice Diary (her 29 Dec 18:53)
    fam = dark in ('coral', 'white'); wh = dark == 'white'; red = dark == 'coral'; dark = dark and not wh; ink, soft, frame = (white, HexColor('#fde3da'), HexColor('#f7c4b3')) if red else (white, HexColor('#c3c4dc'), HexColor('#a5a6c6')) if dark else (NAVY, SOFT, NAVY)
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(W, H)); c.setFillColor(CORAL if red else NAVY if dark else white); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(frame); c.setLineWidth(2.8); c.rect(22, H - 820, 551, 798)
    # the Note Writer (her 29 Dec): the bow tie on top, the title under it (no 'The Piano Butler': the site's name is at the foot), 'Book 1' in the middle, its name under it
    c.setFillColor(ink)
    if not fam: spaced(c, H - 318, 'THE PIANO BUTLER', 9.6, 0, 157)
    c.setStrokeColor(ink); c.setLineWidth(3.8); c.setLineJoin(0); y = H - (208 if fam else 368.2)
    for x1, x2 in ((257.8, 293), (337.4, 302.4)):
        p = c.beginPath(); p.moveTo(x1, y + 19); p.lineTo(x2, y); p.lineTo(x1, y - 19); p.close(); c.drawPath(p, stroke=1, fill=0)
    c.setFillColor(NAVY if red else CORAL); c.circle(W / 2 + .2, y, 5.2, stroke=0, fill=1)
    z = 58
    while pdfmetrics.stringWidth(title, 'T', z) > 470: z -= 1
    c.setFillColor(ink); c.setFont('T', z); c.drawCentredString(W / 2, H - (308 if fam else 463), title)
    c.setFillColor(NAVY if red else CORAL); c.rect(264, H - (336 if fam else 489), 67, 2, stroke=0, fill=1)
    c.setFillColor(ink)
    if fam: c.setFillColor(NAVY if red else CORAL); b1, nm = lines[0].split('  ·  '); c.setFont('T', 34); c.drawCentredString(W / 2, H - 496, b1); c.setFillColor(NAVY); line(c, H - 530, nm, 16)
    else:
        for i, s in enumerate(lines): line(c, H - 523 - 19 * i, s, 13)
    c.setFillColor(ink if fam else soft); spaced(c, H - 772, 'THEPIANOBUTLER.COM', *((10.5, 0, 180) if fam else (7.6, 0, 130))); c.save(); b.seek(0); return b
def back(kind='white'):   # the back of a white book: the same frame, the bow tie and the site's name (her 29 Dec: one frame line, white)
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(W, H)); c.setFillColor(white); c.rect(0, 0, W, H, stroke=0, fill=1); c.setStrokeColor(NAVY); c.setLineWidth(2.8); c.rect(22, H - 820, 551, 798); c.setLineWidth(3); y = H - 400
    for x1, x2 in ((269, 294.5), (326, 300.5)):
        q = c.beginPath(); q.moveTo(x1, y + 14); q.lineTo(x2, y); q.lineTo(x1, y - 14); q.close(); c.drawPath(q, stroke=1, fill=0)
    c.setFillColor(CORAL); c.circle(W / 2, y, 4, stroke=0, fill=1); c.setFillColor(NAVY); spaced(c, H - 448, 'THEPIANOBUTLER.COM', 10.5, 0, 180); c.save(); b.seek(0); return b
L, N = '5 Lesson books/', '6 Note Writer/'
BOOKS = [(L + 'First Keys.pdf', 'First Keys', ['The very first lesson book', 'Colour, find and play. No notes to read yet.']),
         (L + 'Book 1.pdf', 'Lesson Book 1', ['From the first keys to reading notes']),
         (L + 'Book 2.pdf', 'Lesson Book 2', ['Two hands together, scales, a first real piece']),
         (L + 'Book 3.pdf', 'Lesson Book 3', ['Eighteen great tunes for two hands']),
         ('2 Workbook/The Piano Butler Workbook (whole).pdf', 'Workbook', ['Written practice for the Handbook,', 'one chapter at a time'])]
for i, s in enumerate(('Around middle C', 'The whole staff', 'Accidentals and ledger lines', 'Scales and key signatures', 'D, A, B♭ and E♭ major', 'E, B, A♭, D♭ and F♯ major', 'A, E, D, B, G and C minor',
                       'F♯, C♯, G♯, F, B♭, E♭ minor and the melodic minor'), 1):
    for f in (f'Note Writer Book {i} (letters).pdf', f'nw-b{i}-00.pdf'): BOOKS.append((f'{N}Book {i} (new)/{f}', 'Note Writer', [f'Book {i}  ·  {s}']))
for i, s in enumerate(('Half a beat to four beats', 'Ties, dots and semiquavers', 'Syncopation, triplets and compound time'), 1): BOOKS.append((f'{N}Rhythm Writer Book {i} (whole).pdf', 'Rhythm Writer', [f'Book {i}  ·  {s}', '10 weeks']))
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else None   # a folder: write copies there instead
    only = os.environ.get('ONLY')                       # ONLY='Note Writer': just the books with this title
    for path, title, lines in BOOKS:
        if only and title != only: continue
        src = os.path.join(SHELF, path); d = pikepdf.open(src, allow_overwriting_input=True); new = pikepdf.open(cover(title, lines, True if path.startswith(L) else 'coral' if title == 'Note Writer' else False)); q = d.copy_foreign(new.pages[0].obj); p = d.pages[0]
        n = len(d.pages); p.obj['/Contents'] = q['/Contents']; p.obj['/Resources'] = q['/Resources']; p.obj['/MediaBox'] = q['/MediaBox']
        for k in ('/Annots', '/StructParents', '/CropBox'):
            if k in p.obj: del p.obj[k]
        dst = os.path.join(out, os.path.basename(path)) if out else src
        if not out:   # keep the first original once
            b = os.path.join(HERE, 'before', path)
            if not os.path.exists(b): os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(src, b)
        d.remove_unreferenced_resources(); d.save(dst + '.tmp'); d.close(); os.replace(dst + '.tmp', dst); assert len(pikepdf.open(dst).pages) == n
        print('ok', n, path)
