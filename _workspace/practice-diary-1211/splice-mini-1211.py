# Splice the changed pages of the rebuilt mini diary into the live PDFs (11 Dec 2026).
# usage: python3 splice-mini-1211.py LIVE NEW OUT page[,page...]   (1-based pages taken from NEW)
import sys
from pypdf import PdfReader, PdfWriter
live, new, out, pages = sys.argv[1], sys.argv[2], sys.argv[3], {int(p) for p in sys.argv[4].split(',')}
L, N = PdfReader(live), PdfReader(new)
assert len(L.pages) == len(N.pages), (len(L.pages), len(N.pages))
w = PdfWriter()
for i in range(len(L.pages)):
    w.add_page(N.pages[i] if i + 1 in pages else L.pages[i])
w.add_metadata({k: v for k, v in (L.metadata or {}).items()})
w.write(out); print(out, len(L.pages), 'pages; from new:', sorted(pages))
