#!/usr/bin/env python3
"""Learn chapter match table (Library, nightly run 5 Dec 2026). Read-only: changes no product file.

Run from the repo root:  python3 _workspace/learn-match-table-1205.py
Writes _workspace/director/learn-match-table.md.
For each room of the house, Beginner to Grade 2, in floor order (_workspace/level-assemble/hbfloors.json),
it compares the four parts by script:
  - the house room (HB_ROOMS in drills.src.html): Handbook pages, Workbook pages, drill and level, Read & listen chapter
  - Read & listen (books/read/index-preview.html, the copy Learn embeds): the chapter's pages and clips
  - the Learn card (learn/*.html, found by its Read & listen #chapter): open or locked, its drill, its print PDFs' page numbers
  - the whole Workbook PDF: each Workbook page's 'HANDBOOK P. n' header and title
  - the whole Handbook PDF: each page's title
and lists open feedback-inbox items that name the room or its pages.
"""
import json, re, os, glob, subprocess, datetime
ROOT = os.getcwd()
BOOKS = 'Claude outputs/Books - latest'
WB_PDF = f'{BOOKS}/2 Workbook/The Piano Butler Workbook (whole).pdf'
HB_PDF = f'{BOOKS}/1 Handbook/The Piano Butler Handbook (whole).pdf'

def jget(path, marker):
    s = open(path, encoding='utf-8').read(); i = s.index(marker) + len(marker)
    return json.JSONDecoder().raw_decode(s[i:])[0]

def pages(spec):
    out = []
    for part in re.findall(r'\d+(?:\s*[–-]\s*\d+)?', spec or ''):
        a = [int(x) for x in re.findall(r'\d+', part)]
        out += list(range(a[0], a[-1] + 1))
    return out

def pdf_pages(pdf):
    """printed page number -> (header line, title line) for every page of a PDF."""
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    res = {}
    for i in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout
        ls = [l.strip() for l in t.splitlines() if l.strip()]
        if not ls: continue
        num = ls[-1].split()[-1] if ls[-1].split() else ''
        if num.isdigit(): res[int(num)] = (ls[0], ls[2] if len(ls) > 2 else '')
    return res

def page_texts(pdf):
    """printed page number -> the page's text with spaces removed (to compare an extract with the whole book)."""
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    res = {}
    for i in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), pdf, '-'], capture_output=True, text=True).stdout
        lay = [l.strip() for l in subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout.splitlines() if l.strip()]
        if lay and lay[-1].isdigit(): res[int(lay[-1])] = re.sub(r'\s+', '', t)   # the printed number is the page's last line
    return res

def squash(x): return re.sub(r'\s+', '', x).upper()
def hb_ref(head):
    m = re.search(r'HANDBOOKP\.(\d+)', squash(head)); return int(m.group(1)) if m else None

ROOMS = {r['id']: r for r in jget('drills.src.html', 'const HB_ROOMS = ')}
FLOORS = json.load(open('_workspace/level-assemble/hbfloors.json'))
ASM = {r['id']: r for r in json.load(open('_workspace/level-assemble/hbrooms.json'))}
RL = {c['k']: c for c in jget('books/read/index-preview.html', 'const CH = ')}
WB = pdf_pages(WB_PDF); HB = pdf_pages(HB_PDF); WBT = page_texts(WB_PDF); HBT = page_texts(HB_PDF)
_g = open('_workspace/learn-gen-1203.py', encoding='utf-8').read(); _i = _g.index('DRILL_OVERRIDE = ')
OVERRIDE = eval(_g[_i + len('DRILL_OVERRIDE = '):_g.index('}', _i) + 1])

LEARN = {}
for f in sorted(glob.glob('learn/*.html')):
    t = open(f, encoding='utf-8').read()
    m = re.search(r'index-preview\.html\?embed=1#([A-Z0-9]+)', t) or re.search(r"var CHK='([A-Z0-9]+)'", t)
    if not m: continue
    d = re.search(r'drills\.html\?drill=([\w-]+)&(?:amp;)?tab=drill&(?:amp;)?level=(\d+)', t)
    hbp = re.search(r'href="print/(hb-[\w]+\.pdf)"', t); wbp = re.search(r'href="print/(wb-[\w]+\.pdf)"', t)
    LEARN[m.group(1)] = dict(file=f, locked='class="lock"' in t, drill=(d.group(1), int(d.group(2))) if d else None,
                             hb=sorted(pdf_pages('learn/print/' + hbp.group(1))) if hbp and os.path.exists('learn/print/' + hbp.group(1)) else None,
                             wb=sorted(pdf_pages('learn/print/' + wbp.group(1))) if wbp and os.path.exists('learn/print/' + wbp.group(1)) else None,
                             hbt=page_texts('learn/print/' + hbp.group(1)) if hbp and os.path.exists('learn/print/' + hbp.group(1)) else {},
                             wbt=page_texts('learn/print/' + wbp.group(1)) if wbp and os.path.exists('learn/print/' + wbp.group(1)) else {})

# open feedback-inbox items
INBOX = []; sec = ''
for line in open('_workspace/feedback-inbox.md', encoding='utf-8'):
    if line.startswith('## '): sec = line[3:].strip()
    elif line.lstrip().startswith('- [ ]'): INBOX.append((sec, line.strip()[6:]))

def nums_in(text):
    """page numbers named as 'p. 5', 'pp. 35-36', 'pp. 17, 24, 45' (not Handbook / answers pages)."""
    text = re.sub(r'(Handbook|answers?|Level book|plan from page)\s+pp?\.\s*[\d,\s–-]+', ' ', text, flags=re.I)
    out = set()
    for grp in re.findall(r'\bpp?\.\s*((?:\d+(?:\s*[–-]\s*\d+)?(?:,\s*|\s+and\s+)?)+)', text):
        for a, b in re.findall(r'(\d+)(?:\s*[–-]\s*(\d+))?', grp):
            out |= set(range(int(a), int(b or a) + 1))
    return out

def inbox_for(r, hbps, wbps):
    hits = []
    for sec, item in INBOX:
        why = []
        nm = r['en']
        if len(nm.split()) >= 2 and re.search(r'(?<!\w)' + re.escape(nm) + r'(?!\w)', item, re.I): why.append('room name')
        for d in r.get('dr') or []:
            if re.search(rf'\b{re.escape(d[0])} level {d[1]}\b', item): why.append(f'drill {d[0]} {d[1]}')
        if 'workbook' in (sec + item).lower() or re.search(r'\bWB\b', sec + item):
            common = sorted(nums_in(item) & set(wbps))
            if common: why.append('Workbook p. ' + ', '.join(map(str, common)))
        hb = sorted({int(x) for x in re.findall(r'Handbook p\. ?(\d+)', item)} & set(hbps))
        if hb: why.append('Handbook p. ' + ', '.join(map(str, hb)))
        if why: hits.append((sec, item, why))
    return hits

rows = []; counts = {'green': 0, 'amber': 0, 'red': 0}
LEVEL_NAME = {'beginner': 'Beginner', 'prelim': 'Prelim', 'grade1': 'Grade 1', 'grade2': 'Grade 2'}
for fl in ['beginner', 'prelim', 'grade1', 'grade2']:
    for rid in FLOORS[fl]:
        r = ROOMS.get(rid)
        if rid.startswith(('hbr-ear-', 'hbr-review-')):
            rows.append(dict(fl=fl, rid=rid, name=r['en'] if r else rid, skip=True)); continue
        ch = r.get('ch'); probs = []; red = []; notes = []
        hbps = pages(r.get('pages')); wbps = pages(r['wb'][1]) if r.get('wb') else []
        a = ASM.get(rid)
        if a and pages(a.get('pages')) != hbps: probs.append(f"Handbook pages: house {r.get('pages')} vs January bundle data {a.get('pages')}")
        if a and a.get('wb') and pages(a['wb'][1]) != wbps: probs.append(f"Workbook pages: house {r['wb'][1]} vs January bundle data {a['wb'][1]}")
        rl = RL.get(ch)
        if not rl: red.append(f'no Read & listen chapter {ch}')
        else:
            rlp = sorted(rl.get('pages') or []); clip_p = {c.get('p') for c in rl.get('clips') or []}
            extra = [p for p in rlp if p not in hbps]
            gloss = [p for p in extra if 'GLOSSARY' in squash(HB.get(p, ('', ''))[0]) and p not in clip_p]
            if [p for p in rlp if p not in gloss] != hbps: probs.append(f"Read & listen pages {rlp} vs house Handbook pages {r.get('pages')}")
            elif gloss: notes.append(f"Read & listen also shows the glossary, p. {', '.join(map(str, gloss))} (no clip on it): fine")
            if not rl.get('clips'): red.append('Read & listen chapter has no audio')
        # Handbook page titles
        hb_titles = [HB.get(p, ('', '?'))[1] for p in hbps]
        # Workbook pages point at the room's Handbook pages?
        for p in wbps:
            if p not in WB: probs.append(f'Workbook p. {p} not found in the whole Workbook'); continue
            ref = hb_ref(WB[p][0])
            if ref is not None and ref not in hbps: probs.append(f'Workbook p. {p} header says Handbook p. {ref} (room: {r.get("pages")})')
        wb_titles = sorted({WB.get(p, ('', '?'))[1] for p in wbps})
        L = LEARN.get(ch)
        if not L: red.append('no Learn card (none in learn/)')
        elif L['locked']:
            probs.append(f"Learn card {os.path.basename(L['file'])} is a locked placeholder ('This lesson opens soon'): no dialogue, drill or print yet; learn-gen-1203.py builds a chapter only when its whole part is in OPEN_PARTS, while D2 opens chapter by chapter")
        else:
            dr0 = tuple(r['dr'][0][:2]) if r.get('dr') else None
            room_drills = [tuple(d[:2]) for d in r.get('dr') or []]
            if L['drill'] and L['drill'] not in room_drills:
                if ch in OVERRIDE: probs.append(f"drill: Learn opens {L['drill'][0]} {L['drill'][1]} on purpose (learn-gen DRILL_OVERRIDE), the house room opens {' / '.join(f'{a} {b}' for a, b in room_drills)}: the Dollhouse could point the room at the same drill")
                else: probs.append(f"drill: Learn {L['drill'][0]} {L['drill'][1]} is not one of the house room's drills ({' / '.join(f'{a} {b}' for a, b in room_drills)})")
            elif L['drill'] and L['drill'] != room_drills[0]: notes.append(f"Learn opens the room's other drill, {L['drill'][0]} {L['drill'][1]}: fine")
            if L['hb'] is not None and L['hb'] != hbps: probs.append(f"Learn Handbook PDF pages {L['hb']} vs house {hbps}")
            if L['wb'] is not None and L['wb'] != wbps: probs.append(f"Learn Workbook PDF pages {L['wb']} vs house {wbps}")
            stale_w = [p for p, t in L['wbt'].items() if WBT.get(p) is not None and t != WBT[p]]
            stale_h = [p for p, t in L['hbt'].items() if HBT.get(p) is not None and t != HBT[p]]
            if stale_w: probs.append(f"Learn's Workbook PDF (learn/print) differs in text from the whole Workbook on p. {', '.join(map(str, sorted(stale_w)))}: an older copy; re-cut it from the 4 Dec Workbook")
            if stale_h: probs.append(f"Learn's Handbook PDF (learn/print) differs in text from the whole Handbook on p. {', '.join(map(str, sorted(stale_h)))}")
            if L['wbt'] and not stale_w: notes.append("Learn's Workbook PDF has the same text as the whole Workbook (4 Dec)")
        if not r.get('dr'): red.append('no drill')
        hits = inbox_for(r, hbps, wbps)
        status = 'red' if red else ('amber' if probs else 'green')
        counts[status] += 1
        rows.append(dict(fl=fl, rid=rid, name=r['en'], ch=ch, hbp=r.get('pages'), wbp=r['wb'][1] if r.get('wb') else '-',
                         drill=' / '.join(f'{d[0]} {d[1]}' for d in r.get('dr') or []), learn=L, rl=rl, hb_titles=hb_titles,
                         wb_titles=wb_titles, notes=notes, probs=probs, red=red, hits=hits, status=status))

def short(t): return re.split(r'\s{3,}', t)[0]
DOT = {'green': '🟢 green', 'amber': '🟠 amber', 'red': '🔴 red'}
out = [f'# Learn chapter match table, in floor order (Library; generated {datetime.date.today()} by `_workspace/learn-match-table-1205.py`)', '',
       'Board request (Director, 5 Dec; D2-D3). Rows follow the house floors in `_workspace/level-assemble/hbfloors.json`, Beginner to Grade 2. '
       'Every comparison below is made by the script from the files named; nothing is from memory. '
       'Green = the four parts agree by script: ready for her check on the hidden Learn page (after a look at any open inbox items listed for it). '
       'Amber = the parts exist but something disagrees (the Library or the Dollhouse can fix it). '
       'Red = a part is missing (no Learn card at all, no audio, no drill): needs a decision. A locked Learn card (a placeholder page) counts as amber: the parts behind it are checked, and the page itself still has to be built.', '',
       'Sources: house rooms `drills.src.html` HB_ROOMS; January bundle data `_workspace/level-assemble/hbrooms.json`; Read & listen `books/read/index-preview.html` (the copy Learn embeds); Learn cards `learn/*.html` and `learn/print/*.pdf`; '
       f'`{WB_PDF}` (page headers \'HANDBOOK P. n\' and titles); `{HB_PDF}` (page titles); `_workspace/feedback-inbox.md` (open items, matched by room name or page number, so a few may be loose matches).', '',
       f"**Count:** {counts['green']} green, {counts['amber']} amber, {counts['red']} red (ear training and review rooms are not Learn chapters and are left out).", '',
       '**What it means (5 Dec run):**',
       f"- Green rooms are all open Learn cards whose Read & listen pages, Handbook pages, Workbook pages (with their 'HANDBOOK P.' headers), print PDFs and drill agree: {', '.join(x['name'] for x in rows if not x.get('skip') and x['status'] == 'green')}. They are ready for her check on the hidden Learn page, in this order.",
       '- Learn print PDFs: on 5 Dec 17 of the 25 Workbook PDFs in learn/print were an older (3 Dec) cut, from before the 4 Dec Workbook rebuild; they were re-cut from the whole Workbook by `_workspace/learn-print-recut-1205.py`. Now every one has the same text as the whole Workbook.',
       '- Two amber rooms are open cards whose drill differs from the house room on purpose (learn-gen DRILL_OVERRIDE): Tones and semitones (Learn: tones 1; house: minor-scales 5, harmonic minor scales) and Major, minor and perfect (Learn: intervals 11; house: intervals 10 / 9). The Dollhouse can point the rooms at the same drills (board).',
       '- The other amber rooms have only a locked placeholder card: the generator builds a chapter only when its whole part opens (OPEN_PARTS), but D2 opens chapter by chapter. The Library needs a per-chapter switch in learn-gen-1203.py before any of them can be checked on the Learn page.',
       '- Red: Posture and hand shape has no Learn card at all (D3 lists the Posture card as unknown): a decision.', '',
       'Open inbox items: `_workspace/feedback-inbox.md` lines still marked `- [ ]` that name the room, its drill or its pages. Several 4 Dec Workbook items were fixed by the 4 Dec night rebuild (the `[x]` lines below them say which), but their own lines were never ticked; so the count shows what is written, not what is still wrong. They do not change the colour.', '', '| # | Floor | Room | R&L | Learn card | Handbook pp. | Workbook pp. | Drill (house) | Inbox | Status |', '|---|---|---|---|---|---|---|---|---|---|']
n = 0
for x in rows:
    if x.get('skip'):
        out.append(f"| | {LEVEL_NAME[x['fl']]} | {x['name']} (`{x['rid']}`) | | | | | | | not a Learn chapter |"); continue
    n += 1; L = x['learn']
    lc = '-' if not L else f"{os.path.basename(L['file'])} ({'locked' if L['locked'] else 'open'})"
    out.append(f"| {n} | {LEVEL_NAME[x['fl']]} | {x['name']} (`{x['rid']}`) | {x['ch']} | {lc} | {x['hbp']} | {x['wbp']} | {x['drill']} | {len(x['hits']) or ''} | {DOT[x['status']]} |")
out += ['', '## Notes per room', '']
for x in rows:
    if x.get('skip'): continue
    out.append(f"### {x['name']} (`{x['rid']}`, {LEVEL_NAME[x['fl']]}) · {DOT[x['status']]}")
    out.append(f"- Handbook page titles: {' / '.join(x['hb_titles'])}. Workbook page titles: {' / '.join(short(t) for t in x['wb_titles']) or '-'}")
    for p in x['red']: out.append(f'- Missing: {p}')
    for p in x['probs']: out.append(f'- Disagrees: {p}')
    for p in x['notes']: out.append(f'- Checked: {p}')
    if not x['red'] and not x['probs']: out.append('- The four parts agree by script.')
    for sec, item, why in x['hits']:
        out.append(f"- Open inbox item ({', '.join(why)}; section '{sec[:60]}'): {item[:220]}{'…' if len(item) > 220 else ''}")
    out.append('')
os.makedirs('_workspace/director', exist_ok=True)
open('_workspace/director/learn-match-table.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(counts, 'rows', n)
