#!/usr/bin/env python3
"""python3 head5.py <time-signatures.pdf, the app's print> <print of build5.py's empty time-signatures sheet> <out.pdf>
Time signatures is the app's own print, which she approved as it is: only the label at the top right changes, to "REFERENCE 03 · TIME SIGNATURES"."""
import sys, pymupdf
a, b, out = sys.argv[1:4]; d = pymupdf.open(a); p = d[0]; h = pymupdf.open(b)
R = pymupdf.Rect(300, 33, 556, 46)
assert 'T' in p.get_text(clip=R) and not p.get_text(clip=R).strip().startswith('R'), 'the label has been changed before'
p.add_redact_annot(R); p.apply_redactions(images=0, graphics=0); assert not p.get_text(clip=R).strip()
p.show_pdf_page(R, h, 0, clip=R); d.save(out, garbage=3, deflate=True); print(pymupdf.open(out)[0].get_text(clip=R).strip())
