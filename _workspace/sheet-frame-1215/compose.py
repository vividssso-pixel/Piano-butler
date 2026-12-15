# Put each old sheet's content (head, title and foot removed by analyze.py) into its new frame, at its own size
# (scaled down only if it would not fit; never up), centred in the frame's body box.
import pymupdf, json
A = json.load(open('work/analysis.json')); F = json.load(open('work/frames/frames.json'))
PAPER = {'big-grand-staff', 'grand-staff-paper', 'manuscript-paper-large', 'manuscript-paper-medium', 'manuscript-paper-small', 'staff-and-keyboard-paper'}
rep = {}
def place(page, src, clip, box):
    cw, ch = clip.width, clip.height
    s = min(1.0, box.width / cw, box.height / ch)
    w, h = cw * s, ch * s
    x0 = box.x0 + (box.width - w) / 2; y0 = box.y0 + (box.height - h) / 2
    page.show_pdf_page(pymupdf.Rect(x0, y0, x0 + w, y0 + h), src, 0, clip=clip)
    return s, y0 - box.y0, box.y1 - (y0 + h)
for s, a in A.items():
    f = F[s]; frame = pymupdf.open(f'work/frames/{s}.pdf'); src = pymupdf.open(f'work/clean-{s}.pdf')
    page = frame[0]; assert len(frame) == 1
    box = pymupdf.Rect(f['x0'], f['y0'], f['x1'], f['y1'])
    c = pymupdf.Rect(*a['content']).normalize(); c = pymupdf.Rect(c.x0 - 0.8, c.y0 - 0.8, c.x1 + 0.8, c.y1 + 0.8)
    if s == 'big-grand-staff':
        # the lead stood beside the old title: now it is the first line of the body, the braced staff centred under it
        sp = src[0]; lead = [pymupdf.Rect(l['bbox']) for b in sp.get_text('dict')['blocks'] for l in b.get('lines', []) if l['bbox'][1] < 125]
        lc = pymupdf.Rect(min(r.x0 for r in lead) - 0.8, min(r.y0 for r in lead) - 0.8, max(r.x1 for r in lead) + 0.8, max(r.y1 for r in lead) + 0.8)
        # two copies, so neither carries hidden words of the other part: the lead alone, the staff alone
        lead_doc = pymupdf.open(f'work/clean-{s}.pdf'); lp = lead_doc[0]
        lp.add_redact_annot(pymupdf.Rect(0, lc.y1 + 0.1, lp.rect.width, lp.rect.height))
        lp.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
        page.show_pdf_page(pymupdf.Rect(box.x0, box.y0, box.x0 + lc.width, box.y0 + lc.height), lead_doc, 0, clip=lc)
        sp.add_redact_annot(lc)
        sp.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
        assert not sp.get_text('text').strip()
        rest = pymupdf.Rect(c.x0, lc.y1 + 0.2, c.x1, c.y1)
        # the system's own drawn extent below the lead
        dr = [x['rect'] for x in sp.get_drawings() if x['rect'].y0 > lc.y1 and not (x['rect'].width > 800)]
        rest = pymupdf.Rect(min(r.x0 for r in dr) - 0.8, min(r.y0 for r in dr) - 0.8, max(r.x1 for r in dr) + 0.8, max(r.y1 for r in dr) + 0.8)
        sc, top, bot = place(page, src, rest, pymupdf.Rect(box.x0, box.y0 + lc.height + 4, box.x1, box.y1))
    else:
        sc, top, bot = place(page, src, c, box)
    frame.save(f'work/new/{s}.pdf', garbage=3, deflate=True)
    rep[s] = dict(scale=round(sc, 4), space_above=round(top, 1), space_below=round(bot, 1), paper=s in PAPER)
    flag = ' <-- PAPER SCALED' if s in PAPER and sc < 0.9999 else ''
    print(f'{s:34} scale {sc:.4f}  space above {top:5.1f} pt  below {bot:5.1f} pt{flag}')
json.dump(rep, open('work/compose.json', 'w'), indent=1)
