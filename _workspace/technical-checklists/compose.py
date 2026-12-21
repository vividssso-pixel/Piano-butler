#!/usr/bin/env python3
# 21 Dec 2026 (Library room window; her 22:04-22:06). The ten technical work sheets on the shared sheet template, in one go:
#   python3 compose.py specs <out>            -> <out>/specs.json   (frame specs for _workspace/sheet-frame-1215/frame.js)
#   python3 compose.py place <out> <frames>   -> <out>/new/<name>.pdf (each sheet's content block placed in its frame)
# The frame (running head, title in the staff, chequered foot, QR) is what sheet-frame-1215 built on 15 Dec; this file only
# feeds it. The content block is the printed source page (print.js) with everything outside .content taken OUT (redacted,
# not covered), placed as sheet-frame-1215/compose.py did: centred in the frame's body box, scaled down only.
# Foot words are the nine sheets' own two lines (as specs.py read them from the old PDFs on 15 Dec); QR = the page ?from=pdf.
import json, os, re, sys, io, html
import pymupdf
import qrcode, qrcode.image.svg
mode, OUT = sys.argv[1], sys.argv[2]
M = json.load(open(os.path.join(OUT, 'made.json')))

def qr_svg(url):   # as sheet-frame-1215/specs.py
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=1, box_size=10)
    b = io.BytesIO(); img.save(b); s = b.getvalue().decode(); s = s[s.index('<svg'):]
    s = re.sub(r'(<path[^>]*?)fill="[^"]*"', r'\1', s).replace('<path ', '<path fill="#26296b" ', 1)
    s = re.sub(r'<svg ', '<svg aria-hidden="true" style="width: 11mm; height: 11mm; background: rgb(255, 255, 255); flex: 0 0 auto;" ', s, count=1)
    return re.sub(r' (width|height)="[^"]*mm"', '', s)
BOLD = [r'thepianobutler\.com/\S+?(?=[\s.]*$|\s)', r'\bScales\b', r'\bScale finder\b']
def bold(t):
    t = html.escape(t)
    for b in BOLD: t = re.sub(b, lambda m: '<b>' + m.group(0) + '</b>', t)
    return t

if mode == 'specs':
    specs = {}
    for m in M:
        title = m.get('title') or 'AMEB %s technical work' % m['label']   # her 21 Dec 22:28: AMEB on the sheets made for AMEB
        foot = ['The fingers for every scale: Scales, a free book, and the Scale finder.', 'Free at thepianobutler.com/' + m['page']]
        specs[m['name']] = dict(title=title, label=title, land=False, href=m['url'],
                                foot='<br>'.join('<span class="ft-m">%s</span>' % bold(l) for l in foot), qr=qr_svg(m['url']), foot_text=foot)
    json.dump(specs, open(os.path.join(OUT, 'specs.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(specs), 'specs')

elif mode == 'place':
    FR = sys.argv[3]; F = json.load(open(os.path.join(FR, 'frames.json')))
    os.makedirs(os.path.join(OUT, 'new'), exist_ok=True); rep = {}
    for m in M:
        n = m['name']; src = pymupdf.open(os.path.join(OUT, 'src-pdf', n + '.pdf')); assert len(src) == 1, n
        p = src[0]; W, H = p.rect.width, p.rect.height
        x0, y0, x1, y1 = m['content']
        # everything outside the content block OUT: the old head, title and foot are not kept anywhere in the file
        for r in (pymupdf.Rect(0, 0, W, y0 - 0.3), pymupdf.Rect(0, y1 + 0.3, W, H)): p.add_redact_annot(r)
        p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
        bbs = [pymupdf.Rect(l['bbox']) for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) if ''.join(s['text'] for s in l['spans']).strip()]
        bbs += [d['rect'] for d in p.get_drawings() if not (d['rect'].width > W * 0.98 and d['rect'].height > H * 0.9)]
        c = pymupdf.Rect(min(r.x0 for r in bbs) - 0.8, min(r.y0 for r in bbs) - 0.8, max(r.x1 for r in bbs) + 0.8, max(r.y1 for r in bbs) + 0.8)
        assert y0 - 2 <= c.y0 and c.y1 <= y1 + 2, (n, c, m['content'])
        clean = os.path.join(OUT, 'new', 'clean-' + n + '.pdf'); src.save(clean, garbage=3, deflate=True)
        f = F[n]; frame = pymupdf.open(os.path.join(FR, n + '.pdf')); page = frame[0]
        box = pymupdf.Rect(f['x0'], f['y0'], f['x1'], f['y1'])
        s = min(1.0, box.width / c.width, box.height / c.height); w, h = c.width * s, c.height * s
        px0 = box.x0 + (box.width - w) / 2; py0 = box.y0 + (box.height - h) / 2
        page.show_pdf_page(pymupdf.Rect(px0, py0, px0 + w, py0 + h), pymupdf.open(clean), 0, clip=c)
        frame.save(os.path.join(OUT, 'new', n + '.pdf'), garbage=3, deflate=True)
        rep[n] = dict(scale=round(s, 4), space_above=round(py0 - box.y0, 1), space_below=round(box.y1 - py0 - h, 1))
        print(f'{n:28} scale {s:.4f} above {py0 - box.y0:5.1f} below {box.y1 - py0 - h:5.1f}')
    json.dump(rep, open(os.path.join(OUT, 'compose.json'), 'w'), indent=1)
