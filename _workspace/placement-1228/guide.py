"""Step 3 of the January start guide follows the new placement test (28 Dec 2026). python3 guide.py <old.pdf> <new.pdf>"""
import sys, io, re, types
src = open('build.py', encoding='utf8').read(); ns = {'__file__': __import__('os').path.abspath('build.py')}
exec(src[:src.index("CH = ''")], ns)
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor, white
TX = [("Use the placement test (English or Korean, 4 pages): 16 questions for each", "book. The answer page tells you which book. Then ask for one song from it."),
      ("배치 테스트(영어 또는 한국어, 4쪽)를 풀게 해요. 책마다 16문제이고, 정답 쪽에서", "어느 책인지 알려 줘요. 그다음 그 책에서 노래 한 곡을 쳐 보게 해요.")]
ns['kofont']('NG', '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', ''.join(map(''.join, TX)), '/tmp/NG.ttf')
r = PdfReader(sys.argv[1]); w = PdfWriter(clone_from=r); H = 841.92
for pg, ls, top in zip(w.pages, TX, (479.6, 485.7)):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(594.96, H)); c.setFillColor(white); c.rect(97, H - top - 24, 455, 38, stroke=0, fill=1); c.setFillColor(HexColor('#26296b')); c.setFont('NG', 12)
    for i, t in enumerate(ls): print(pdfmetrics.stringWidth(t, 'NG', 12)); c.drawString(99.2, H - top - 18 * i, t)
    c.save(); b.seek(0); pg.merge_page(PdfReader(b).pages[0])
w.write(sys.argv[2])
