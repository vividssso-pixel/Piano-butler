# Writes _workspace/print-list.md (January plan, Week 2): per level, the rooms in house order with their Handbook and
# Workbook pages (read from drills.src.html HB_ROOMS / HB_GRADE_FLOORS, the same numbers the rooms show), checked here
# against the whole PDFs: each Workbook page's header must name the room's chapter and its Handbook page.
import json, re, subprocess
h = open('drills.src.html').read()
def js(name):
    k = h.index('const ' + name + ' = ') + len('const ' + name + ' = '); return json.JSONDecoder().raw_decode(h[k:])[0]
R = {r['id']: r for r in js('HB_ROOMS')}; F = js('HB_GRADE_FLOORS')[:4]
BL = 'Claude outputs/Books - latest/'
H = BL + '1 Handbook/The Piano Butler Handbook (whole).pdf'; W = BL + '2 Workbook/The Piano Butler Workbook (whole).pdf'
def txt(f, p): return re.sub(r'\s+', '', subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), f, '-'], capture_output=True, text=True).stdout).upper()
def pages(s):
    a = [int(x) for x in re.findall(r'\d+', s or '')]; return list(range(a[0], a[-1] + 1)) if a else []
def rng(ps):   # [5,6,7,9,10] -> '5-7, 9-10'
    ps = sorted(set(ps)); out = []; i = 0
    while i < len(ps):
        j = i
        while j + 1 < len(ps) and ps[j + 1] == ps[j] + 1: j += 1
        out.append(str(ps[i]) if i == j else f'{ps[i]}-{ps[j]}'); i = j + 1
    return ', '.join(out)
# answers pages per Workbook part (the part's own 'ANSWERS' pages)
ANS = {}
for p in range(1, 145):
    t = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-layout', W, '-'], capture_output=True, text=True).stdout
    L = [re.sub(r'\s+', ' ', x).strip() for x in t.split('\n') if x.strip()]
    if len(L) > 1 and re.search(r'A ?N ?S ?W ?E ?R ?S', L[1].replace(' ', ' ')) and '·' in L[1]:
        part = re.sub(r'\s', '', L[1].split('·')[0]).upper(); ANS.setdefault(part, []).append(p)
PARTKEY = {'Pitch': 'PITCH', 'Before you play': 'PITCH', 'Rhythm': 'RHYTHM', 'Bars and time': 'BARSANDTIME', 'Expression': 'EXPRESSION',
           'Scales and keys': 'SCALESANDKEYS', 'Chords': 'CHORDSANDHARMONY', 'Shape and style': 'SHAPEANDSTYLE', 'Playing and listening': 'PLAYINGANDLISTENING'}
def wbpart(p):   # the Workbook part a page belongs to, from its running head
    t = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-layout', W, '-'], capture_output=True, text=True).stdout
    head = re.sub(r'\s', '', t.strip().split('\n')[0]).upper()
    for k, v in PARTKEY.items():
        if re.sub(r'\s', '', k).upper() in head: return k
    return '?'
problems = []; md = []; summary = []
for f in F:
    lv = f['en'][0]; hp, wp, parts = [], [], []
    md.append(f'## {lv}\n'); md.append('| # | Room | Handbook pp. | Workbook pp. |'); md.append('|---|---|---|---|')
    n = 0
    for id in f['ids']:
        r = R[id]
        if r.get('ear') or r.get('review') or id.startswith('hbr-ear') or id.startswith('hbr-review'): continue
        n += 1; a, b = pages(r['pages']), pages(r['wb'][1] if r.get('wb') else '')
        for p in b:   # the Workbook page must name this chapter and the room's first Handbook page
            t = txt(W, p); want = re.sub(r'\s', '', r['en']).upper()[:14]
            if want not in t or not any(f'HANDBOOKP.{x}' in t for x in a): problems.append(f'{lv} {r["en"]}: Workbook p. {p} header does not match')
        t = txt(H, a[0])
        if re.sub(r'[^A-Z]', '', r['en'].upper())[:12] not in re.sub(r'[^A-Z]', '', t): problems.append(f'{lv} {r["en"]}: Handbook p. {a[0]} is another chapter')
        hp += a; wp += b; parts.append(wbpart(b[0]))
        md.append(f'| {n} | {r["en"]} | {rng(a)} | {rng(b)} |')
    ans = sorted(set(p for k in dict.fromkeys(parts) for p in ANS.get(PARTKEY[k], [])))
    md.append(f'\n**Handbook pages:** {rng(hp)} ({len(set(hp))} pages)  ')
    md.append(f'**Workbook pages (student):** {rng(wp)} ({len(set(wp))} pages)  ')
    md.append(f'**Workbook answers (teacher):** {rng(ans)} ({len(ans)} pages; parts: {", ".join(dict.fromkeys(parts))}; each Answers page covers the whole part, so it also holds answers for chapters of later levels)\n')
    summary.append((lv, n, len(set(hp)), len(set(wp)), len(ans)))
open('/tmp/print-list-rooms.md', 'w').write('\n'.join(md))
open('/tmp/print-list-summary.json', 'w').write(json.dumps(summary))
print('\n'.join(md)); print('PROBLEMS', problems); print(summary); print(ANS)
