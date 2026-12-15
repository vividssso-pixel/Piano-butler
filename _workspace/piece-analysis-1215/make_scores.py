#!/usr/bin/env python3
"""The score images and the two PDFs per piece (16 Dec 2026 nightly).
Input: <pages dir> holds the page images made from the IMSLP scans (1228 px wide, grayscale, levels 40-215 -> 0-255;
how they were made: README section "The score"). Chopin pages are deskewed here (scores.ROT).
Output in <site analysis dir>/media/<slug>/: score-1.webp ... (the pages shown on the page), score-<slug>.pdf (a title
page, then the pages as they are) and score-<slug>-notes.pdf (the same pages with our bar numbers, parts and
numbered signs, and a last page listing the numbers). Also writes pages-meta.json next to this script.
Usage: make_scores.py <pages dir> <site analysis dir>"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scores import SCORES, sec_positions
from pieces import PIECES
from terms import T
PAGES, SITE = sys.argv[1:3]
ROT = {'chopin-1': -0.1, 'chopin-2': 0.4}
FD = '/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('DV', FD + 'DejaVuSans.ttf')); pdfmetrics.registerFont(TTFont('DVB', FD + 'DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('DVS', FD + 'DejaVuSerif-Bold.ttf'))
NAVY, CORAL = (38, 41, 107), (228, 87, 46)
def load(k):
    im = Image.open(f'{PAGES}/{k}.png').convert('L')
    if k in ROT: im = im.rotate(ROT[k], resample=Image.BICUBIC, fillcolor=255)
    return im

def annotate(im, pi, S, p):
    im = im.convert('RGB'); d = ImageDraw.Draw(im)
    fb = ImageFont.truetype(FD + 'DejaVuSans-Bold.ttf', 15); fs = ImageFont.truetype(FD + 'DejaVuSans-Bold.ttf', 17)
    nums = {k: i + 1 for i, k in enumerate(p['nums'])}
    for si, s in enumerate(S['systems']):
        if s['page'] != pi: continue
        for j, b in enumerate(s['bars']):
            prev = s['bars'][j - 1] if j > 0 else (S['systems'][si - 1]['bars'][-1] if si > 0 else -1)
            if b == 0 or prev == b: continue
            d.text((s['xs'][j] + 4, s['y0'] - 24), str(b), fill=NAVY, font=fb, stroke_width=3, stroke_fill='white')
    for sc in sec_positions(p, S):
        if sc['p'] != pi: continue
        x, lab = sc['x'], sc['l']; d.line([(x, sc['y0'] - 4), (x, sc['y1'] + 4)], fill=CORAL, width=3)
        w, ty = sc['w'], sc['ty']; d.line([(x, sc['y1']), (x, ty)], fill=CORAL, width=3); d.rounded_rectangle([x - w / 2, ty, x + w / 2, ty + 24], 12, fill=CORAL)
        d.text((x, ty + 12), lab, fill='white', font=fs, anchor='mm')
    for k, pg, (a, b_, c, e) in S['spots']:
        if pg != pi: continue
        d.rounded_rectangle([a - 2, b_ - 2, c + 2, e + 2], 4, outline=CORAL, width=2)
        cx, cy = c + 12, b_ - 8; d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=CORAL)
        d.text((cx, cy), str(nums[k]), fill='white', font=fb, anchor='mm')
    return im

def pdf(path, p, imgs, notes):
    W, H = A4; c = canvas.Canvas(path, pagesize=A4)
    c.setTitle(f'{p["by"]}: {p["h1"]}' + (' (with Piano Butler numbers)' if notes else '')); c.setAuthor(p['by'])
    c.setFillColorRGB(*[v / 255 for v in NAVY])
    c.setFont('DVS', 24); c.drawCentredString(W / 2, H - 150, p['h1'])
    c.setFont('DV', 14); c.drawCentredString(W / 2, H - 178, f'{p["by"]} ({p["dates"]})')
    y = H - 240; c.setFont('DVB', 11); c.drawString(70, y, 'Edition'); c.setFont('DV', 11)
    for line in wrap(p['edition'], 80): y -= 16; c.drawString(70, y, line)
    y -= 30; c.setFont('DVB', 11); c.drawString(70, y, 'Source of the scan'); c.setFont('DV', 11)
    im = p['imslp']
    for line in wrap(f'IMSLP {im[0]}: {im[2]}. {im[3]}. Copyright: {im[4]}. {im[1]}', 80): y -= 16; c.drawString(70, y, line)
    y -= 30; c.setFont('DVB', 11); c.drawString(70, y, 'These pages'); c.setFont('DV', 11)
    txt = ('The printed pages ' + p['pages_print'] + ', as scanned, with the grey lightened for print. ' +
           ('Piano Butler’s bar numbers, the parts of the plan and the numbered signs are drawn over them; the numbers are listed on the last page.' if notes else 'Nothing is added to the music.'))
    for line in wrap(txt, 80): y -= 16; c.drawString(70, y, line)
    c.setFont('DV', 9); c.drawCentredString(W / 2, 40, 'Shared by Piano Butler (thepianobutler.com) from a public-domain edition.')
    c.showPage()
    for img in imgs:
        iw, ih = img.size; s = min((W - 40) / iw, (H - 40) / ih); w, h = iw * s, ih * s
        c.drawImage(ImageReader(img), (W - w) / 2, (H - h) / 2, w, h); c.showPage()
    if notes:
        c.setFillColorRGB(*[v / 255 for v in NAVY]); c.setFont('DVS', 18); c.drawString(60, H - 70, 'The numbered signs'); y = H - 100
        for i, k in enumerate(p['nums']):
            t = T[k]; c.setFont('DVB', 11); c.drawString(60, y, f'{i+1}  {t["name"]}'); c.setFont('DV', 10)
            for line in wrap(t['what'], 95): y -= 14; c.drawString(78, y, line)
            y -= 20
            if y < 60: c.showPage(); c.setFillColorRGB(*[v / 255 for v in NAVY]); y = H - 60
        c.showPage()
    c.save()

def wrap(s, n):
    out, cur = [], ''
    for w in s.split():
        if len(cur) + len(w) + 1 > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: out.append(cur)
    return out

meta = {}
for p in PIECES:
    S = SCORES[p['slug']]; d = f'{SITE}/media/{p["slug"]}'; os.makedirs(d, exist_ok=True); meta[p['slug']] = []
    clean, ann = [], []
    for i, k in enumerate(S['pages']):
        im = load(k); im.save(f'{d}/score-{i+1}.webp', 'WEBP', quality=82, method=6)
        meta[p['slug']].append({'src': f'score-{i+1}.webp', 'w': im.width, 'h': im.height})
        clean.append(im); ann.append(annotate(im, i, S, p))
    pdf(f'{d}/score-{p["slug"]}.pdf', p, clean, False)
    pdf(f'{d}/score-{p["slug"]}-notes.pdf', p, ann, True)
    for i, a in enumerate(ann): a.save(f'/tmp/ann-{p["slug"]}-{i+1}.png')
    print(p['slug'], 'ok', [os.path.getsize(f'{d}/score-{i+1}.webp') // 1024 for i in range(len(S['pages']))])
json.dump(meta, open(os.path.join(HERE, 'pages-meta.json'), 'w'), indent=1)
