# 22 Dec 2026 (Library window 2; board item "Reference shelf polish", rec. "same step later"): Title and Author for the site
# PDFs outside printables/pdf/sheets/ that have none: the 24 Scales key pages, the Scales and Chords books, the pocket diary.
# Same way as set_titles.py: an incremental update, the old bytes stay as they are. Names: each key page's own <h1>; the books' covers.
# Re-run after any rebuild of these PDFs:  python3 set_titles_more.py <site root> [--write]
import sys, os, re, glob, shutil, tempfile
from pypdf import PdfReader, PdfWriter
root = sys.argv[1]; write = '--write' in sys.argv
T = {'scales.pdf': 'Scales, major and minor', 'scales-major.pdf': 'Scales, major', 'scales-minor.pdf': 'Scales, minor',
     'chords.pdf': 'Chords', 'my-practice-diary-mini.pdf': 'My Practice Diary, pocket size',
     'my-practice-diary-mini-booklet.pdf': 'My Practice Diary, pocket booklet'}
todo = {os.path.join(root, 'printables/pdf', k): v for k, v in T.items()}
import subprocess
for f in subprocess.check_output(['git', '-C', root, 'ls-files', 'printables/pdf/keys/*.pdf'], text=True).split():      # tracked files only
    f = os.path.join(root, f)
    page = os.path.join(root, 'printables', os.path.basename(f)[:-4] + '.html')
    todo[f] = re.search(r'<h1[^>]*>([^<]+)</h1>', open(page, encoding='utf-8').read()).group(1).strip()
for f, name in todo.items():
    title = name + ' | Piano Butler'
    old = open(f, 'rb').read(); r = PdfReader(f); md = {k: v for k, v in (r.metadata or {}).items() if type(v).__name__ != 'NullObject'}
    if md.get('/Title') == title and md.get('/Author') == 'Piano Butler': print('already', f); continue
    assert not md.get('/Title'), (f, md)
    w = PdfWriter(f, incremental=True); md['/Title'] = title; md['/Author'] = 'Piano Butler'; w.add_metadata(md)
    tmp = os.path.join(tempfile.gettempdir(), 'pbt2-' + os.path.basename(f))
    with open(tmp, 'wb') as fh: w.write(fh)
    new = open(tmp, 'rb').read(); r2 = PdfReader(tmp)
    assert new.startswith(old), 'old bytes changed: ' + f
    assert len(r2.pages) == len(r.pages) and r2.metadata['/Title'] == title
    print('WRITE' if write else 'dry', os.path.relpath(f, root), '->', title, len(r.pages), 'pp. +%d B' % (len(new) - len(old)))
    if write: shutil.copyfile(tmp, f)
