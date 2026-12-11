#!/usr/bin/env python3
# Scales No. 3 alone: pages 7-10 of printables/pdf/scales.pdf with a foot line (page address ?from=pdf) and a small QR.
# python3 make-no3-pdf.py <scales.pdf> <out.pdf>   (needs pypdf, qrcode, Playwright's Chromium for the foot overlay)
import sys, io, re, subprocess, os, tempfile, qrcode, qrcode.image.svg
from pypdf import PdfReader, PdfWriter
SRC, OUT = sys.argv[1], sys.argv[2]
PAGES = [7, 8, 9, 10]   # No. 3: the two rule pages and the two keyboard pages (book's own page numbers = PDF pages)
URL = 'https://thepianobutler.com/printables/scales-seven-white-keys.html?from=pdf'
img = qrcode.make(URL, image_factory=qrcode.image.svg.SvgPathImage, border=0, box_size=10); b = io.BytesIO(); img.save(b)
qr = b.getvalue().decode(); qr = qr[qr.index('<svg'):]; qr = re.sub(r'(<path[^>]*?)fill="[^"]*"', r'\1', qr).replace('<path ', '<path fill="#26296b" ', 1)
html = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:0}body{margin:0;font-family:Inter,sans-serif}
.pg{width:210mm;height:297mm;position:relative;page-break-after:always}
.f{position:absolute;left:14mm;bottom:6mm;font-size:6.6pt;line-height:1.45;color:#6d6f9c;letter-spacing:.02em}.f b{color:#26296b}
.q{position:absolute;right:12mm;bottom:6mm;width:12mm;height:12mm}.q svg{width:100%%;height:100%%;display:block}</style></head><body>%s</body></html>''' % ''.join(
 '<div class="pg"><div class="f">No. 3 of <b>Scales</b>, a free book<br>thepianobutler.com/printables/scales-seven-white-keys.html</div><div class="q">%s</div></div>' % qr for _ in PAGES)
d = tempfile.mkdtemp(); open(os.path.join(d, 'o.html'), 'w').write(html)
subprocess.run(['node', '-e', "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.pdf({path:process.argv[2],format:'A4',preferCSSPageSize:true});await b.close();})()", os.path.join(d, 'o.html'), os.path.join(d, 'o.pdf')], check=True)
src, ov, w = PdfReader(SRC), PdfReader(os.path.join(d, 'o.pdf')), PdfWriter()
for i, n in enumerate(PAGES):
    pg = src.pages[n - 1]; pg.merge_page(ov.pages[i]); w.add_page(pg)
w.add_metadata({'/Title': 'Scales No. 3: Seven white keys, seven scales (Piano Butler)', '/Author': 'Piano Butler'})
w.write(OUT); print('ok', OUT, len(PAGES))
