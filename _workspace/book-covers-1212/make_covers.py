#!/usr/bin/env python3
"""Cream front and back covers for the Scales PDFs and the Chords book (her 12 Dec 21:08: shelf card = PDF cover).
The front is the shelf card of printables.html (.cv.cream) drawn at A4; the back is the same cream and frame with a small bow tie
and thepianobutler.com (like the Practice Diary's back cover). Run: python3 make_covers.py <fontdir> <outdir>"""
import sys, pathlib, subprocess
F = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
BOW = '<svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
CSS = f"""
@font-face{{font-family:Inter;font-weight:400;src:url('{F}/inter-latin-400-normal.woff2')}}
@font-face{{font-family:Inter;font-weight:800;src:url('{F}/inter-latin-800-normal.woff2')}}
@font-face{{font-family:'Playfair Display';font-weight:900;src:url('{F}/playfair-display-latin-900-normal.woff2')}}
@page{{size:210mm 297mm;margin:0}} *{{box-sizing:border-box}} html,body{{margin:0;padding:0}}
body{{font-family:Inter,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.cv{{width:210mm;height:297mm;padding:9%;container-type:inline-size;overflow:hidden;page-break-after:always;
  background:linear-gradient(90deg,#efe6cf,#f8f1de 18%,#f3ead3)}}
.cv.front{{box-shadow:inset 6mm 0 0 rgba(120,90,40,.18)}}
.cv.back{{background:linear-gradient(270deg,#efe6cf,#f8f1de 18%,#f3ead3);box-shadow:inset -6mm 0 0 rgba(120,90,40,.18)}}
.fr{{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;height:100%;
  border:1.5mm solid rgba(38,41,107,.55);outline:.6mm solid rgba(38,41,107,.3);outline-offset:-4.5mm;padding:10% 8%;color:#26296b}}
.se{{font-size:4.6cqw;font-weight:800;letter-spacing:.2em;text-transform:uppercase}}
.bw{{margin:9% 0 3%}} .bw svg{{width:22cqw;height:auto;display:block}}
.ki{{font-size:6.4cqw;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#e4572e;margin-top:5%}}
.ti{{font-family:'Playfair Display',serif;font-weight:900;font-size:13cqw;line-height:1.05;margin-top:3%}}
.dv{{width:16%;border-top:2px solid #e4572e;margin:7% auto}}
.bl{{font-size:4.8cqw;line-height:1.45;opacity:.9}}
.back .bw{{margin:0 0 6%}} .back .bw svg{{width:11cqw}} .back .web{{font-size:3.4cqw;font-weight:800;letter-spacing:.16em;text-transform:uppercase}}
"""
BOOKS = {
 'scales-major': ('Scales', 'Major', 'Five fingers · chromatic · all\u00a012\u00a0majors'),
 'scales-minor': ('Scales', 'Minor', 'Natural · harmonic · melodic · all\u00a012\u00a0minors'),
 'scales':       ('Scales', 'Major and minor', 'All\u00a012\u00a0majors · all\u00a012\u00a0minors'),
 'chords':       ('Chords', None, 'Thirds · triads · sevenths'),
}
def page(ti, ki, bl):
    k = f'<span class="ki">{ki}</span>' if ki else ''
    front = f'<div class="cv front"><div class="fr"><span class="se">The Piano Butler</span><span class="bw">{BOW}</span><span class="ti">{ti}</span>{k}<span class="dv"></span><span class="bl">{bl}</span></div></div>'
    back = f'<div class="cv back"><div class="fr"><span class="bw">{BOW}</span><span class="web">thepianobutler.com</span></div></div>'
    return front, back
for name, (ti, ki, bl) in BOOKS.items():
    fr, bk = page(ti, ki, bl)
    for side, body in (('front', fr), ('back', bk)):
        h = OUT / f'{name}-{side}.html'
        h.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
print('ok')
