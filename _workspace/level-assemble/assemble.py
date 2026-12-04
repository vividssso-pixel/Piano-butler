"""Assemble a Level book from the 13-14 Nov draft pages and, for rooms the draft lacks, the Handbook page(s), in the current room order.
Relabels every page's 'ROOM n · ...' line and page number, and rewrites the cover's room list."""
import fitz, json, sys, re
FB, FR, PF = '/tmp/fonts/atk-b.ttf', '/tmp/fonts/atk-r.ttf', '/tmp/fonts/pf-b.ttf'
CORAL, NAVY, CREAM = (0xe4/255, 0x57/255, 0x2e/255), (0x26/255, 0x29/255, 0x6b/255), (1, 0xfd/255, 0xf7/255)
def spaced(page, x, y, text, font, size, color, track):
    page.insert_font(fontname='F_' + str(abs(hash(font)) % 9999), fontfile=font)
    f = fitz.Font(fontfile=font); fn = 'F_' + str(abs(hash(font)) % 9999)
    for ch in text:
        page.insert_text((x, y), ch, fontname=fn, fontsize=size, color=color); x += f.text_length(ch, fontsize=size) + track
    return x
def width(text, font, size, track): f = fitz.Font(fontfile=font); return sum(f.text_length(c, fontsize=size) + track for c in text) - track
def spans(page): return [s for b in page.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']]
LEVELS = ('BEGINNER', 'PRELIM', 'GRADE 1', 'GRADE 2')
def relabel(page, label, num, kind, level=None, title=None):
    sp = spans(page); red = []
    hdr = [s for s in sp if s['bbox'][1] < 45 and s['text'].replace(' ', '') in [x.replace(' ', '') for x in LEVELS] and s['text'].replace(' ', '') != (level or '').replace(' ', '')] if kind == 'draft' else []
    if kind == 'draft':
        lab = [s for s in sp if 'ROOM' in s['text'].replace(' ', '') and s['bbox'][1] < 100]
        if lab: lab = [s for s in sp if abs(s['bbox'][3] - lab[0]['bbox'][3]) < 1.5 and s['bbox'][1] < 100 and s['bbox'][0] < 300 and s['text'].strip()]
        pnum = [s for s in sp if s['text'].strip().isdigit() and s['bbox'][1] > 790 and 'Playfair' in s['font']]
    else:   # a Handbook page: its 'PART n · NAME · k' label, its page number
        lab = [s for s in sp if re.search(r'P\s*A\s*R\s*T', s['text']) and 30 < s['bbox'][1] < 75 and s['color'] == 0xe4572e]
        pnum = [s for s in sp if s['text'].strip().isdigit() and s['bbox'][1] > 800]
    assert lab and pnum, (kind, label, [ (s['text'], [round(v) for v in s['bbox']]) for s in sp[:12]])
    def tight(s):   # the span's box, cut short above any other text whose box starts inside it (big titles' boxes reach up into the label)
        r = fitz.Rect(s['bbox']) + (-1, -0.5, 1, 0.5)
        for o in sp:
            if o is s or not o['text'].strip(): continue
            ob = fitz.Rect(o['bbox'])
            if ob.y0 > s['bbox'][1] + 1 and ob.y0 < r.y1 and ob.x0 < r.x1 and ob.x1 > r.x0: r.y1 = ob.y0 - 0.3
        return r
    ttl = [s for s in sp if kind == 'draft' and title and s['size'] > 24 and s['bbox'][1] < 140 and 'Playfair' in s['font']]
    for s in lab + pnum + hdr: page.add_redact_annot(tight(s), fill=False)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    l0, p0 = lab[0], pnum[0]
    size = l0['size']; y = l0['bbox'][3] - 1.6
    spaced(page, l0['bbox'][0], y, label, FB, size, CORAL, size * 0.28)
    for h in hdr: w = width(level, FB, h['size'], h['size'] * 0.28); spaced(page, h['bbox'][2] - w, h['bbox'][3] - 1.4, level, FB, h['size'], tuple(((h['color'] >> k) & 255) / 255 for k in (16, 8, 0)), h['size'] * 0.28)
    for tt in ttl:   # the old title, every line of it, is covered (not redacted: a redaction also takes any big music glyph whose box reaches up into it)
        x0, y0, x1, y1 = tt['bbox']; h = y1 - y0
        page.draw_rect(fitz.Rect(x0 - 1, y0 + 0.14 * h, x1 + 2, y1 - 0.02 * h), color=None, fill=(1, 1, 1), overlay=True)
    for tt in ttl[:1]:
        sz = tt['size']; maxw = page.rect.width - tt['bbox'][0] - 80
        while width(title, PF, sz, 0) > maxw: sz -= 0.5
        spaced(page, tt['bbox'][0], tt['bbox'][1] + (tt['bbox'][3] - tt['bbox'][1]) * 0.74, title, PF, sz, NAVY, 0)
    ps = p0['size']; t = str(num); w = width(t, PF, ps, 0); cx = (p0['bbox'][0] + p0['bbox'][2]) / 2
    spaced(page, cx - w / 2, p0['bbox'][3] - 3.2, t, PF, ps, NAVY if kind == 'draft' else (0.4, 0.4, 0.5), 0)
def cover(page, rooms):
    sp = spans(page); lst = [s for s in sp if re.match(r'^\d+ · ', s['text'])]; head = [s for s in sp if 'RO' in s['text'] and 'M S' in s['text']]
    area = fitz.Rect(lst[0]['bbox'][0] - 4, head[0]['bbox'][1] - 4, page.rect.width - 40, lst[-1]['bbox'][3] + 8)   # the list and its leader lines
    page.add_redact_annot(area, fill=False)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED)
    x = lst[0]['bbox'][0]; bottom = lst[-1]['bbox'][3]; step = 15.4; y0 = bottom - step * (len(rooms) - 1)
    spaced(page, x, y0 - 21, 'THE ROOMS', FB, 7.9, CREAM, 2.2)
    for i, r in enumerate(rooms): spaced(page, x, y0 + i * step, f'{i + 1} · {r}', FR, 11.2, CREAM, 0)
def edit(page, key, parts):   # rewrite one line: its spans out, the new runs in, same size and baseline
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            if key not in ''.join(x['text'] for x in l['spans']): continue
            sp0 = l['spans'][0]; size = sp0['size']; x, y = sp0['origin']
            for x_ in l['spans']: page.add_redact_annot(fitz.Rect(x_['bbox']) + (0, 2, 0, -2), fill=False)
            page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
            for text, bold, col in parts: x = spaced(page, x, y, text, FB if bold else FR, size, CORAL if col == 'c' else NAVY, 0)
            return
    raise SystemExit('edit: line not found: ' + key)
NAMES = {'story2': 'THE STORY, PART 2', 'story': 'THE STORY', 'history': 'FROM MUSIC HISTORY', 'listen': 'LISTEN', 'next': 'WHAT HAPPENED NEXT', 'hb': 'FROM THE HANDBOOK'}
def build(cfg):
    src = {k: fitz.open(v) for k, v in cfg['drafts'].items()}; src['hb'] = fitz.open(cfg['handbook']); out = fitz.open()
    out.insert_pdf(src[cfg['cover']], from_page=0, to_page=0); n = 1
    for i, room in enumerate(cfg['rooms']):
        steps = [p for p in room['pages'] if p[2] == 'step']; k = 0
        for book, p, typ, *ed in room['pages']:
            out.insert_pdf(src[book], from_page=p - 1, to_page=p - 1); n += 1
            for key, parts in (ed[0] if ed else []): edit(out[-1], key, parts)
            if typ == 'history' and book != 'hb' and not re.search(r'\b1[0-9]{3}\b', out[-1].get_text()): typ = 'next'   # a 'history' page with no year carries on the story
            if typ == 'step': k += 1; what = f'STEP {k} OF {len(steps)}'
            else: what = NAMES[typ]
            relabel(out[-1], f'ROOM {i + 1} · {what}', n, 'hb' if book == 'hb' else 'draft', cfg['level'], room['name'])
    cover(out[0], [r['name'] for r in cfg['rooms']])
    out.rewrite_images(dpi_threshold=180, dpi_target=150, quality=82)   # print quality at A4, a file small enough to send
    out.save(cfg['out'], garbage=4, deflate=True); print(cfg['out'], len(out), 'pages')
if __name__ == '__main__': build(json.load(open(sys.argv[1])))
