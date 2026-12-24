"""Text for the Piano Butler books' own look: shaped with HarfBuzz (as the browser that printed the books did),
zero taken from Figtree (the books never print Atkinson's slashed zero), optional letter-spacing."""
import os, pymupdf as fitz, uharfbuzz as hb
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
FILES = {'R': 'atk-r.ttf', 'B': 'atk-b.ttf', 'P': 'pf-b.ttf', 'C': 'cav-b.ttf', 'ZR': 'zero-r.ttf', 'ZB': 'zero-b.ttf'}
_hb, _fz = {}, {}
def hbfont(k):
    if k not in _hb:
        blob = hb.Blob.from_file_path(os.path.join(FD, FILES[k])); _hb[k] = hb.Font(hb.Face(blob))
    return _hb[k]
def fzfont(k):
    if k not in _fz: _fz[k] = fitz.Font(fontfile=os.path.join(FD, FILES[k]))
    return _fz[k]
def split_zero(text, k):
    """[(piece, fontkey)]: every 0 goes to the Figtree zero of the same weight (Atkinson R / B only)."""
    if k not in ('R', 'B'): return [(text, k)]
    z = 'ZR' if k == 'R' else 'ZB'; out = []
    for ch in text:
        kk = z if ch == '0' else k
        if out and out[-1][1] == kk: out[-1][0] += ch
        else: out.append([ch, kk])
    return [(a, b) for a, b in out]
def layout(text, k, size, ls=0.0, ws=0.0):
    """-> ([(char, fontkey, x)], width). x from 0. ls = letter-spacing in pt, added after every glyph (CSS);
    ws = extra after every word space (to bring a rewritten line to the length it had)."""
    out = []; x = 0.0
    for piece, kk in split_zero(text, k):
        buf = hb.Buffer(); buf.add_str(piece); buf.guess_segment_properties()
        hb.shape(hbfont(kk), buf, {'kern': True, 'liga': ls == 0})
        f = hbfont(kk); upm = f.face.upem
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            ch = piece[info.cluster]
            out.append((ch, kk, x + pos.x_offset * size / upm)); x += pos.x_advance * size / upm + ls + (ws if ch == ' ' else 0.0)
    return out, x - (ls if out else 0)
def width(text, k, size, ls=0.0, ws=0.0): return layout(text, k, size, ls, ws)[1]
def write(page, x, y, text, k, size, color, ls=0.0, align='L', ws=0.0, skew=0.0):
    """Write text with its baseline at y. align L: starts at x; R: ends at x; C: centred on x. Returns (x0, x1).
    skew: the books have no italic font; their slanted words are the upright letters leaned over by a quarter
    (the browser's own way), so skew=0.25 writes them the same."""
    lay, w = layout(text, k, size, ls, ws)
    x0 = x if align == 'L' else x - w if align == 'R' else x - w / 2
    tw = fitz.TextWriter(page.rect, color=color)
    for ch, kk, cx in lay:
        tw.append((x0 + cx, y), ch, font=fzfont(kk), fontsize=size)
    if skew: tw.write_text(page, morph=(fitz.Point(x0, y), fitz.Matrix(1, 0, skew, 1, 0, 0)))
    else: tw.write_text(page)
    return x0, x0 + w
def rgb(c): return ((c >> 16) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255)
