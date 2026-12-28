"""Rebuild the Check everything page: python3 _workspace/check-everything/hub.py (books from the shelf, open pages from sitemap.xml)"""
import os,glob,re,html,subprocess,time
from urllib.parse import quote
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Claude outputs'))
R='..'
B='Books - latest';B0='Beginner'
miss=[];n=[0]
tracked=set(subprocess.run(['git','ls-files','-z'],cwd='..',capture_output=True).stdout.decode().split('\0'))
def pages(p):
    try: return re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',p],capture_output=True,text=True).stdout).group(1)
    except: return '?'
def f(label,p,note=''):
    if not os.path.exists(p): miss.append(p); return ''
    n[0]+=1
    d=time.strftime('%-d %b',time.localtime(os.path.getmtime(p)))
    m=(pages(p)+' pp. · ' if p.endswith('.pdf') else '')+d+(' · '+note if note else '')
    return f'<li><a target="_blank" href="{quote(p)}">{html.escape(label)}</a><span>{m}</span></li>'
def w(label,u,note=''):
    path=u.split('?')[0].split('#')[0]
    t=path+'index.html' if path=='' or path.endswith('/') else path
    if t not in tracked: miss.append('WEB '+u); return ''
    n[0]+=1
    if not note: note='hidden' if 'noindex' in open('../'+t,errors='ignore').read(200000) else 'public'
    return f'<li><a target="_blank" href="https://thepianobutler.com/{html.escape(u)}">{html.escape(label)}</a><span>{note}</span></li>'
def sec(t,items,sub='',fold=False):
    ul='<ul>'+''.join(items)+'</ul>'
    if fold: ul=f'<details><summary>Show {len([i for i in items if i])} links</summary>{ul}</details>'
    return f'<section><h2>{t}</h2>'+(f'<p>{sub}</p>' if sub else '')+ul+'</section>'
def ti(p): return html.unescape(re.search(r'<title>([^<]*)',open(p,errors='ignore').read()).group(1)).split(' | ')[0]
o=[]
o.append(sec('Whole books',[f('Handbook',f'{B}/1 Handbook/The Piano Butler Handbook (whole).pdf'),f('Workbook',f'{B}/2 Workbook/The Piano Butler Workbook (whole).pdf'),f('Shelf: every chapter on its own',f'{B}/index.html')]))
o.append(sec('Lesson books',[f(n,f'{B}/5 Lesson books/{n}.pdf') for n in ('First Keys','Book 1','Book 2','Book 3')],'Answers are at the back of each book.'))
o.append(sec('Level books, all in one',[f(f'{l}, {k}',f'{B}/5 Level books/{l} (new, {23 if l==B0 else 24} Dec)/The Piano Butler - {l} - {k}.pdf') for l in ('Beginner','Prelim','Grade 1','Grade 2') for k in ('student','teacher')],'Handbook and Workbook pages together, room by room.'))
o.append(sec('January: placement test and start guide',[f(os.path.basename(p)[:-4].replace('January bundle - ',''),p) for p in sorted(glob.glob('Print - January/*.pdf'))]))
o.append(sec('Ear training',[w('Ear training home','ear-training/'),w('Grade 4 page','ear-training/grade-4/'),w('Listen and sing drills','drills.html?drill=listen-sing&site=1')]))
o.append(sec('Read and listen, and the app',[w('Read and listen: the Handbook read aloud','books/read/'),w('Dollhouse, teacher view','drills.html?teacher=1'),w('Dollhouse, student view','drills.html'),w('Scale finder','drills.html?tool=scale-finder'),w('Metronome','drills.html?tool=metronome'),w('Sight-reading generator','sight-reading.html'),w('Music Box, listen','musicbox.html'),w('Music Lab','music-lab.html')]))
names=dict(p='Pitch',t='Rhythm and time',b='Bars and repeats',e='Expression',s='Scales and keys',h='Chords',m='Harmony in music',f='Shape and style',l='Playing and listening',g='Going further')
L=[w('Learn: the front page','learn/')]
for k in 'ptbeshmflg':
    ps=[p for p in glob.glob(f'../learn/{k}[0-9]*.html') if re.fullmatch(k+r'\d+\.html',os.path.basename(p))]
    for p in sorted(ps,key=lambda x:int(re.findall(r'(\d+)\.html',x)[0])):
        num=re.findall(r"[a-z](\d+)[.]html",p)[0]
        L.append(w(f'{names[k]} {num}: {ti(p)}','learn/'+os.path.basename(p)))
o.append(sec('Learn chapters',L[:1])); o[-1]=o[-1].replace('</section>',f'<details><summary>All {len(L)-1} chapters</summary><ul>{"".join(L[1:])}</ul></details></section>')
A=[w('All pieces on one page','analysis/')]
for p in sorted(glob.glob('../analysis/*.html')):
    b=os.path.basename(p)
    if b=='index.html' or 'preview' in b: continue
    A.append(w(ti(p),'analysis/'+b))
o.append(sec('Pieces: analysis and practice',A))
N=[]
for i in range(1,9):
    g=glob.glob(f'{B}/6 Note Writer/Book {i} (new)/Note Writer Book {i} (letters).pdf')
    N.append(f(f'Note Writer Book {i}',g[0] if g else f'NW{i}'))
N+=[f(f'Rhythm Writer Book {i}',f'{B}/6 Note Writer/Rhythm Writer Book {i} (whole).pdf') for i in(1,2,3)]
o.append(sec('Note Writer and Rhythm Writer',N))
W=f'{B}/Whole books (later)'
o.append(sec('Scales, chords and Music Box',[f('Scales',W+'/scales.pdf'),f('Scales: major',W+'/scales-major.pdf'),f('Scales: minor',W+'/scales-minor.pdf'),f('Chords',W+'/chords.pdf')]+[f(f'Music Box {i}',f'{W}/music-box-{i}-draft.pdf','draft') for i in range(1,6)]))
o.append(sec('Practice diary and games',[f('Practice Diary',f'{B}/7 Practice diary/practice-diary.pdf'),f('Year Diary',f'{B}/7 Practice diary/Year Diary (A4).pdf'),f('My Practice Diary, mini A5',f'{B}/My Practice Diary (mini, A5).pdf'),f('Pitch games',f'{B}/3 Activities and games/pitch-games.pdf'),f('Rhythm activities and games',f'{B}/3 Activities and games/rhythm-activities-games.pdf')]))
o.append(sec('Site pages',[w('Home','' ),w('Learn and Practise','practise.html'),w('Books and Sheets','printables.html'),w('Home page idea','home-preview.html'),w('About','about.html'),w('Buy page, Note Writer Book 1','buy/note-writer-1.html'),w('Teacher dashboard','teacher-dashboard.html','sign-in')]))

# everything open on the site, straight from sitemap.xml
loc=[u for u in re.findall(r'<loc>https://thepianobutler.com/([^<]*)',open('../sitemap.xml').read())]
def live(us): return [w((ti('../'+(u or 'index.html')) or u),u,'public') for u in us]
key=[u for u in loc if re.match(r'printables/scale-.*(major|minor)\.html',u)]
tw=[u for u in loc if 'technical-work' in u]; sh=[u for u in loc if u.startswith('printables/') and u not in key+tw]
li=[u for u in loc if '/piano-repertoire' in u]; rest=[u for u in loc if u not in key+tw+sh+li]
def fold(t,us): return f'<details><summary>{t} ({len(us)})</summary><ul>{"".join(live(us))}</ul></details>'
assert len(key+tw+sh+li+rest)==len(loc)
top=f'<section><h2>On the site now: {len(loc)} pages</h2><p>You said open, and visitors and Google can see them.</p>'+fold('Main pages',rest)+fold('Repertoire lists',li)+fold('Free sheets, Scales book and Practice Diary',sh)+fold('Technical work checklists',tw)+fold('One page per key: scales',key)+'</section>'
hid='<section><h2>Built, waiting for your yes</h2><p>Online but hidden: not linked, not in Google.</p><ul>'+''.join([w('Learn: 73 chapters (25 meant to open first)','learn/'),w('Ear training','ear-training/'),w('Read and listen','books/read/'),w('Pieces: analysis and practice','analysis/'),w('Dollhouse','drills.html'),w('About page','about.html'),w('Home page idea','home-preview.html'),w('Buy page, Note Writer (test payments)','buy/note-writer-1.html')])+'</ul></section>'
o=[top,hid]+[x.replace('<h2>Whole books','<h2>Books on your Mac: Handbook and Workbook') for x in o]
css='body{font:17px/1.45 -apple-system,"Helvetica Neue",Arial,sans-serif;color:#26296b;background:#fff;max-width:820px;margin:0 auto;padding:32px 20px 80px}h1{font-size:30px;margin:0 0 4px}h2{font-size:20px;margin:34px 0 6px;border-bottom:1px solid #26296b;padding-bottom:4px}p{margin:6px 0}ul{list-style:none;margin:0;padding:0}li{display:flex;justify-content:space-between;gap:16px;padding:9px 0;border-bottom:1px solid #26296b22}a{color:#26296b;font-weight:600}a:visited{color:#8a8bb0}li span{white-space:nowrap;font-size:14px;color:#55587f}summary{cursor:pointer;padding:10px 0;font-weight:600}.warn{color:#b83c1b;font-weight:600}'
open('Check everything.html','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Check everything | Piano Butler</title><style>{css}</style></head><body><h1>Check everything</h1><p>Updated {time.strftime("%-d %B %Y, %H:%M")}. A link you have opened turns pale. "Hidden" pages are online but not linked or in search.</p>{"".join(o)}</body></html>')
print(n[0],'links; missing:',miss)
