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
# 21 Dec 2026 later (Library room window): the single sheets had NO Title (the tab showed the file name); they get the
# sheet's own name, as on its page. Every PDF here also gets Author "Piano Butler"; a Title already the sheet's own is kept.
TITLES.update({
    'big-grand-staff.pdf':                   'Big grand staff',
    'circle-of-fifths-to-colour.pdf':        'Circle of fifths to colour',
    'diploma-programme-planner-abrsm.pdf':   'LRSM / FRSM recital programme planner',
    'diploma-programme-planner-ameb.pdf':    'CertP / AMusA / LMusA recital programme planner',
    'diploma-programme-planner-trinity.pdf': 'ATCL / LTCL / FTCL recital programme planner',
    'grand-staff-paper.pdf':                 'Grand staff paper',
    'manuscript-paper-large.pdf':            'Large manuscript paper (5 mm)',
    'manuscript-paper-medium.pdf':           'Medium manuscript paper (4 mm)',
    'manuscript-paper-small.pdf':            'Small manuscript paper (3.5 mm)',
    'one-key-a-day.pdf':                     'One key a day',
    'scale-fingering-chart.pdf':             'Scale fingering chart',
    'staff-and-keyboard-paper.pdf':          'Staff and keyboard paper',
    'technical-work-preliminary.pdf':        'AMEB Preliminary technical work checklist',
    'weekly-practice.pdf':                   'Weekly practice sheet',
    'technical-work-blank.pdf':              'Technical work checklist',   # general, no board (her 21 Dec 22:28), her 22:04-22:06
})
for g in range(1, 9): TITLES[f'technical-work-grade-{g}.pdf'] = f'AMEB Grade {g} technical work checklist'
root, write = sys.argv[1], '--write' in sys.argv
def streams(r):                                      # every page's content stream(s), raw (still compressed) bytes
    out = []
    for p in r.pages:
        c = p['/Contents'].get_object()
        parts = list(c) if isinstance(c, ArrayObject) else [c]
        out.append([x.get_object()._data for x in parts])
    return out
folder = os.path.join(root, 'printables/pdf/sheets')
for name in sorted(os.listdir(folder)):
    if not name.endswith('.pdf'): continue
    f = os.path.join(folder, name)
    r = PdfReader(f); md0 = dict(r.metadata or {}); old = md0.get('/Title')
    if name in TITLES: title = f'{TITLES[name]} | Piano Butler'
    else:
        assert old and old != 'Practice Drills | Piano Butler', ('no title known for', name, old)
        title = old                                  # already its own name: keep
    if old == title and md0.get('/Author') == 'Piano Butler': print('already', name); continue
    assert old in (None, title, 'Practice Drills | Piano Butler'), (name, old)
    w = PdfWriter(f, incremental=True)              # appends only the new info block: the original bytes stay as they are
    md = dict(md0); md['/Title'] = title; md['/Author'] = 'Piano Butler'
    w.add_metadata(md)
    tmp = os.path.join(tempfile.gettempdir(), 'pbtitle-' + name)          # outside the folder (no deleting there)
    with open(tmp, 'wb') as fh: w.write(fh)
    r2 = PdfReader(tmp)
    assert len(r2.pages) == len(r.pages)
    assert streams(r2) == streams(r), 'content stream changed: ' + name
    assert r2.metadata['/Title'] == title and r2.metadata['/Author'] == 'Piano Butler'
    print(('WRITE ' if write else 'dry   ') + name, repr(old), '->', repr(title), len(r.pages), 'pages')
    if write: shutil.copyfile(tmp, f)
