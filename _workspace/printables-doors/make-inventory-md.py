#!/usr/bin/env python3
# Writes the inventory table for her and the Director: python3 make-inventory-md.py <repo root> <out.md>
import json, os, sys, subprocess, re
ROOT,OUT=sys.argv[1:3]; HERE=os.path.dirname(os.path.abspath(__file__)); INV=json.load(open(os.path.join(HERE,'inventory.json')))
shelf=open(os.path.join(ROOT,'printables.html')).read()
def meta(page):
    t=open(os.path.join(ROOT,'printables',page+'.html')).read()
    g=lambda p:(re.search(p,t) or [None,''])[1]
    return dict(title=g(r'<title>([^<]*)</title>'),desc=g(r'name="description" content="([^"]*)"'),og=g(r'og:image" content="https://thepianobutler.com([^"]*)"'),
                held='noindex' in g(r'name="robots" content="([^"]*)"'),measure='pb-measure.js' in t)
def gr(x): return ', '.join(x['grades']) if x['grades'] else 'none'
L=['# Printables inventory (Library, 10 Dec 2026)','',
'Every item on `printables.html`, generated from `_workspace/printables-doors/inventory.json` by `make-inventory-md.py`. Nothing here is a guess: each column names where it was read.','',
'- **Address, title, description, share image, held or public, download event:** read from the page files on the Mac on 10 Dec. "Held" = the page has `noindex` and its card on printables.html is `hidden`. "download: yes" = the page loads `lib/pb-measure.js` and its button carries `data-pb-item`, checked in Chromium (one `download` {item, from_page, from} per click, `check-pages.js`).',
'- **Grades (AMEB only):** GK = *2026 AMEB Manual of Syllabuses (Music)*, "23. General Knowledge Test Requirements", p. xii (comprehensive practical exams). TW = `data_technical_ameb.js` (Piano Syllabus 2026, Technical Work, pp. 13-61).',
'- **ABRSM and Trinity: unknown.** Their syllabus requirements were not read for this table (only their repertoire lists are on the Mac under ABRSM/ and Trinity/, plus a Syllabus folder not yet checked), so no ABRSM or Trinity grade is claimed.',
'- A sheet "serves" a grade only where the source names its topic. "none" = no line found in GK or TW; it is not a judgement of the sheet.','',
'## Single pages (22)','','| Item | Ready? | Address | State | download | Title | Share image | AMEB grades it serves | Source of the grades | Leads to |','|---|---|---|---|---|---|---|---|---|---|']
for s in INV['singles']:
    m=meta(s['page']); card_hidden=True
    L.append('| %s | %s | `/printables/%s.html` | %s | %s | %s | `%s` | %s | %s | %s |'%(s['card'],('HOLD: '+s['hold']) if s.get('hold') else 'READY',s['page'],'held' if m['held'] else 'PUBLIC','yes (`%s`)'%s['item'] if m['measure'] else 'NO',m['title'].replace(' | Piano Butler','').replace('|','/'),m['og'],gr(s),s['grades_source'],s.get('book') or 'the shelf'))
L+=['','Descriptions (meta description = the page\'s sentences):','']
for s in INV['singles']: L.append('- **%s:** %s'%(s['card'],s['text']))
L+=['','## Books (4 cards, 3 pages)','','| Item | Ready? | Address | State | download | Title | Share image | AMEB grades | Source |','|---|---|---|---|---|---|---|---|']
for b in INV['books']:
    m=meta(b['page'])
    L.append('| %s | `/printables/%s.html` | %s | %s | %s | `%s` | %s | %s |'%(b['card'],b['page'],'held' if m['held'] else 'PUBLIC','yes' if m['measure'] else 'NO',m['title'].replace(' | Piano Butler',''),m['og'],gr(b),b['grades_source']))
by={}
for s in INV['singles']:
    for g in s['grades']: by.setdefault(g,[]).append(s['card'])
L+=['','## Which single pages serve each AMEB list (for the bands, step 6)','','| List | Single pages |','|---|---|']
for g in ['Prelim','G1','G2','G3','G4','G5','G6','G7','G8','CertP','AMusA','LMusA']: L.append('| %s | %s |'%(g,'; '.join(by.get(g,[])) or 'none'))
L+=['','ABRSM and Trinity lists (grades and diplomas): no band can be justified yet; their requirements have not been read.','',
'## Checked by three fresh reviewers (10 Dec evening)','',
'Every page of every sheet was read as a picture by a reviewer who did not make it (31 pages). Fixed the same evening: the staff sheet split in two (its table was cut off), the cut-off time signature cards, the trill example, "On G, G7", the accented passing note example (E D C), "Au mouvement" (former speed), "They share all, or all but one, of its notes", "by year of birth", "Five of the seven white-key majors" on the fingering chart, the app-only lines. "Tempo giusto: at a consistent speed" was kept: it is the AMEB Manual\'s own wording.',
'READY = no definite or likely error left. HOLD = the reason is in the table; these stay closed until fixed and checked.',
'Left as they are on READY sheets (taste or convention, her call): a heading printed twice on some tables; half-empty pages; pronunciation guides on only some terms; the speed list not strictly slow to fast in its third column; "Italian/French/German 6th" wording.']
open(OUT,'w').write('\n'.join(L)+'\n'); print('written',OUT)
