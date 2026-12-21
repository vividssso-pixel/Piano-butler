#!/usr/bin/env python3
"""circle-of-fifths-to-colour.pdf from the diary's p. 7 (the diary now on the sheet template).
Frame: the sheet as it was before 21 Dec (running head, staff title, foot, QR, metadata), its content form Fm4 taken out.
Content: two pieces of the diary's p. 7, each from its own copy with everything else redacted (no hidden words):
the lead (placed where the sheet's lead always sat) and the circle with its labels (centred in the space below it).
python3 circle_sheet2.py <old sheet.pdf> <diary.pdf> <out.pdf>"""
import pymupdf, sys
frame, diary, out = sys.argv[1:4]
S = pymupdf.open(frame); P = S[0]
D = pymupdf.open(diary)
def piece(clip):
    C = pymupdf.open(); C.insert_pdf(D, from_page=6, to_page=6); cp = C[0]; W = cp.rect
    assert 'MY CIRCLE OF FIFTHS' in cp.get_text().upper()
    for r in (pymupdf.Rect(0, 0, W.x1, clip.y0), pymupdf.Rect(0, clip.y1, W.x1, W.y1), pymupdf.Rect(0, clip.y0, clip.x0, clip.y1), pymupdf.Rect(clip.x1, clip.y0, W.x1, clip.y1)):
        cp.add_redact_annot(r, fill=False)
    cp.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    out_ = ''.join(cp.get_text('text', clip=r) for r in (pymupdf.Rect(0, 0, W.x1, clip.y0 - 1), pymupdf.Rect(0, clip.y1 + 1, W.x1, W.y1)))
    assert not out_.strip(), out_
    return C
p7 = D[6]
lead = pymupdf.Rect(); circ = pymupdf.Rect()
for b in p7.get_text('blocks'):
    r = pymupdf.Rect(b[:4])
    if 100 < r.y0 and r.y1 < 160: lead |= r
    elif r.y0 > 200 and r.y1 < 760: circ |= r
for d in p7.get_drawings():
    if d['rect'].y0 > 200 and d['rect'].y1 < 760: circ |= d['rect']
assert 'Majors on the outside' in p7.get_text('text', clip=lead)
lead = lead + (-3, -3, 3, 3); circ = circ + (-4, -4, 4, 4)
for xr in P.get_contents():
    st = S.xref_stream(xr).decode('latin1')
    if '/Fm4 Do' in st:
        assert st.count('/Fm4 Do') == 1; S.update_stream(xr, st.replace('/Fm4 Do', '').encode('latin1'))
xo = S.xref_get_key(P.xref, 'Resources/XObject')
if xo[0] == 'xref': S.xref_set_key(int(xo[1].split()[0]), 'Fm4', 'null')
else: S.xref_set_key(P.xref, 'Resources/XObject/Fm4', 'null')
LY = lead.y0                                 # the lead sits under the staff title as in the diary
lt = pymupdf.Rect(lead.x0, LY, lead.x1, LY + lead.height)
P.show_pdf_page(lt, piece(lead), 0, clip=lead)
top, bot = lt.y1, 780                         # down to the foot's 'Free to print again' line (y 787)
cy = top + (bot - top - circ.height) / 2
P.show_pdf_page(pymupdf.Rect(circ.x0, cy, circ.x1, cy + circ.height), piece(circ), 0, clip=circ)
S.set_metadata(pymupdf.open(frame).metadata)
S.save(out, garbage=3, deflate=True); print('written', out, 'lead', lead, 'circle', circ, 'at y', round(cy, 1))
