#!/usr/bin/env python3
"""The Workbook chapters the app opens for everyone (public files): cut again from the whole Workbook.

    python3 _workspace/level-books/recut_free_chapters.py          # dry run: says which files are behind
    python3 _workspace/level-books/recut_free_chapters.py --go     # writes them (the old ones go to the backup folder)

Which chapters: the rooms in house.json whose Workbook file lies in 'Claude outputs/Workbook chapters/' (seven on 24 Dec 2026).
Which pages: that room's Workbook pages in house.json. Nothing is typed: every page is the whole Workbook's page.
Runs on the Mac (pypdf, pdftoppm, pdftotext). The files are tracked and published with the site: commit them after --go.
"""
import sys, os, re, json, subprocess, hashlib, shutil, tempfile
from pypdf import PdfReader, PdfWriter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WHOLE = os.path.join(ROOT, 'Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf')
PUBLIC = 'Claude outputs/Workbook chapters/'
BACKUP = os.path.join(ROOT, 'Claude outputs/_books-1223/before/free-chapters')


def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()
def words(pdf, a, b): return ' '.join(subprocess.run(['pdftotext', '-layout', '-f', str(a), '-l', str(b), pdf, '-'], capture_output=True, text=True).stdout.split())
def picture(pdf, n, tmp, tag):
    out = os.path.join(tmp, tag)
    subprocess.run(['pdftoppm', '-r', '50', '-f', str(n), '-l', str(n), '-png', '-singlefile', pdf, out], check=True)
    return open(out + '.png', 'rb').read()


def main():
    go = '--go' in sys.argv
    house = json.load(open(os.path.join(ROOT, '_workspace/level-books/house.json'), encoding='utf8'))
    jobs = []
    for r in house['rooms']:
        wb = r.get('wb')
        if wb and wb[0] and wb[0].startswith(PUBLIC):
            n = [int(x) for x in re.findall(r'\d+', wb[1])]
            jobs.append((r['en'], os.path.join(ROOT, wb[0]), list(range(n[0], n[-1] + 1))))
    print(f'whole Workbook {md5(WHOLE)[:12]}; {len(jobs)} public chapter files')
    src = PdfReader(WHOLE); behind = 0; tmp = tempfile.mkdtemp()
    for name, path, pages in jobs:
        old = PdfReader(path); title = (old.metadata or {}).get('/Title') or f'The Piano Butler Workbook · {name}'
        same = len(old.pages) == len(pages) and all(picture(path, i + 1, tmp, 'a') == picture(WHOLE, p, tmp, 'b') for i, p in enumerate(pages))
        print(f"  {'up to date' if same else 'BEHIND    '}  {os.path.relpath(path, ROOT)}  = Workbook p. {pages[0]}" + (f'-{pages[-1]}' if len(pages) > 1 else ''))
        if same: continue
        behind += 1
        if not go: continue
        w = PdfWriter()
        for p in pages: w.add_page(src.pages[p - 1])
        w.add_metadata({'/Title': title, '/Author': 'Piano Butler'})
        new = os.path.join(tmp, 'new.pdf')
        with open(new, 'wb') as f: w.write(f)
        # the new file must be the whole Workbook's pages: same pictures, same words
        assert len(PdfReader(new).pages) == len(pages)
        for i, p in enumerate(pages):
            assert picture(new, i + 1, tmp, 'a') == picture(WHOLE, p, tmp, 'b'), (name, p, 'picture')
            assert words(new, i + 1, i + 1) == words(WHOLE, p, p), (name, p, 'words')
        os.makedirs(BACKUP, exist_ok=True)
        keep = os.path.join(BACKUP, os.path.basename(path))
        if not os.path.exists(keep): shutil.copy2(path, keep)
        shutil.copyfile(new, path)
        print(f'      written: {len(pages)} page(s), {os.path.getsize(path) // 1024} KB, title {title!r}; the old file is in {os.path.relpath(BACKUP, ROOT)}/')
    print(f'{behind} file(s) behind the Workbook' + ('' if go or not behind else ': run again with --go to write them'))


if __name__ == '__main__':
    main()
