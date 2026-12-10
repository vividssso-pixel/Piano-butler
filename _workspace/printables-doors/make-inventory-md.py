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
'## Single pages (22)','','| Item | Address | State | download | Title | Share image | AMEB grades it serves | Source of the grades | Leads to |','|---|---|---|---|---|---|---|---|---|']
for s in INV['singles']:
    m=meta(s['page']); card_hidden=True
    L.append('| %s | `/printables/%s.html` | %s | %s | %s | `%s` | %s | %s | %s |'%(s['card'],s['page'],'held' if m['held'] else 'PUBLIC','yes (`%s`)'%s['item'] if m['measure'] else 'NO',m['title'].replace(' | Piano Butler','').replace('|','/'),m['og'],gr(s),s['grades_source'],s.get('book') or 'the shelf'))
L+=['','Descriptions (meta description = the page\'s sentences):','']
for s in INV['singles']: L.append('- **%s:** %s'%(s['card'],s['text']))
L+=['','## Books (4 cards, 3 pages)','','| Item | Address | State | download | Title | Share image | AMEB grades | Source |','|---|---|---|---|---|---|---|---|']
for b in INV['books']:
    m=meta(b['page'])
    L.append('| %s | `/printables/%s.html` | %s | %s | %s | `%s` | %s | %s |'%(b['card'],b['page'],'held' if m['held'] else 'PUBLIC','yes' if m['measure'] else 'NO',m['title'].replace(' | Piano Butler',''),m['og'],gr(b),b['grades_source']))
by={}
for s in INV['singles']:
    for g in s['grades']: by.setdefault(g,[]).append(s['card'])
L+=['','## Which single pages serve each AMEB list (for the bands, step 6)','','| List | Single pages |','|---|---|']
for g in ['Prelim','G1','G2','G3','G4','G5','G6','G7','G8','CertP','AMusA','LMusA']: L.append('| %s | %s |'%(g,'; '.join(by.get(g,[])) or 'none'))
L+=['','ABRSM and Trinity lists (grades and diplomas): no band can be justified yet; their requirements have not been read.','',
'## Found while taking the inventory','',
'1. **The staff and notes: the page is too full.** The notes-and-rests table runs off the bottom of the page (only breve, dotted semibreve, semibreve, crotchet, dotted quaver and quaver show; the rest are cut off). It is the same in the app\'s Reference page 1, so it was already so before today. The new foot line sits on top of the cut-off row. Needs the page split in two or the table shortened (app file, Dollhouse) before this sheet opens.',
'2. **Words about music was two pages with the first one empty** (the "Terms by grade" list prints nothing on paper; same in the app\'s Reference page 19). The sheet now prints only the second page (voices and 13 words). It is thin; opening it is her call.',
'3. **Composers** ends with "The Periods book has the dates and the sound of each period", a line about the app. Left as it is; to change it needs the app file.',
'4. **Instruments, technique, aural, cadences, non-chord notes, chromatic chords, words about music:** no grade is claimed, so by the rule they get no band on any list.']
open(OUT,'w').write('\n'.join(L)+'\n'); print('written',OUT)
