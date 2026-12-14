#!/usr/bin/env python3
"""Held previews of every locked Learn chapter, so she can see them all (her 14 Dec 13:59 "지금 런 어차피 공개 상태가 아니니
내가 다 볼 수 있게 열어줘 공개는 나중에"; Director's note 14 Dec 18:52). Library, nightly rooms run.

Run from the repo root:  python3 _workspace/learn-previews-1214/make-previews.py [--go]
Dry run by default; --go writes:
  learn/<id>-preview.html  for every locked chapter except S1 (learn/s1-preview.html is kept as it is), robots noindex, nofollow,
                           canonical = the locked card, linked only from learn/preview.html; learn/<id>.html (the locked cards),
                           learn/index.html and the sitemap are NOT touched.
  learn/preview.html       the private list in book order (Parts I-X; F8 as Part VIII card 8 -> learn/f8-preview.html), the 25
                           open chapters linking to their normal pages; a "Samples" block on top.
  learn/print/hb-<id>.pdf, wb-<id>.pdf   cut from the whole Handbook / Workbook where missing (E1-E8 and S1 exist already),
                           the way _workspace/learn-check-1210/cut-print-e1-e8.py did; every cut checked by its printed numbers.
Never writes learn/f8-preview.html, learn/s1-preview.html, learn/h1-moving-preview.html.

The page is the Learn generator's open-chapter form (_workspace/learn-gen-1203.py: mini card, kicker, headline, key dialogue,
Read & listen, Check it, Print it, prev / next), built on learn/p9.html as make-s1-preview.py did, because the generator's own
inputs (/tmp lines.json, dialog.py) are not in the repo. Content comes only from existing sources:
  - headline and key dialogue: _workspace/learn-dialog-part4-1204.py (E1-E10 headlines, E1-E8 dialogues, reviewed 10 Dec);
    otherwise the headline is the chapter's title and the dialogue is the chapter's first three spoken lines in Read & listen,
    word for word (as S1's preview);
  - the top moving picture: the one the locked card page already shows (books/pictures/*), none if it shows a Handbook page;
  - the drill: Read & listen's own next step (nx.dr[0]), as the generator;
  - GA4: every event from a preview carries held: true.
"""
import json, re, os, sys, html, subprocess
GO = '--go' in sys.argv
rl = open('books/read/index.html', encoding='utf-8').read()
CH, _ = json.JSONDecoder().raw_decode(rl[rl.index('const CH = ') + 11:])
NS = {}; exec(open('_workspace/learn-dialog-part4-1204.py', encoding='utf-8').read(), NS)
HEAD_LINES, DIALOG = NS['HEAD_LINES_4'], NS['DIALOG_4']
WHO = {'B': 'The Butler', 'P': 'Clara', 'Q': 'The Queen', 'K': 'The King', 'D': 'The Doorkeeper', 'G': 'The Guest',
       'S': 'The Stationmaster', 'H': 'Chef Pepe'}
BOLD = lambda x: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x)
LOCKED = 'e1 e2 e3 e4 e5 e6 e7 e8 e9 e10 f1 f2 f3 f4 f5 f6 f7 g1 h1 h2 h3 h4 h5 h6 h7 h8 h9 h10 l1 l2 l3 l4 l5 l6 l7 m1 m2 m3 m4 m5 m6 m7 s1 s2 s3 s4 s5 s6'.split()
KEEP = {'s1': 's1-preview.html', 'f8': 'f8-preview.html'}     # existing previews: linked, never rewritten
chs = []
for c in CH:
    if not c['part'].startswith('Part') or c['t'] == 'Part opener': continue
    part = c['part'].split('·', 1)[1].strip(); roman = c['part'].split('·')[0].replace('Part', '').strip()
    num = re.match(r'(\d+)', c['t']).group(1); title = re.sub(r'^\d+ · ', '', c['t'])
    chs.append(dict(k=c['k'], id=c['k'].lower(), part=part, roman=roman, num=num, title=title, pages=c['pages'],
                    dr=(c.get('nx', {}).get('dr') or [None])[0], wb=(c.get('nx', {}).get('wb') or [None, ''])[1], c=c))
ids = [c['id'] for c in chs]
assert set(LOCKED) <= set(ids), set(LOCKED) - set(ids)
for c in chs:
    c['locked'] = c['id'] in LOCKED or c['id'] == 'f8'
    assert c['locked'] or os.path.exists(f'learn/{c["id"]}.html'), c['id']
    c['href'] = KEEP.get(c['id']) or (f'{c["id"]}-preview.html' if c['locked'] else f'{c["id"]}.html')
open_n = sum(not c['locked'] for c in chs); assert open_n == 25, open_n
# ---------- print PDFs ----------
BOOKS = {'hb': 'Claude outputs/Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf',
         'wb': 'Claude outputs/Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf'}
def npages(pdf): return int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
def num(pdf, i):
    lay = [l.strip() for l in subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout.splitlines() if l.strip()]
    return int(lay[-1]) if lay and lay[-1].isdigit() else None
_idx = {}
def idx(kind):
    if kind not in _idx:
        _idx[kind] = {}
        for i in range(1, npages(BOOKS[kind]) + 1):
            p = num(BOOKS[kind], i)
            if p and p not in _idx[kind]: _idx[kind][p] = i
    return _idx[kind]
def wb_pages(s):
    m = re.match(r'pp?\.\s*(\d+)(?:\s*[–-]\s*(\d+))?$', (s or '').strip())
    if not m: return []
    a = int(m.group(1)); b = int(m.group(2) or a); return list(range(a, b + 1))
prints = {}
for c in chs:
    if not c['locked'] or c['id'] in KEEP: continue
    have = {}
    for kind, nums in (('hb', [p for p in c['pages'] if p < 141]), ('wb', wb_pages(c['wb']))):   # p. 141 on is the glossary (as hb-e1/e5/e6)
        f = f'learn/print/{kind}-{c["id"]}.pdf'
        if os.path.exists(f): have[kind] = f; continue
        if not nums: continue
        missing = [p for p in nums if p not in idx(kind)]
        assert not missing, (c['k'], kind, missing)
        print(('WRITE ' if GO else 'would write ') + f, 'printed pages', nums)
        if GO:
            subprocess.run(['qpdf', '--empty', '--pages', BOOKS[kind], ','.join(str(idx(kind)[p]) for p in nums), '--', f], check=True)
            assert [num(f, i) for i in range(1, npages(f) + 1)] == nums, f
        have[kind] = f
    prints[c['id']] = have
# ---------- page ----------
T = open('learn/p9.html', encoding='utf-8').read()
HEAD0 = T[:T.index('<main>')]
SCRIPT0 = T[T.index('</main>') + 7:]
assert SCRIPT0.count("var CHK='P9';") == 1
HELDJS = "var CHK='%s';(function(){var f=window.pbEv;window.pbEv=function(n,p){p=p||{};p.held=true;f(n,p)}})();"
def dialogue(c):
    if c['k'] in DIALOG:
        rows = DIALOG[c['k']]
    else:
        rows = []
        for ln in c['c']['clips'][0]['l']:
            if ln.get('text') and ln.get('who') in WHO: rows.append((WHO[ln['who']], ln['text']))
            if len(rows) == 3: break
        assert rows, c['k']
    return '<div class="dlg">' + ''.join(f'<p class="{"c" if w == "Clara" else "b"}"><span>{w}</span>“{BOLD(html.escape(t))}”</p>' for w, t in rows) + '</div>'
def media(c):
    try: s = open(f'learn/{c["id"]}.html', encoding='utf-8').read()
    except FileNotFoundError: return ''
    m = re.search(r'<img class="media" src="(\.\./books/pictures/[^"]+)" alt="([^"]*)">', s)
    return f'<img class="media" src="{m.group(1)}" alt="{m.group(2)}" style="margin:0 0 20px">' if m else ''
def drill_url(c):
    d = c['dr']
    if not d: return None
    return f"../drills.html?drill={d[0]}&tab=drill" + (f"&level={d[2]}" if d[2] else '')
def sub(s, old, new):
    assert s.count(old) == 1, (old[:60], s.count(old)); return s.replace(old, new)
pages = {}
for i, c in enumerate(chs):
    if not c['locked'] or c['id'] in KEEP: continue
    t = html.escape(c['title']); hl = html.escape(HEAD_LINES.get(c['k'], c['title']))
    kick = f'Learn · {html.escape(c["part"])} · {c["num"]} · {t}'
    body = (f'<div class="hd"><a class="mini" href="preview.html" title="All chapters (preview)" style="--k:#26296b"><span class="ix"><b>{c["num"]}</b><i>&#9835;</i></span><span class="big">{c["num"]}</span></a>'
            f'<div class="hdt"><div class="kick">{kick}</div><h1>{hl}</h1></div></div>')
    body += '<p class="held" style="margin:0 0 16px;padding:8px 12px;border-radius:10px;background:#f3f2f8;font-size:13px;color:var(--soft)">Preview for Clara Sohyun Park: not public. The public card still says “opens soon”.</p>'
    body += media(c) + dialogue(c)
    body += ('<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Listen to the chapter</h2>'
             '<p style="margin:0 0 10px;color:var(--soft);font-size:15px">The Butler and Clara, a few minutes. Press play.</p>'
             f'<iframe id="rl" src="../books/read/index-preview.html?embed=1#{c["k"]}" title="Read and listen: {t}" style="width:100%;height:900px;border:1px solid var(--line);border-radius:14px;background:#fff"></iframe>')
    u = drill_url(c)
    if u: body += ('<h2 id="chk" style="font-family:PF;font-size:24px;margin:28px 0 6px">✓ Check it</h2>'
                   '<p style="margin:0 0 10px;color:var(--soft);font-size:15px">Ten quick questions. Right here, no new page.</p>'
                   f'<iframe id="dr" src="{u}" title="Check it" loading="lazy" style="width:100%;height:620px;border:1px solid var(--line);border-radius:14px;background:#fbfaf6"></iframe>')
    pr = prints[c['id']]
    if pr:
        body += ('<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Print it</h2>'
                 '<p style="margin:0 0 10px;color:var(--soft);font-size:15px">For the piano lid, the fridge or the car. Pencils welcome. Crayons, if you must.</p><div class="prt">')
        if 'hb' in pr: body += f'<a href="print/hb-{c["id"]}.pdf" target="_blank" rel="noopener"><b>Read it</b><span>Handbook pages · PDF</span></a>'
        if 'wb' in pr: body += f'<a href="print/wb-{c["id"]}.pdf" target="_blank" rel="noopener"><b>Write it</b><span>Workbook pages · PDF</span></a>'
        body += '</div>'
    body += '<p class="note">For parents: no need to read music. Your child can listen and try this alone, five minutes a day.</p>'
    pv = chs[i - 1] if i else None; nx = chs[i + 1] if i + 1 < len(chs) else None
    body += ('<div class="pn">' + (f'<a href="{pv["href"]}">‹ {html.escape(pv["title"])}</a>' if pv else '<span></span>')
             + (f'<a href="{nx["href"]}">{html.escape(nx["title"])} ›</a>' if nx else '<span></span>') + '</div>'
             '<p class="next"><a href="preview.html">All chapters (preview)</a></p>')
    h = sub(HEAD0, '<meta name="robots" content="noindex, nofollow"><!-- held: her check first (4 Dec) -->',
            f'<meta name="robots" content="noindex, nofollow"><!-- held preview of {c["k"]} (14 Dec); learn/{c["id"]}.html stays the locked card -->')
    h = sub(h, '<link rel="canonical" href="https://thepianobutler.com/learn/p9.html">', f'<link rel="canonical" href="https://thepianobutler.com/learn/{c["id"]}.html">')
    h = h.replace('Count the gap between two notes | Piano Butler', f'{hl} | Piano Butler')
    h = h.replace('Count the notes, not the gaps. C to E is a third: count both ends.', t)
    assert h.count(f'{hl} | Piano Butler') == 2, c['k']
    sc = sub(SCRIPT0, "var CHK='P9';", HELDJS % c['k'])
    if not u:
        sc = sc[:sc.index("addEventListener('message'")] + sc[sc.index("document.querySelectorAll('.prt a')"):]
    page = h + f'<main>{body}</main>' + sc
    assert 'p9' not in page.lower().replace('learn/p9', ''), c['k']
    pages[f'learn/{c["id"]}-preview.html'] = page
# ---------- the list ----------
SAMPLES = [('h1-moving-preview.html', 'Chords and triads, with moving pictures in time with the words (H1)'),
           ('f8-preview.html', "The piano's story (F8)"),
           ('styles-baroque-1-preview.html', 'Styles through time: Baroque 1'),
           ('s1-fun-preview.html', 'Major scales, the fun pass (S1)')]
li = '<h2 class="pt">Samples</h2><ul class="ls">' + ''.join(
    f'<li><a href="{f}">{html.escape(n)}</a></li>' for f, n in SAMPLES if os.path.exists('learn/' + f) or f in ('h1-moving-preview.html', 'f8-preview.html')) + '</ul>'
cur = None
for c in chs:
    if c['part'] != cur:
        if cur: li += '</ol>'
        cur = c['part']; li += f'<h2 class="pt">Part {c["roman"]} · {html.escape(cur)}</h2><ol class="ls">'
    tag = '<span class="op">open</span>' if not c['locked'] else '<span class="pv">preview</span>'
    li += f'<li><a href="{c["href"]}">{c["num"]} · {html.escape(c["title"])}</a> {tag}</li>'
li += '</ol>'
LCSS = ('<style>.pt{font-family:PF;font-size:22px;margin:30px 0 8px}.ls{margin:0;padding-left:0;list-style:none}.ls li{padding:9px 0;border-bottom:1px solid var(--line);font-size:16px;line-height:1.4}'
        '.ls a{color:var(--navy);font-weight:600;text-decoration:none}.ls a:hover{text-decoration:underline}.ls span{display:inline-block;margin-left:6px;padding:1px 8px;border-radius:999px;font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;vertical-align:1px}'
        '.ls .op{background:#e9f4ee;color:#2f7a4f}.ls .pv{background:#f3f2f8;color:var(--soft)}</style>')
h = sub(HEAD0, '<meta name="robots" content="noindex, nofollow"><!-- held: her check first (4 Dec) -->', '<meta name="robots" content="noindex, nofollow"><!-- private list of Learn previews (14 Dec); not linked from any page -->')
h = sub(h, '<link rel="canonical" href="https://thepianobutler.com/learn/p9.html">', '')
h = h.replace('Count the gap between two notes | Piano Butler', 'Learn: every chapter (preview) | Piano Butler').replace('Count the notes, not the gaps. C to E is a third: count both ends.', 'Every Learn chapter, for her check.')
h = sub(h, '</head>', LCSS + '</head>')
n_prev = sum(1 for c in chs if c['locked'])
lst = (h + '<main><div class="kick">Learn · Preview</div><h1>Every chapter</h1>'
       f'<p class="lead">Not public. {open_n} chapters are open; the other {n_prev} open here as previews. The public Learn page and its cards are unchanged.</p>'
       + li + '<p class="next"><a href="index.html">The public Learn page</a></p></main></body></html>')
pages['learn/preview.html'] = lst
for f in ('learn/f8-preview.html', 'learn/s1-preview.html', 'learn/h1-moving-preview.html'): assert f not in pages
for f, s in pages.items():
    assert '<meta name="robots" content="noindex, nofollow">' in s, f
    if GO: open(f, 'w', encoding='utf-8').write(s)
print(('wrote ' if GO else 'would write ') + str(len(pages)) + ' pages:', len(pages) - 1, 'chapter previews + learn/preview.html')
