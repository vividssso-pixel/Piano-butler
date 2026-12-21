# 21 Dec 2026 (Library; the Director's note 13:14, her 13:11 "고쳐줘"): give the reference sheet PDFs that still carry the
# app's print title "Practice Drills | Piano Butler" their own name, as the open shelf names its sheets ("Form | Piano Butler").
# Only the document information (Title, Author) changes; every page object and content stream is copied as it is.
# Re-run after any rebuild of these PDFs:  python3 set_titles.py <site root> [--write]
import sys, os, hashlib
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject
import shutil, tempfile
TITLES = {   # file in printables/pdf/sheets/ -> the sheet's own name (shelf card on printables.html, or the sheet's printed heading)
    'time-signatures.pdf':   'Time signatures',      # open (shelf card "Time signatures")
    'aural.pdf':             'Aural',                # held page aural-skills.html; printed heading AURAL
    'technique.pdf':         'Technique',            # held page piano-technique.html; printed heading TECHNIQUE
    'words-about-music.pdf': 'Words about music',    # held page words-about-music.html; printed heading WORDS ABOUT MUSIC
    'composers.pdf':         'Composers',            # no page links it; printed heading COMPOSERS
    'form-and-texture.pdf':  'Form and texture',     # no page links it (split into form.pdf and texture.pdf); heading FORM · TEXTURE
}
root, write = sys.argv[1], '--write' in sys.argv
def streams(r):                                      # every page's content stream(s), raw (still compressed) bytes
    out = []
    for p in r.pages:
        c = p['/Contents'].get_object()
        parts = list(c) if isinstance(c, ArrayObject) else [c]
        out.append([x.get_object()._data for x in parts])
    return out
for name, t in TITLES.items():
    f = os.path.join(root, 'printables/pdf/sheets', name)
    r = PdfReader(f); old = (r.metadata or {}).get('/Title')
    title = f'{t} | Piano Butler'
    if old == title: print('already', name); continue
    assert old == 'Practice Drills | Piano Butler', (name, old)
    w = PdfWriter(clone_from=r)
    md = {k: v for k, v in (r.metadata or {}).items()}; md['/Title'] = title; md['/Author'] = 'Piano Butler'
    w.add_metadata(md)
    tmp = os.path.join(tempfile.gettempdir(), 'pbtitle-' + name)          # outside the folder (no deleting there)
    with open(tmp, 'wb') as fh: w.write(fh)
    r2 = PdfReader(tmp)
    assert len(r2.pages) == len(r.pages)
    assert streams(r2) == streams(r), 'content stream changed: ' + name
    assert r2.metadata['/Title'] == title
    print(('WRITE ' if write else 'dry   ') + name, repr(old), '->', repr(title), len(r.pages), 'pages')
    if write: shutil.copyfile(tmp, f)
