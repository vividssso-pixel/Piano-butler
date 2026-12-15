# Old-style sheet -> regions (head, title, foot), foot text, QR url; writes a cleaned copy (head, title, foot removed).
import pymupdf, json, sys, re, io
from PIL import Image
from pyzbar.pyzbar import decode
SH = 'repo/printables/pdf/sheets/'
out = {}
for s in open('list.txt').read().split():
    d = pymupdf.open(SH + s + '.pdf'); assert len(d) == 1, s
    p = d[0]; W, H = p.rect.width, p.rect.height
    lines = []
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(sp['text'] for sp in l['spans'])
            if t.strip(): lines.append(dict(t=t, bb=list(l['bbox']), sz=max(sp['size'] for sp in l['spans']), f=l['spans'][0]['font']))
    drs = p.get_drawings()
    # head: the two thin full-width rules near the top
    rules = [x['rect'] for x in drs if x['rect'].y1 < 70 and x['rect'].width > W * 0.6 and x['rect'].height < 16]
    assert len(rules) >= 1, (s, rules)
    head_bottom = max(r.y1 for r in rules)
    headl = [l for l in lines if l['bb'][3] <= head_bottom]
    left = min(headl, key=lambda l: l['bb'][0]); right = max(headl, key=lambda l: l['bb'][0])
    norm = lambda t: re.sub(r'(?<=\S) (?=\S)', '', t) if re.fullmatch(r'(\S ?)+', t.strip()) and t.count(' ') > len(t) / 3 else t
    # title: the largest Playfair line under the head
    cand = [l for l in lines if l['bb'][1] > head_bottom and 'Playfair' in l['f'] and l['sz'] > 20]
    h1 = min(cand, key=lambda l: l['bb'][1])
    kick = [l for l in lines if l['bb'][1] > head_bottom and l['bb'][3] <= h1['bb'][1] + 10 and l['sz'] < 13 and abs(l['bb'][0] - h1['bb'][0]) < 3]
    # foot
    fl = [l for l in lines if re.match(r'(Free to print again|Free at thepianobutler|© 2026)', l['t'].strip()) or (l['bb'][1] > H - 75)]
    foot_top = min(l['bb'][1] for l in fl)
    # the foot row: QR / bow drawings and lines next to the foot text
    fd = [x['rect'] for x in drs if x['rect'].y0 >= foot_top - 20 and x['rect'].height < 80 and x['rect'].width < W * 0.98]
    # technical / planner: the foot's left text starts higher (two lines) and a border-top rule
    fl = [l for l in lines if l['bb'][1] >= foot_top - 14]
    foot_top = min([l['bb'][1] for l in fl] + [r.y0 for r in fd])
    br = [x['rect'] for x in drs if foot_top - 16 <= x['rect'].y0 <= foot_top + 1 and x['rect'].height < 1.6 and x['rect'].width > W * 0.6]
    if br: foot_top = min(r.y0 for r in br)
    fl = [l for l in lines if l['bb'][1] >= foot_top - 1]
    # QR url
    clip = pymupdf.Rect(W * 0.6, foot_top - 30, W, H)
    pix = p.get_pixmap(dpi=400, clip=clip)
    im = Image.open(io.BytesIO(pix.tobytes('png')))
    q = decode(im)
    url = q[0].data.decode() if q else None
    # clean copy
    pad = 1.5
    p.add_redact_annot(pymupdf.Rect(0, 0, W, head_bottom + 0.6))
    for l in [h1] + kick:
        x0, y0, x1, y1 = l['bb']; p.add_redact_annot(pymupdf.Rect(x0 - pad, y0 + 2, x1 + pad, y1 - 2))
    p.add_redact_annot(pymupdf.Rect(0, foot_top - 0.6, W, H))
    p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    # the diary shell paints the whole page cream and then white over it: the cream never shows on the sheet, but at the
    # edge of a clip it bleeds as a hairline, so it is painted white here (no visible change on the page)
    for x in p.get_contents():
        st = d.xref_stream(x)
        if b'.9137 .8941 .8471 rg' in st: d.update_stream(x, st.replace(b'.9137 .8941 .8471 rg', b'1 1 1 rg'))
    # content box: what is left, without full-page fills
    bbs = []
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            if ''.join(sp['text'] for sp in l['spans']).strip(): bbs.append(pymupdf.Rect(l['bbox']))
    for x in p.get_drawings():
        r = x['rect']
        if r.width > W * 0.98 and r.height > H * 0.9: continue
        bbs.append(r)
    cb = pymupdf.Rect(min(r.x0 for r in bbs), min(r.y0 for r in bbs), max(r.x1 for r in bbs), max(r.y1 for r in bbs))
    d.save(f'work/clean-{s}.pdf', garbage=3, deflate=True)
    out[s] = dict(W=W, H=H, head_bottom=head_bottom, head_left=norm(left['t']), head_right=norm(right['t']), title=h1['t'].strip(),
                  title_bb=h1['bb'], kick=[norm(k['t']) for k in kick], foot_top=foot_top, foot=[l['t'] for l in sorted(fl, key=lambda l: (round(l['bb'][1]), l['bb'][0]))],
                  url=url, content=[cb.x0, cb.y0, cb.x1, cb.y1])
    o = out[s]
    print(f"{s:34} head {o['head_left']!r}|{o['head_right']!r} title {o['title']!r} kick {o['kick']} foot_top {foot_top:.0f} content {cb.y0:.0f}-{cb.y1:.0f} x {cb.x0:.0f}-{cb.x1:.0f} url {url}")
    print('      foot:', o['foot'])
json.dump(out, open('work/analysis.json', 'w'), indent=1, ensure_ascii=False)
