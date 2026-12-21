#!/usr/bin/env python3
# 21 Dec 2026 (her 22:04-22:06). Checks for the technical work sheets and pages:
#   python3 check-rows.py <site root>
# 1. No exercise code, title or purpose text from data_technical_ameb.js in any of the ten PDFs or ten pages (0 hits).
# 2. Every numbered row in the nine PDFs equals data_technical_ameb.js (code, scale, extent), row counts unchanged;
#    section headings equal the data's; the exercise block has as many write-in lines as the grade has exercises.
# 3. The blank sheet carries no exam content: no numbered code, no scale / key name, no AMEB requirement wording.
import json, os, re, subprocess, sys, unicodedata
import pymupdf
ROOT = sys.argv[1]
D = json.loads(subprocess.run(['node', '-e', "eval(require('fs').readFileSync(process.argv[1],'utf8').replace('const DATA_TECHNICAL_AMEB','globalThis.D'));console.log(JSON.stringify(D))",
                               os.path.join(ROOT, 'data_technical_ameb.js')], capture_output=True, text=True, check=True).stdout)
LEVELS = [('Prelim', 'preliminary', 'P'), ('G1', 'grade-1', '1'), ('G2', 'grade-2', '2'), ('G3', 'grade-3', '3'), ('G4', 'grade-4', '4'),
          ('G5', 'grade-5', '5'), ('G6', 'grade-6', '6'), ('G7', 'grade-7', '7'), ('G8', 'grade-8', '8')]
SLUGS = [s for _, s, _ in LEVELS] + ['blank']
norm = lambda t: re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', t).replace('\u2011', '-')).strip().lower()
bad = 0

# ---- 1. forbidden strings ----
forbid = set()
for k, L in D.items():
    for x in L['exercises']:
        forbid.add(x['purpose']); forbid.add(x['purpose'][4:] if x['purpose'].startswith('for ') else x['purpose'])
        for p in x['pieces']:
            forbid.add(p); forbid.add(re.sub(r'\s*\((right|left) hand\)|\s*\(part \d\)', '', p))
forbid = sorted({norm(f) for f in forbid if len(f) > 3})
codes = sorted({x['code'] for L in D.values() for x in L['exercises']})
def texts(slug):
    pdf = os.path.join(ROOT, 'printables/pdf/sheets/technical-work-%s.pdf' % slug)
    page = os.path.join(ROOT, 'printables/technical-work-checklist-%s.html' % slug)
    t_pdf = ' '.join(p.get_text() for p in pymupdf.open(pdf))
    raw = open(page, encoding='utf-8').read()
    t_page = re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<style>.*?</style>', ' ', raw))      # visible text + JSON-LD / meta values
    t_page += ' ' + ' '.join(re.findall(r'content="([^"]*)"', raw)) + ' ' + ' '.join(re.findall(r'alt="([^"]*)"', raw))
    return {'pdf': norm(t_pdf), 'page': norm(t_page.replace('&amp;', '&'))}
hits = 0
for slug in SLUGS:
    for where, t in texts(slug).items():
        for f in forbid:
            if re.search(r'(?<![a-z])' + re.escape(f) + r'(?![a-z])', t): print('HIT', slug, where, repr(f)); hits += 1
        for c in codes:
            if re.search(r'(?<![\w.])' + re.escape(c.lower()) + r'(?![\w])', t): print('HIT code', slug, where, c); hits += 1
print('1. forbidden strings (%d titles/purposes, %d codes) in 10 PDFs + 10 pages: %d hits' % (len(forbid), len(codes), hits)); bad += hits

# ---- 2. rows ----
# Characters (rawdict), each row read left to right line by line, compared without spaces (the type-3 fonts give no word spaces).
def chars(page):
    out = []
    for b in page.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            for sp in l['spans']:
                for c in sp['chars']:
                    if c['c'].strip(): out.append(dict(c=c['c'], x0=c['origin'][0], y0=c['bbox'][1], x1=c['bbox'][2], y1=c['bbox'][3], b=c['origin'][1], f=sp['font'], sz=sp['size']))
    return out
def read(cs):   # left to right within lines (lines = baseline clusters of 2.5 pt)
    cs = sorted(cs, key=lambda c: c['b']); lines = []
    for c in cs:
        if lines and abs(c['b'] - lines[-1][0]) < 2.5: lines[-1][1].append(c)
        else: lines.append([c['b'], [c]])
    return ''.join(''.join(c['c'] for c in sorted(l[1], key=lambda c: c['x0'])) for l in lines)
def words(page):
    return [dict(t=w[4], x0=w[0], y0=w[1], x1=w[2], y1=w[3]) for w in page.get_text('words')]
nospace = lambda t: re.sub(r'\s+', '', unicodedata.normalize('NFKC', t)).lower()
differ = 0; rows_total = 0
for key, slug, pre in LEVELS:
    L = D[key]; page = pymupdf.open(os.path.join(ROOT, 'printables/pdf/sheets/technical-work-%s.pdf' % slug))[0]
    C = chars(page); Wd = words(page)
    code_re = re.compile(r'^%s\.(\d+)$' % re.escape(pre))
    cs = sorted([w for w in Wd if code_re.match(w['t'])], key=lambda w: int(code_re.match(w['t']).group(1)))
    src_top = min(w['y0'] for w in Wd if w['t'] == 'Requirements')
    hc = [c for c in C if 'Playfair' in c['f'] and 100 < c['y0'] < src_top]                     # heading characters (the frame title is above 100)
    two = any(abs(o['x0'] - cs[0]['x0']) > 200 for o in cs)
    mid = max(o['x0'] for o in cs) - 5 if two else 1e9                                          # the right column's left edge
    col = lambda x: 0 if x < mid else 1
    circ = [d['rect'] for d in page.get_drawings() if 7 < d['rect'].width < 11 and abs(d['rect'].width - d['rect'].height) < 1]
    expect = [it for sec in L['sections'] for it in sec['items']]
    got = []
    def base(w): return max(ch['b'] for ch in C if w['x0'] - .5 <= ch['x0'] <= w['x1'] and w['y0'] - 1 <= ch['b'] <= w['y1'] + 1)
    for c in cs: c['b'] = base(c)
    src_b = min(ch['b'] for ch in C if ch['b'] > src_top - 1) - 9
    for c in cs:
        k = col(c['x0'])
        stops = [o['b'] - 3 for o in cs if col(o['x0']) == k and o['b'] > c['b'] + 1] + [h['b'] - h['sz'] * .7 for h in hc if col(h['x0']) == k and h['b'] > c['b'] + 1] + [src_b]
        ny = min(stops)
        right = (min(o['x0'] for o in cs if col(o['x0']) == 1) - 4) if (two and k == 0) else page.rect.width
        row = [ch for ch in C if c['x1'] + 1 < ch['x0'] < right and c['b'] - 2 <= ch['b'] < ny and 'Playfair' not in ch['f']]
        got.append((c['t'], read(row)))
    n_bad = 0
    if len(got) != len(expect): print('ROWS', slug, len(got), 'expected', len(expect)); n_bad += 1
    for i, (it, (code, t)) in enumerate(zip(expect, got)):
        if code != '%s.%d' % (pre, i + 1) or nospace(t) != nospace(it.replace(' - ', '')): print('DIFF', slug, code, repr(t), '!=', repr(it)); n_bad += 1
    htxt = nospace(''.join(read([c for c in hc if col(c['x0']) == k]) for k in (0, 1)))
    for h in ['Technical exercises'] + [sec['title'] for sec in L['sections']]:
        hh = nospace(h).replace('i⁶₄', 'i64')
        if hh not in htxt.replace('i⁶₄', 'i64') and hh not in htxt.replace('i-v-i64', 'i64-v-i'):
            if not ('i64' in hh and nospace(h.replace('I⁶₄', 'I'))[:6] in htxt): print('HEAD', slug, repr(h), 'not in', htxt); n_bad += 1
    first = cs[0]['y0'] - 20                                                                          # above the first section heading
    ys = []
    for r in sorted(circ, key=lambda r: r.y0):
        if r.y0 < first and not any(abs(r.y0 - y) < 3 for y in ys): ys.append(r.y0)
    if len(ys) != len(L['exercises']): print('LINES', slug, len(ys), 'write-in lines; exercises', len(L['exercises'])); n_bad += 1
    print('2. %-12s rows %2d / %2d  write-in lines %d / %d  %s' % (slug, len(got), len(expect), len(ys), len(L['exercises']), 'OK' if not n_bad else 'DIFFER %d' % n_bad))
    differ += n_bad; rows_total += len(got)
print('2. numbered rows checked: %d, differ: %d' % (rows_total, differ)); bad += differ

# ---- 3. blank ----
t = texts('blank')['pdf']
leak = [w for w in [r'\b[p1-8]\.\d+\b', r'\b[a-g][♯♭#b]? (major|minor|harmonic|melodic|natural)\b', r'\boctaves?\b', r'\bcontrary\b', r'\bchromatic\b', r'\bcomprehensive\b', r'\bsyllabus\b'] if re.search(w, t)]
print('3. blank sheet exam content:', leak or 'none'); bad += len(leak)
print('ALL OK' if not bad else 'FAILED %d' % bad)
