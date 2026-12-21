#!/usr/bin/env python3
"""Reference shelf polish (Library, 21 Dec 2026; the Director's note 10:20). Patches open one-page sheets IN THE PDF, nothing else moves:
  python3 patch_fonts.py title <in.pdf> <out.pdf>      the title printed in a fallback serif (Liberation Serif Bold 14.25 pt) is set again
                                                       in Playfair Display ExtraBold, as every template title (letter-spacing 0.02em, kerned,
                                                       baseline 82.5 pt, x 54.52 pt, as on rhythm.pdf); its white box follows the new width.
  python3 patch_fonts.py time <in.pdf> <out.pdf>       time-signatures.pdf: the title as above; the four bottom numbers (2 4 8 16, fallback
                                                       serif) in Playfair Display Black 15 pt, as the app asks (LB_SERIF, weight 900); and the
                                                       line under the table in the Handbook's words (pp. 49, 51).
Fonts: @fontsource/playfair-display 5.3.1 (800, 900) and @fontsource/inter 5.3.2 (400) saved as TTF, in fonts/ beside this file (SIL OFL)."""
import sys, os, re
import pymupdf as fitz
import uharfbuzz as hb
HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, 'fonts')
NAVY, MUTED = (0x26 / 255, 0x29 / 255, 0x6b / 255), (0x6d / 255, 0x6f / 255, 0x9c / 255)
PF8, PF9, INTER = (os.path.join(FD, f) for f in ('playfair-display-800-lnum.ttf', 'playfair-display-900-lnum.ttf', 'inter-400.ttf'))   # lining figures put in the cmap: capitals take lining figures, and the sheets' body rule is lining-nums
TOP_OLD = 'The top number: how many in a bar.'
TOP_NEW = 'The top number: how many counts in a bar. 6, 9 or 12 on top means compound: divide it by 3 to find the beats.'
def shape(path, text, size, ls=0.0, x0=0.0):
    face = hb.Face(hb.Blob.from_file_path(path)); font = hb.Font(face); buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {'kern': True, 'liga': False}); k = size / face.upem; x = x0; out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((text[info.cluster], x + pos.x_offset * k)); x += pos.x_advance * k + ls
    return out, x
def put(page, path, text, size, color, x0, y, ls=0.0):
    font = fitz.Font(fontfile=path); tw = fitz.TextWriter(page.rect)
    glyphs, end = shape(path, text, size, ls, x0)
    for ch, x in glyphs: tw.append((x, y), ch, font=font, fontsize=size)
    tw.write_text(page, color=color); return end
def spans(page):
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']: yield s, l
def redact(page, rects):
    for r in rects: page.add_redact_annot(r, fill=False)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE)
def title(page):
    t = [s for s, _ in spans(page) if s['font'].startswith('LiberationSerif-Bold') and abs(s['size'] - 14.25) < .01 and s['bbox'][3] < 90]
    assert len(t) == 1, [s['text'] for s in t]; t = t[0]; text = t['text']
    box = [d for d in page.get_drawings() if d['type'] == 'f' and d.get('fill') == (1.0, 1.0, 1.0) and abs(d['rect'].y0 - 69.8) < .2 and abs(d['rect'].x0 - 51.8) < .2]
    assert box, 'no white title box'; old_r = max(d['rect'].x1 for d in box)
    end = shape(PF8, text, 14.25, 0.285, 54.515625)[1]; new_r = end + 7.857      # rhythm.pdf: the box ends 7.857 pt after the title's last advance
    bx = box[0]['rect']
    # The title's text out; then the white box under it gets its new width IN THE CONTENT STREAM (Chromium draws it as
    # "69 93 <w> 19 re f" in px after the band's five lines), so every line keeps exactly its old drawing and weight.
    redact(page, [fitz.Rect(t['bbox'])])
    doc = page.parent; n = 0
    for x in page.get_contents():
        c = doc.xref_stream(x)
        def fix(m):
            global_w = float(m.group(1)); assert abs(51.75 + global_w * 0.75 - old_r) < 0.2, (global_w, old_r)
            return b'69 93 ' + f'{(new_r - 51.75) / 0.75:.3f}'.encode() + b' 19 re'
        c2, k = re.subn(rb'(?<![\d.])69 93 ([\d.]+) 19 re', fix, c)
        if k: doc.update_stream(x, c2); n += k
    assert n >= 1, 'white box not found in the content stream'
    put(page, PF8, text, 14.25, NAVY, 54.515625, 82.5, 0.285)
    return text, round(old_r, 1), round(new_r, 1)
def time(page):
    res = [title(page)]
    nums = [s for s, _ in spans(page) if s['font'].startswith('LiberationSerif-Bold') and abs(s['size'] - 15) < .01]
    assert [s['text'] for s in nums] == ['2', '4', '8', '16'], [s['text'] for s in nums]
    from fontTools.ttLib import TTFont
    def cap_mid(path):            # the middle of a lining figure's ink, in em, from the font's own outline of '4'
        t = TTFont(path); gs = t.getGlyphSet(); from fontTools.pens.boundsPen import BoundsPen
        p = BoundsPen(gs); gs[t.getBestCmap()[ord('4')]].draw(p); return (p.bounds[1] + p.bounds[3]) / 2 / t['head'].unitsPerEm
    dy = (cap_mid(PF9) - cap_mid('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf')) * 15
    redact(page, [fitz.Rect(s['bbox']) for s in nums])
    for s in nums: put(page, PF9, s['text'], 15, NAVY, s['origin'][0], s['origin'][1] + dy)
    res.append(('numbers', round(dy, 2)))
    # the line under the table
    line = [(s, l) for s, l in spans(page) if abs(s['origin'][1] - 274.5) < .01 and abs(s['size'] - 9.375) < .01]
    assert ''.join(s['text'] for s, _ in line) == TOP_OLD, ''.join(s['text'] for s, _ in line)
    x0 = line[0][0]['origin'][0]
    redact(page, [fitz.Rect(s['bbox']) for s, _ in line])
    end = put(page, INTER, TOP_NEW, 9.375, MUTED, x0, 274.5)
    assert end < 547.0, end
    res.append(('top line ends', round(end, 1)))
    return res
if __name__ == '__main__':
    mode, a, b = sys.argv[1:4]
    d = fitz.open(a); assert len(d) == 1
    r = title(d[0]) if mode == 'title' else time(d[0])
    if mode == 'time':   # 21 Dec (pdf-titles-1221): the app's print names every PDF "Practice Drills | Piano Butler"; give this sheet its own
        m = dict(d.metadata or {}); m['title'] = 'Time signatures | Piano Butler'; m['author'] = 'Piano Butler'; d.set_metadata(m)
    d.save(b, garbage=3, deflate=True); print(os.path.basename(a), r)
