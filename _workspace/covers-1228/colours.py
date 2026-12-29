"""Colour trials for the Note Writer cover (her 29 Dec: 'all the letters are white'). Same layout as covers.py."""
import io, sys, covers as K
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor, white
import pymupdf as fitz
from PIL import Image, ImageDraw, ImageFont
N, C, CR = K.NAVY, K.CORAL, HexColor('#fdf6ee')
def cov(bg, frame, bow, dot, title, rule, book, name, site):
    W, H = K.W, K.H; b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(W, H)); c.setFillColor(bg); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(frame); c.setLineWidth(2.8); c.rect(22, H - 820, 551, 798); c.setStrokeColor(bow); c.setLineWidth(3.8); y = H - 208
    for x1, x2 in ((257.8, 293), (337.4, 302.4)): p = c.beginPath(); p.moveTo(x1, y + 19); p.lineTo(x2, y); p.lineTo(x1, y - 19); p.close(); c.drawPath(p)
    c.setFillColor(dot); c.circle(W / 2 + .2, y, 5.2, stroke=0, fill=1); c.setFillColor(title); c.setFont('T', 58); c.drawCentredString(W / 2, H - 308, 'Note Writer')
    c.setFillColor(rule); c.rect(264, H - 336, 67, 2, stroke=0, fill=1); c.setFillColor(book); c.setFont('T', 34); c.drawCentredString(W / 2, H - 452, 'Book 1')
    c.setFillColor(name); K.line(c, H - 486, 'Around middle C', 16); c.setFillColor(site); K.spaced(c, H - 772, 'THEPIANOBUTLER.COM', 7.6, 0, 130); c.save(); b.seek(0)
    return Image.open(io.BytesIO(fitz.open('pdf', b.read())[0].get_pixmap(dpi=75).tobytes('png')))
V = [('A', (C, HexColor('#f7c4b3'), white, N, N, white, white, white, white)), ('B', (C, HexColor('#f7c4b3'), N, white, white, N, N, N, white)), ('C', (CR, C, N, C, C, N, N, N, N))]
a = [(n, cov(*v)) for n, v in V]; w, h = a[0][1].size; m = Image.new('RGB', (w * 3 + 100, h + 80), '#e9e9ee'); g = ImageDraw.Draw(m); f = ImageFont.truetype('../level-books/fonts/zero-r.ttf', 36)
for i, (n, x) in enumerate(a): m.paste(x, (25 + i * (w + 25), 60)); g.text((25 + i * (w + 25) + w / 2, 30), n, font=f, fill='#26296b', anchor='mm')
m.save(sys.argv[1])
