"""Level-book clean-up after assemble.py (4 Dec, reviewers): plates numbered I, II, III... in page order through the
book (the drafts' story and history plates each had their own count, and pages moved); the inserted Handbook pages
lose the lines that point at other Handbook pages ('SEE ALSO ...', 'More words: Glossary, p. 141')."""
import fitz, re, sys
def roman(n):
    out = ''
    for v, s in ((10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v: out += s; n -= v
    return out
def run(fn):
    d = fitz.open(fn); k = 0; cut = 0
    for p in d:
        lines = [l for b in p.get_text('dict')['blocks'] for l in b.get('lines', [])]
        for l in lines:
            t = ''.join(s['text'] for s in l['spans']); tt = t.replace(' ', '')
            if tt.startswith('SEEALSO') or tt.startswith('Morewords:Glossary'):
                p.draw_rect(fitz.Rect(l['bbox']) + (-2, -2, 2, 2), color=None, fill=(1, 1, 1)); cut += 1
        for l in lines:
            s = l['spans'][0]; t = ''.join(x['text'] for x in l['spans'])
            m = re.match(r'Plate ([IVX]+)\.', t)
            if not m: continue
            k += 1; new = f'Plate {roman(k)}.' + t[m.end():]
            if new == t: continue
            r = fitz.Rect(l['bbox']); cx = (r.x0 + r.x1) / 2; y = s['origin'][1]
            p.add_redact_annot(r + (0, 1, 0, -1), fill=False)
            p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
            w = fitz.get_text_length(new, fontname='tiit', fontsize=s['size'])
            c = fitz.sRGB_to_pdf(s['color'])
            p.insert_text((cx - w / 2, y), new, fontname='tiit', fontsize=s['size'], color=c)
    d.save(fn + '.tmp', garbage=3, deflate=True); d.close()
    import os; os.replace(fn + '.tmp', fn); print(fn, 'plates', k, 'lines cut', cut)
for f in sys.argv[1:]: run(f)
