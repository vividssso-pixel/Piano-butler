#!/usr/bin/env python3
"""The open sheet circle-of-fifths-to-colour.pdf takes its content from the diary's p. 7 (as sheet-frame-1215 placed it:
the old-style sheet = diary p. 7, its content clipped and placed at scale 1.0 inside the template frame).
This swaps only that content: the frame (head, staff title, foot, QR, title metadata) is the live sheet's own.
python3 circle_sheet.py <live sheet.pdf> <diary.pdf> <out.pdf>
Steps: the diary's p. 7 alone, everything outside the clip redacted (no hidden words), the live sheet's content form
taken out of its page and the new p. 7 shown with the same clip and the same offset (Fm4: BBox and Matrix)."""
import pymupdf, sys, re
live, diary, out = sys.argv[1:4]
S = pymupdf.open(live); P = S[0]; H = P.rect.height
fm = [x for x in P.get_xobjects() if x[1] == 'Fm4' and x[2] == 0]; assert len(fm) == 1
o = S.xref_object(fm[0][0])
bb = [float(v) for v in re.search(r'/BBox \[ ([^\]]+) \]', o).group(1).split()]
mx = [float(v) for v in re.search(r'/Matrix \[ ([^\]]+) \]', o).group(1).split()]
clip = pymupdf.Rect(bb[0], H - bb[3], bb[2], H - bb[1])          # in the diary page's top-left coordinates
dx, dy = mx[4], -mx[5]
D = pymupdf.open(diary); C = pymupdf.open(); C.insert_pdf(D, from_page=6, to_page=6); cp = C[0]
assert 'My circle of fifths' in cp.get_text()
W = cp.rect
for r in (pymupdf.Rect(0, 0, W.x1, clip.y0), pymupdf.Rect(0, clip.y1, W.x1, W.y1), pymupdf.Rect(0, clip.y0, clip.x0, clip.y1), pymupdf.Rect(clip.x1, clip.y0, W.x1, clip.y1)):
    cp.add_redact_annot(r)
cp.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
outside = ''.join(cp.get_text('text', clip=r) for r in (pymupdf.Rect(0, 0, W.x1, clip.y0 - 1), pymupdf.Rect(0, clip.y1 + 1, W.x1, W.y1)))
assert not outside.strip(), outside
# take the old content form out of the page: the page's own stream ends "q /Fm4 Do"
for xr in P.get_contents():
    st = S.xref_stream(xr).decode('latin1')
    if '/Fm4 Do' in st:
        assert st.count('/Fm4 Do') == 1; S.update_stream(xr, st.replace('/Fm4 Do', '').encode('latin1'))
# drop the old form from the page's resources too, so the file carries no copy of the old drawing
xo = S.xref_get_key(P.xref, 'Resources/XObject')
if xo[0] == 'xref':
    rx = int(xo[1].split()[0]); S.xref_set_key(rx, 'Fm4', 'null')
else:
    S.xref_set_key(P.xref, 'Resources/XObject/Fm4', 'null')
P.show_pdf_page(pymupdf.Rect(clip.x0 + dx, clip.y0 + dy, clip.x1 + dx, clip.y1 + dy), C, 0, clip=clip)
S.set_metadata(pymupdf.open(live).metadata)
S.save(out, garbage=3, deflate=True); print('written', out, 'clip', clip, 'offset', dx, dy)
