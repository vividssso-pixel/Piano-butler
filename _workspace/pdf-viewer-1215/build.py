#!/usr/bin/env python3
"""Look inside, then download (her 15 Dec 13:25-13:27; Director's note 13:58). Run from the repo root.

  python3 _workspace/pdf-viewer-1215/build.py diary   part 1: the pocket diary's pictures and page, the diary page
                                                      without the mini, the viewer (printables/view.html), pdf.js
  python3 _workspace/pdf-viewer-1215/build.py all     part 2: every other tracked printables page's PDF links open
                                                      the viewer; the key pages' generator calls route() too

Both parts can run again: nothing changes the second time. pdf.js (pdfjs-dist 3.11.174, legacy build, Apache-2.0)
is copied into lib/pdfjs/ from this folder's pdfjs/.
"""
import html.parser
import json
import os
import re
import shutil
import subprocess
import sys

K = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, K)
from route import route, A  # noqa: E402

MODE = sys.argv[1] if len(sys.argv) > 1 else ''
if MODE not in ('diary', 'all'):
    sys.exit(__doc__)
if not os.path.exists('printables/practice-diary.html'):
    sys.exit('run from the repo root')

DIARY = 'printables/practice-diary.html'
POCKET = 'printables/pocket-practice-diary.html'
MINI = 'printables/pdf/my-practice-diary-mini.pdf'

TITLES = {  # files linked from several pages, or whose page title is not the file's
    'practice-diary.pdf': 'Practice diary (A4)',
    'practice-diary-booklet.pdf': 'Practice diary: A5 booklet',
    'my-practice-diary-mini-booklet.pdf': 'Pocket practice diary: booklet',
    'my-practice-diary-mini.pdf': 'Pocket practice diary: single A5 pages',
    'scales.pdf': 'Scales: the whole book',
    'scales-major.pdf': 'Scales: the major keys',
    'scales-minor.pdf': 'Scales: the minor keys',
    'chords.pdf': 'Chords',
}


def read(p):
    return open(p, encoding='utf-8').read()


def write(p, t):
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write(t)


def once(t, old, new, what):
    n = t.count(old)
    if n != 1:
        sys.exit('%s: expected once, found %d' % (what, n))
    return t.replace(old, new)


def run(*a):
    return subprocess.run(a, check=True, capture_output=True, text=True).stdout


class Attrs(html.parser.HTMLParser):
    def handle_starttag(self, tag, attrs):
        self.a = dict(attrs)


def attrs(tag):
    p = Attrs()
    p.feed(tag)
    return p.a


VA = re.compile(r'<a\b[^>]*?\bhref="view\.html\?f=[^"<>]+"[^>]*>')
GONE = ('href', 'download', 'target', 'rel', 'data-pb-item')


def check_routed(before, after, page):
    """Outside the PDF links nothing may differ; inside them only href, download, target, rel and data-pb-item."""
    old = [m.group(0) for m in A.finditer(before)]
    if A.sub('\x00', before).count('\x00') != len(old):
        sys.exit(page + ': stray NUL')
    # the links that were already view links stay as they are; the new ones replace the old PDF links one for one
    b_mask = VA.sub('\x01', A.sub('\x00', before))
    a_mask = VA.sub('\x01', after)
    if b_mask.replace('\x00', '\x01') != a_mask:
        sys.exit(page + ': text outside the links changed')
    pos = [i for i, c in enumerate(b_mask) if c in '\x00\x01']
    new = [m.group(0) for m in VA.finditer(after)]
    k = 0
    for i, c in enumerate(pos):
        if b_mask[c] == '\x00':
            o, n = old[k], new[i]
            k += 1
            ao, an = attrs(o), attrs(n)
            f = re.search(r'href="pdf/([^"]+)"', o).group(1)
            if an.get('href', '').split('&')[0] != 'view.html?f=' + f:
                sys.exit('%s: wrong file in %s' % (page, n))
            if an.get('data-pb-view') != ao.get('data-pb-item'):
                sys.exit('%s: item lost in %s' % (page, n))
            keep_o = {x: v for x, v in ao.items() if x not in GONE}
            keep_n = {x: v for x, v in an.items() if x not in ('href', 'data-pb-view')}
            if keep_o != keep_n:
                sys.exit('%s: a link changed more than allowed: %s' % (page, o))


def route_page(p):
    slug = os.path.basename(p)[:-5]
    t = read(p)
    r = route(t, slug)
    if r != t:
        check_routed(t, r, p)
        write(p, r)
        return True
    return False


def tracked_pages():
    out = run('git', 'ls-files', 'printables/*.html').split()
    if os.path.exists(POCKET) and POCKET not in out:
        out.append(POCKET)
    return sorted(p for p in out if os.path.basename(p) != 'view.html' and p.count('/') == 1)


def pdf_size(f):
    info = run('pdfinfo', 'printables/pdf/' + f)
    n = int(re.search(r'^Pages:\s+(\d+)', info, re.M).group(1))
    w, h = re.search(r'^Page size:\s+([\d.]+) x ([\d.]+)', info, re.M).groups()
    return n, round(float(w)), round(float(h))


def files_map():
    """Every PDF any printables page links (before or after routing), with its title, page count, size and item."""
    use = {}
    for p in tracked_pages():
        t = read(p)
        slug = os.path.basename(p)[:-5]
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
        h1 = re.sub(r'<[^>]+>', '', h1.group(1)).strip() if h1 else slug
        for m in re.finditer(r'<a\b[^>]*?\bhref="(?:pdf/|view\.html\?f=)([^"&<>]+?\.pdf)[^"]*"[^>]*>', t):
            f = m.group(1)
            item = re.search(r'data-pb-(?:item|view)="([^"]+)"', m.group(0))
            use.setdefault(f, []).append((slug, h1, item.group(1) if item else None))
    files = {}
    for f in sorted(use):
        if not os.path.exists('printables/pdf/' + f):
            sys.exit('missing PDF: printables/pdf/' + f)
        stem = os.path.basename(f)[:-4]
        pages = use[f]
        own = [u for u in pages if u[0] == stem] or [pages[0]]
        t = TITLES.get(f) or own[0][1]
        # a file linked under two item names (the enharmonic twins' key pages) takes its own page's name;
        # the download event's `from` still names the page it came from
        items = [own[0][2]] if own[0][2] else sorted({u[2] for u in pages if u[2]})
        n, w, h = pdf_size(f)
        files[f] = {'t': t, 'n': n, 'w': w, 'h': h, 'i': items[0] if items else os.path.basename(f)}
    return files


def write_viewer():
    files = files_map()
    t = read(os.path.join(K, 'view.tmpl.html'))
    t = once(t, '/*FILES-BEGIN*/{}/*FILES-END*/',
             '/*FILES-BEGIN*/' + json.dumps(files, ensure_ascii=False, separators=(',', ':')) + '/*FILES-END*/', 'FILES')
    write('printables/view.html', t)
    os.makedirs('lib/pdfjs', exist_ok=True)
    for f in ('pdf.min.js', 'pdf.worker.min.js', 'LICENSE'):
        shutil.copyfile(os.path.join(K, 'pdfjs', f), os.path.join('lib/pdfjs', f))
    print('viewer: %d files' % len(files))
    return files


def part_diary():
    # 1. the pocket diary's pictures, from the PDF (cover at 1240 px for the top; four inside pages at 910 px)
    from PIL import Image
    tmp = os.path.join(K, 'tmp')
    os.makedirs(tmp, exist_ok=True)
    jobs = [(1, 1240, 'pocket-diary-cover-1240.jpg'), (1, 910, 'pocket-diary-cover.jpg'),
            (8, 910, 'pocket-diary-week.jpg'), (9, 910, 'pocket-diary-draw.jpg'), (32, 910, 'pocket-diary-certificate.jpg')]
    size = {}
    for pg, w, name in jobs:
        run('pdftoppm', '-f', str(pg), '-l', str(pg), '-scale-to-x', str(w), '-scale-to-y', '-1', '-jpeg',
            '-jpegopt', 'quality=88', '-singlefile', MINI, os.path.join(tmp, 'x'))
        shutil.move(os.path.join(tmp, 'x.jpg'), 'printables/img/' + name)
        size[name] = Image.open('printables/img/' + name).size
    # the mission quoted on the page is printed in the diary
    txt = run('pdftotext', MINI, '-')
    if 'once grumpy, once delighted' not in txt:
        sys.exit('the quoted mission is not in the mini diary')

    # 2. the pocket diary's page (held: noindex, not in the sitemap)
    t = read(os.path.join(K, 'pocket.tmpl.html'))
    cw, ch = size['pocket-diary-cover-1240.jpg']
    t = once(t, 'width="1240" height="1754"', 'width="%d" height="%d"' % (cw, ch), 'cover size')
    tw, th = size['pocket-diary-cover.jpg']
    t = t.replace('width="910" height="1288"', 'width="%d" height="%d"' % (tw, th))
    write(POCKET, route(t, 'pocket-practice-diary'))

    # 3. the diary page: the mini goes to its own page; a link to it near the bottom; the old click counter goes
    #    (its selector a[href$=".pdf"] no longer matches; the viewer counts the downloads)
    d = read(DIARY)
    if 'pocket-practice-diary.html' not in d:
        i = d.index('<div class="kids">')
        j = d.index('<div class="note">')
        d = d[:i] + ('<div class="other"><div><h2>Need something smaller?</h2><p>The pocket practice diary: the same '
                     'twelve weeks in an A5 booklet to carry to lessons, with a mission from the Butler every week.</p>'
                     '</div><a class="btn2" href="pocket-practice-diary.html">The pocket diary <span aria-hidden="true">'
                     '&nbsp;→</span></a></div>\n') + d[j:]
        d = once(d, '.note{margin-top:44px;',
                 '.other{margin-top:44px;border-top:1.5px solid var(--navy);padding-top:18px;display:flex;flex-wrap:wrap;'
                 'align-items:center;justify-content:space-between;gap:12px} .other h2{font-size:24px;font-weight:900} '
                 '.other p{margin:4px 0 0;color:var(--navy-soft)} .other .btn2{margin-left:0}\n.note{margin-top:44px;', 'css')
        d = once(d, '<script>document.querySelectorAll(\'a[href$=".pdf"]\').forEach(function(a){a.addEventListener(\'click\','
                    'function(){try{gtag(\'event\',\'diary_download\',{file:a.getAttribute(\'href\').replace(\'pdf/\',\'\')})}'
                    'catch(e){}})});</script>\n', '', 'diary_download script')
    write(DIARY, d)
    route_page(DIARY)

    # 4. the viewer
    write_viewer()
    print('part 1 done: %s, %s, printables/view.html, lib/pdfjs/, 5 pictures' % (DIARY, POCKET))


def part_all():
    changed = []
    for p in tracked_pages():
        if route_page(p):
            changed.append(p)
    write_viewer()
    # the key pages' generator routes its own output, so a re-run keeps the viewer links
    g = '_workspace/scales-key-pages-1213/make-key-pages.py'
    s = read(g)
    if 'pdf-viewer-1215' not in s:
        s = once(s, "    open(out, 'w', encoding='utf-8').write(h)\n",
                 "    h = _route(h, os.path.basename(out)[:-5])  # look inside, then download (15 Dec)\n"
                 "    open(out, 'w', encoding='utf-8').write(h)\n", 'generator write')
        k = s.index('\nimport ') + 1
        s = s[:k] + ("import sys as _sys, os as _os\n_sys.path.insert(0, _os.path.join(_os.path.dirname("
                     "_os.path.abspath(__file__)), '..', 'pdf-viewer-1215'))\nfrom route import route as _route  # noqa: E402\n") + s[k:]
        write(g, s)
    print('pages changed: %d' % len(changed))
    for p in changed:
        print('  ' + p)


if MODE == 'diary':
    part_diary()
else:
    part_all()
