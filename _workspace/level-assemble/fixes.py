"""Beginner Level-book text fixes after assemble/post (4 Dec): counts written 1 + 2 + (her rule 12),
and the Butler stands by the piano on the ear-training page (the picture shows him standing)."""
import fitz, os, sys
R = '/tmp/fonts/atk-r.ttf'; B = '/tmp/fonts/atk-b.ttf'
def origin(p, rect):
    for b in p.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                for c in s['chars']:
                    if abs(c['bbox'][0] - rect.x0) < 1 and abs(c['bbox'][1] - rect.y0) < 3: return c['origin'], s['size'], s['color']
def swap(p, old, runs, upto=None):
    hits = p.search_for(old)
    if not hits: return False
    r = hits[0]
    if upto:  # extend the cut to the end of the line, up to and including this word
        r2 = [x for x in p.search_for(upto) if abs(x.y0 - r.y0) < 4 and x.x0 >= r.x0][0]; r = fitz.Rect(r.x0, r.y0, r2.x1 + 1, r.y1)
    o, sz, col = origin(p, r)
    p.add_redact_annot(r, fill=False); p.apply_redactions(images=0, graphics=0)
    x = o[0]
    for t, bold, c in runs:
        f = B if bold else R; c = col if c is None else c
        p.insert_text((x, o[1]), t, fontname='b' if bold else 'r', fontfile=f, fontsize=sz, color=fitz.sRGB_to_pdf(c))
        x += fitz.Font(fontfile=f).text_length(t, fontsize=sz)
    return True
def run(fn):
    d = fitz.open(fn); done = 0
    for p in d:
        done += swap(p, 'We count them 1 and.', [('We count them ', 0, None), ('1 +', 1, 0xe4572e), (' (say “and”).', 0, None)])
        done += swap(p, '1 and 2 and 3 and 4 and.', [('1 + 2 + 3 + 4 +.', 0, None)])
        done += swap(p, 'There sits the Butler at the old practice piano,', [('There stands the Butler by the old piano, one', 0, None)], upto='one')
    d.save(fn + '.t', garbage=3, deflate=True); os.replace(fn + '.t', fn); print(fn, 'fixes', done)
for f in sys.argv[1:]: run(f)
