# Learn hub + one page per chapter, from the Read & listen chapter list (her 3 Dec: put them all up; parts 1-3 open, the rest "coming soon")
import json, re, os, html
SRC = '/tmp/claude-0/pv/books/read/index.html'; OUT = '/tmp/claude-0/pv/learn-preview/'
s = open(SRC).read(); CH, _ = json.JSONDecoder().raw_decode(s[s.index('const CH = ') + 11:])
LINES = json.load(open('/tmp/claude-0/brand/lines.json'))
PIC = {'P1':'P-keys','P2':'P-midc','P3':'P-clefs','P4':'P-ladder','P6':'P-ledger','P7':'P-semi','P8':'P-guest','P9':'P-int',
 'T5':'R-pulse','T1':'R-notes','T2':'R-rests','T3':'R-dots','T4':'R-ties','T11':'R-trip','T12':'R-off',
 'B1':'R-bars','T6':'R-tsig','T7':'R-comp','T8':'R-irr','T9':'R-beams','T10':'R-up','B2':'R-rep','B3':'R-road',
 'E1':'E1-k1','E2':'E2-c','E3':'E3-l','E4':'E4-p','E5':'E5-all','E6':'E6-rit','E7':'E7-0','E8':'E8-on','E9':'E9-t','E10':'E10-acc',
 'S1':'S-major','S2':'S-minor','S3':'S-keysig','S4':'S-rel','S6':'S-circle','H1':'H-triad','H2':'H-kinds','H4':'H-primary','H5':'H-inv','H6':'H-seventh',
 'M3':'M-cadence','M6':'M-prog','M7':'M-blues','F2':'F-qa','F3':'F-seq','F4':'F-texture','F6':'F-form',
 'L1':'L-fingers','L2':'L-practise','L3':'L-sight','L5':'L-ears','L6':'L-nerves','G1':'G-nonchord'}
HEAD_LINES = {'P1':'Find any C in two seconds','P2':'Middle C: your home on the piano','P3':'Treble or bass? Tell at a glance','P4':'Match any note on the page to its key','P5':'Read notes fast, by steps and skips','P6':'Read the notes that climb off the staff','P7':'The smallest step on the piano','P8':'Sharps, flats and naturals, made simple','P9':'How far apart are two notes?','P10':'Major, minor or perfect?',
 'T5':'Keep a steady beat, like a heartbeat','T1':'Know how long every note lasts','T2':'Count the silences too','T3':'What the little dot adds','T4':'Join two notes into one long sound','T11':'Fit three notes into one beat','T12':'Play off the beat',
 'B1':'Where every bar begins','T6':'Read a time signature like a train ticket','T7':'Feel two big beats in six-eight','T8':'Count in fives and sevens','T9':'See the beat in the beams','T10':'Start a tune before beat one','B2':'Follow the repeats without getting lost','B3':'Read D.C. and Coda like a map'}
QUIP = {'P1':('The Butler','Counting keys is for people with no imagination.'),
 'P2':('The Butler','Eight Cs on the piano. Only one of them gets to be home. The others visit.'),
 'P3':('Clara','My piece looks like a ladder fell over with lots of blobs on it.'),
 'P4':('The Butler','The staff is a ladder beside the keyboard. Please do not climb either.'),
 'P5':('The King','The dragons keep eating the cows’ grass.'),
 'P6':('Clara','A ladder that only appears when you need it? I want one for the biscuit tin.'),
 'P7':('Clara','Lily. She’s Mia’s best friend, so she’s my friend too. Mostly.'),
 'P8':('Clara','So E sharp is really F wearing a disguise.'),
 'P9':('The Butler','Here is a riddle, Clara. Monday to Wednesday: how many days?'),
 'P10':('The Queen','Perfect, like me. (The King: “Ahem.”)'),
 'T5':('Clara','It’s beating. Steady, steady. Oh good, I’m alive.'),
 'T1':('Clara','Four whole beats. I nearly fell asleep.'),
 'T2':('Clara','Who leaves pizza on the plate?'),
 'T3':('Clara','A dot that makes things longer? I want one at the end of playtime.'),
 'T4':('Clara','It forgot to play the second one!'),
 'T11':('The Butler','Same pie. Only the slices change.'),
 'T12':('Clara','It slowed down, then ran to catch the bus.'),
 'B1':('The Butler','Long notes are still on the clock, Clara.'),
 'T6':('Clara','A code! Like spies. (The Stationmaster: “Like railway codes, miss.”)'),
 'T7':('The King','Skipping. In the orchard. At her age.'),
 'T8':('The King','Nobody sees the King dance in five.'),
 'T9':('Clara','Why are some quavers joined together? Are they friends?'),
 'T10':('Clara','Anacrusis? That sounds like a dinosaur.'),
 'B2':('Clara','So the composer saves ink.'),
 'B3':('Clara','Dad drives round the roundabout twice when he misses the turning.')}
NEW_QUIP = {'P2', 'P4', 'T3'}
exec(open('/tmp/claude-0/gen/dialog.py').read())  # DIALOG (key dialogue per chapter)   # written for the page; not in the audio
# Learn-only drill choices where the book's own next step asks for things not taught yet (4 Dec):
#  P7 Tones and semitones: the book sends you to 'minor-scales' level 5 (harmonic minor scales, with sharps and flats, before
#  chapter 8 and long before scales). The 'tones' drill, level 1, asks exactly this chapter's question on a plain keyboard.
#  P10 Major, minor and perfect: intervals level 9 asks about the tonic in major keys (Part V). The Dollhouse made level 11,
#  'Count the keys: major, minor or perfect?', for exactly this chapter (board request, 5 Dec, commit 70480b8).
DRILL_OVERRIDE = {'P7': ['tones', 'Tone or semitone?', 1],
                  'P10': ['intervals', 'Count the keys: major, minor or perfect?', 11]}
OPEN_PARTS = {'Pitch', 'Rhythm', 'Bars and time'}
# Per-chapter switch (nightly run, 7 Dec; board request from the Learn match table): D2 opens Learn chapter by chapter after her
# check, so one chapter can open while the rest of its part stays a locked card. Put its key here (e.g. 'S1').
# A chapter opened here needs, before the run: a DIALOG entry (learn-dialog-*.py; the run stops without one, since a page
# without a dialogue is not treated as open by the hold/canonical step below or by learn-go-public), ideally a HEAD_LINES line,
# its print PDFs learn/print/hb-<k>.pdf and wb-<k>.pdf (learn-print-recut-1205.py), and its <url> in
# learn-sitemap-block-1204.xml before it goes public. The run warns about each one it cannot find.
OPEN_CHAPTERS = set()
chs = []
for c in CH:
    if not c['part'].startswith('Part') or c['t'] == 'Part opener': continue
    part = c['part'].split('·', 1)[1].strip(); roman = c['part'].split('·')[0].replace('Part', '').strip()
    num = re.match(r'(\d+)', c['t']).group(1); title = re.sub(r'^\d+ · ', '', c['t'])
    dr = (c.get('nx', {}).get('dr') or [None])[0]
    dr = DRILL_OVERRIDE.get(c['k'], dr)
    chs.append(dict(k=c['k'], part=part, roman=roman, num=num, title=title, page=c['pages'][0], dr=dr, open=part in OPEN_PARTS or c['k'] in OPEN_CHAPTERS))
_keys = {c['k'] for c in chs}
assert OPEN_CHAPTERS <= _keys, f'OPEN_CHAPTERS: no such chapter {sorted(OPEN_CHAPTERS - _keys)}'
for _k in sorted(OPEN_CHAPTERS):
    assert _k in DIALOG, f'OPEN_CHAPTERS {_k}: no DIALOG entry (learn-dialog-*.py); not built as an open page'
    if _k not in HEAD_LINES: print(f'warning: OPEN_CHAPTERS {_k}: no HEAD_LINES line; the title is used as the headline')
for i, c in enumerate(chs):
    c['prev'] = chs[i - 1] if i else None; c['next'] = chs[i + 1] if i + 1 < len(chs) else None
post = open(OUT + 'post-p1.html').read()
HEAD = post[:post.index('<main>')]
STYLE_EXTRA = '<style>.dlg{margin:4px 0 22px;padding:14px 18px;border-left:3px solid var(--coral);background:#fff;border-radius:0 12px 12px 0}.dlg p{margin:0;font-size:17px;line-height:1.5}.dlg p+p{margin-top:10px}.dlg p span{display:block;font-family:Inter,system-ui,sans-serif;font-style:normal;font-weight:700;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:2px}.dlg .c{font-family:PF;font-style:italic;font-weight:700;color:var(--coral);font-size:18px;line-height:1.35}.dlg .b{color:#26296b}.dlg .b b{font-weight:700}@media(max-width:520px){.dlg p{font-size:16.5px}.dlg{padding:12px 14px}}.hd{display:flex;gap:18px;align-items:flex-start}.hdt{flex:1;min-width:0}.hdt h1{margin-top:4px}.mini{flex:none;position:relative;display:block;width:78px;aspect-ratio:5/7;margin-top:4px;border-radius:8px;background:#fffdf8;border:1px solid #d9d5c7;box-shadow:0 1px 2px rgba(38,41,107,.1),0 5px 12px rgba(38,41,107,.1);color:var(--k);text-decoration:none;transform:rotate(-4deg)}.mini:before{content:"";position:absolute;inset:5px;border:1px solid var(--k);border-radius:5px;opacity:.8}.mini .ix{position:absolute;left:7px;top:6px;display:flex;flex-direction:column;align-items:center;line-height:1;background:#fffdf8;padding:1px}.mini .ix b{font-family:PF;font-size:12px;font-variant-numeric:lining-nums}.mini .ix i{font-style:normal;font-size:9px}.mini .big{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;font-family:PF;font-weight:700;font-size:44px;line-height:1;font-variant-numeric:lining-nums}@media(max-width:520px){.mini{width:58px}.mini .big{font-size:32px}.hd{gap:12px}}.prt{display:flex;gap:10px;flex-wrap:wrap}.prt a{flex:1 1 140px;display:block;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:#fff;text-decoration:none;color:inherit}.prt b{display:block;font-size:17px}.prt span{display:block;margin-top:2px;font-size:13px;line-height:1.4;color:var(--soft)}.next a{color:inherit}</style><style>.quip{font-family:PF;font-style:italic;font-weight:700;color:var(--coral);font-size:19px;line-height:1.35;margin:0 0 16px}.quip span{display:block;font-family:Inter,system-ui,sans-serif;font-style:normal;font-weight:700;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-top:4px}.lock{display:block;background:#f3f2f8;border-radius:12px;padding:14px 16px;margin:20px 0;color:var(--navy);font-weight:600}.media{width:100%;border-radius:14px;display:block;background:#fff;border:1px solid var(--line)}.pn{display:flex;justify-content:space-between;gap:10px;margin-top:22px;font-size:15px}.pn a{color:var(--navy)}</style>'
OV = post[post.index('<script>') + 8:post.index("document.getElementById('try')")]
def fixnav(x):
    x = x.replace('<a href="#">Find pieces</a>', '<a href="/">Find pieces</a>').replace('<a href="#">Practise</a>', '<a href="/practise.html">Practise</a>').replace('<a href="#">Print</a>', '<a href="/printables.html">Print</a>')   # her 9 Dec site map: Practise is its own small page; Print is the curated list (the old games list is printables-games.html, held since her 17 Nov)
    return x.replace('<div class="logo">', '<a class="logo" href="/" style="text-decoration:none;color:inherit">', 1).replace('Piano Butler</div>', 'Piano Butler</a>', 1) if '<div class="logo">' in x else x
GA = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){try{gtag('event',n,p||{})}catch(e){}}</script>"""
BOLD = lambda x: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x)
FRAME_JS = """
addEventListener('message',e=>{const d=e.data||{};const f=document.getElementById('rl');if(d.pb==='read-h'&&f){const o=f.getBoundingClientRect().height,n=Math.max(500,d.h+2);if(n>o+2||n<o-40)f.style.height=n+'px';}if(d.pb==='read-play')pbEv('chapter_play',{chapter:CHK});if(d.pb==='read-done'){pbEv('chapter_done',{chapter:CHK});try{const K='pb_learn_done_v1',m=JSON.parse(localStorage.getItem(K)||'{}');m[CHK]=m[CHK]||Date.now();localStorage.setItem(K,JSON.stringify(m))}catch(e){}document.getElementById('chk').scrollIntoView({behavior:'smooth',block:'start'});}});
(function(){const f=document.getElementById('dr');if(!f)return;
const tidy=()=>{let doc;try{doc=f.contentDocument}catch(e){return}if(!doc||!doc.body)return;
 const cards=[...doc.querySelectorAll('.pb-main .card')];
 const card=cards.find(c=>/Question\\s*\\d+\\s*\\/\\s*\\d+/.test(c.textContent))||cards.find(c=>/correct|Well done|Again|score/i.test(c.textContent));
 if(!card)return;const main=card.closest('.pb-main');const tx=card.textContent;if(/Finished/.test(tx)){if(!f._sent){f._sent=1;const m=tx.match(/(\\d+)\\s*\\/\\s*10/);pbEv('drill_done',{chapter:CHK,score:m?+m[1]:-1})}}else if(/Question\\s*1\\s*\\//.test(tx))f._sent=0;
 [...main.querySelectorAll('[data-pbh]')].forEach(x=>{if(x.contains(card)){x.style.display='';x.removeAttribute('data-pbh')}});
 let n=card;while(n&&n!==main&&n.parentElement){[...n.parentElement.children].forEach(x=>{if(x!==n&&!x.contains(card)){x.style.display='none';x.setAttribute('data-pbh','1')}});n=n.parentElement;}
 let m=main;while(m&&m!==doc.body&&m.parentElement){[...m.parentElement.children].forEach(x=>{if(x!==m&&x.tagName!=='SCRIPT')x.style.display='none'});m=m.parentElement;}
 main.style.padding='8px';
 const h=card.getBoundingClientRect().bottom+(doc.defaultView.scrollY||0)+16;if(h>200)f.style.height=Math.round(h)+'px';};
let mo=null;const hook=()=>{try{const b=f.contentDocument&&f.contentDocument.body;if(b&&b!==mo){mo=b;new MutationObserver(tidy).observe(b,{childList:true,subtree:true})}}catch(e){}tidy()};f.addEventListener('load',hook);setInterval(hook,700);})();
"""
def media(c):
    if c['k'] == 'P1': return '<video class="media" src="sample-P-keys.mp4" poster="poster.jpg" controls playsinline></video>'
    p = PIC.get(c['k'])
    if p: return f'<img class="media" src="../books/pictures/{p}.webp" alt="{html.escape(c["title"])}, a moving picture">'
    return f'<img class="media" src="../books/read/pages/p{c["page"]:03d}.webp" alt="Handbook page: {html.escape(c["title"])}">'
def thumb(c):
    p = PIC.get(c['k'])
    return f'../books/pictures/{p}.webp' if p else f'../books/read/pages/p{c["page"]:03d}.webp'
def lead(c):
    p = PIC.get(c['k'])
    if p and p in LINES: return LINES[p][0] + ' ' + LINES[p][1]
    return ''
def drill_url(c):
    d = c['dr']
    if not d: return None
    return f"../drills.html?drill={d[0]}&tab=drill" + (f"&level={d[2]}" if d[2] else '') + (f"&{d[3]}" if len(d) > 3 and d[3] else '')
def clean(t): return re.sub(r'\s*\((?:Grades?|Grade)[^)]*\)', '', t)
for c in chs:
    t = html.escape(c['title']); kick = f'Learn · {c["part"]} · {c["num"]} · {t}'
    hl = html.escape(HEAD_LINES.get(c['k'], c['title'])) if c['open'] else t
    if c['open']:
        su, ink = {'Pitch':('&#9839;','#26296b'),'Rhythm':('&#9833;','#d9482b'),'Bars and time':('&#9835;','#26296b')}.get(c['part'], ('&#9835;','#26296b'))
        body = (f'<div class="hd"><a class="mini" href="index.html" title="All lessons" style="--k:{ink}"><span class="ix"><b>{c["num"]}</b><i>{su}</i></span><span class="big">{c["num"]}</span></a>'
                f'<div class="hdt"><div class="kick">{kick}</div><h1>{hl}</h1></div></div>')
    else:
        body = f'<div class="kick">{kick}</div><h1>{hl}</h1>'
    if lead(c) and not c['open']: body += f'<p class="lead">{html.escape(lead(c))}</p>'   # open chapters: the dialogue says it (her 3 Dec, A)
    if c['open'] and c['k'] in DIALOG:
        body += '<div class="dlg">' + ''.join(f'<p class="{"b" if w == "The Butler" else "c"}"><span>{w}</span>“{BOLD(html.escape(tq))}”</p>' for w, tq in DIALOG[c['k']]) + '</div>'
    if not c['open']: body += media(c)   # open chapters: the book page below is the picture (her 3 Dec)
    if c['open']:
        u = drill_url(c)
        body += ('<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Listen to the chapter</h2>'
                 '<p style="margin:0 0 10px;color:var(--soft);font-size:15px">The Butler and Clara, a few minutes. Press play.</p>'
                 f'<iframe id="rl" src="../books/read/index-preview.html?embed=1#{c["k"]}" title="Read and listen: {t}" style="width:100%;height:900px;border:1px solid var(--line);border-radius:14px;background:#fff"></iframe>')
        if u: body += ('<h2 id="chk" style="font-family:PF;font-size:24px;margin:28px 0 6px">✓ Check it</h2>'
                       '<p style="margin:0 0 10px;color:var(--soft);font-size:15px">Ten quick questions. Right here, no new page.</p>'
                       f'<iframe id="dr" src="{u}" title="Check it" loading="lazy" style="width:100%;height:620px;border:1px solid var(--line);border-radius:14px;background:#fbfaf6"></iframe>')
        kk = c['k'].lower()
        body += ('<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Print it</h2>'
                 '<p style="margin:0 0 10px;color:var(--soft);font-size:15px">For the piano lid, the fridge or the car. Pencils welcome. Crayons, if you must.</p>'
                 '<div class="prt">'
                 f'<a href="print/hb-{kk}.pdf" target="_blank" rel="noopener"><b>Read it</b><span>Handbook pages · PDF</span></a>'
                 f'<a href="print/wb-{kk}.pdf" target="_blank" rel="noopener"><b>Write it</b><span>Workbook pages · PDF</span></a></div>')
    else:
        body += '<div class="lock">This lesson opens soon. Start with <a href="index.html">the open lessons</a>.</div>'
    body += '<p class="note">For parents: no need to read music. Your child can listen and try this alone, five minutes a day.</p>'
    pv = f'<a href="{c["prev"]["k"].lower()}.html">‹ {html.escape(c["prev"]["title"])}</a>' if c['prev'] else '<span></span>'
    nx = f'<a href="{c["next"]["k"].lower()}.html">{html.escape(c["next"]["title"])} ›</a>' if c['next'] else '<span></span>'
    body += f'<div class="pn">{pv}{nx}</div><p class="next"><a href="index.html">All lessons</a></p>'
    js = f"var CHK='{c['k']}';" + OV
    if c['open'] and drill_url(c):
        js += FRAME_JS
    if c['open']:
        js += "document.querySelectorAll('.prt a').forEach(function(a){a.addEventListener('click',function(){pbEv('print_click',{chapter:CHK,book:/hb-/.test(a.href)?'handbook':'workbook'})})});"
    md = f'<meta name="description" content="{html.escape(lead(c) or c["title"], quote=True)}">'
    md += f'<meta property="og:title" content="{hl} | Piano Butler"><meta property="og:description" content="{html.escape(lead(c) or c["title"], quote=True)}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler"><meta property="og:image" content="https://thepianobutler.com/learn/og-learn.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
    page = HEAD.replace('</head>', md + GA + STYLE_EXTRA + '</head>').replace('<title>Find any C on the piano in two seconds | Piano Butler</title>', f'<title>{hl} | Piano Butler</title>')
    page += f'<main>{body}</main><script>{js}</script></body></html>'
    open(OUT + c['k'].lower() + '.html', 'w').write(fixnav(page))
# hub
hub = open(OUT + 'index.html').read()
hhead = hub[:hub.index('<main')]
hhead = re.sub(r'<style>(?:(?!</style>).)*?\.(?:part|ls|pin|pins)\{(?:(?!</style>).)*</style>', '', hhead, flags=re.S)  # drop hub styles from earlier runs
parts = []
for c in chs:
    if not parts or parts[-1][0] != c['part']: parts.append((c['part'], c['roman'], []))
    parts[-1][2].append(c)
TILE_NAME = {'Texture: monophonic, homophonic, polyphonic':'Texture', 'Non-chord notes: passing, auxiliary, appoggiatura, suspension, anticipation':'Non-chord notes'}
SUIT = {'Pitch':('&#9839;','#26296b'), 'Rhythm':('&#9833;','#d9482b'), 'Bars and time':('&#9835;','#26296b')}
g = ''
for name, roman, cs in parts:
    op = any(c['open'] for c in cs)   # a part with one chapter opened on its own (OPEN_CHAPTERS) loses its 'opens soon' label
    g += f'<h2 class="part">Part {roman} · {name}' + ('' if op else ' <span class="soon">opens soon</span>') + '</h2><div class="deck">'
    su, ink = SUIT.get(name, ('&#9835;', '#26296b'))
    for c in cs:
        nm = html.escape(TILE_NAME.get(c["title"], c["title"]))
        if c['open']:
            ix = f'<b>{c["num"]}</b><i>{su}</i>'
            dr = c['dr'] or [None, None, None]
            g += (f'<a class="card" href="{c["k"].lower()}.html" data-k="{c["k"]}" data-dr="{dr[0] or ""}" data-lv="{dr[2] or ""}" style="--k:{ink}"><span class="ix">{ix}</span>'
                  f'<span class="big">{c["num"]}</span><span class="nm">{nm}</span><span class="ix r">{ix}</span></a>')
        else:
            g += f'<a class="card back" href="{c["k"].lower()}.html"><span class="seal">&#8904;</span><span class="nm">{c["num"]} · {nm}</span></a>'
    g += '</div>'
LS = ('<style>main{max-width:1000px!important}.part{font-family:PF;font-size:24px;margin:38px 0 14px}.part .soon{white-space:nowrap;display:inline-block;font-family:inherit;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--soft);vertical-align:middle;margin-left:6px}'
      '.deck{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}@media(min-width:700px){.deck{grid-template-columns:repeat(3,1fr);gap:22px}}@media(min-width:980px){.deck{grid-template-columns:repeat(4,1fr)}}'
      '.card{position:relative;display:block;aspect-ratio:5/7;border-radius:14px;background:#fffdf8;border:1px solid #d9d5c7;box-shadow:0 1px 2px rgba(38,41,107,.10),0 6px 14px rgba(38,41,107,.08);text-decoration:none;color:var(--k);overflow:hidden;transition:transform .15s,box-shadow .15s}'
      '.card:hover{transform:translateY(-4px) rotate(-.6deg);box-shadow:0 2px 4px rgba(38,41,107,.12),0 14px 26px rgba(38,41,107,.14)}'
      '.card:before{content:"";position:absolute;inset:9px;border:1.5px solid var(--k);border-radius:8px;opacity:.85}.card:after{content:"";position:absolute;inset:13px;border:.75px solid var(--k);border-radius:6px;opacity:.35}'
      '.card .ix{position:absolute;left:15px;top:13px;z-index:1;display:flex;flex-direction:column;align-items:center;line-height:1;background:#fffdf8;padding:3px 2px}.card .ix b{font-family:PF;font-size:22px;font-variant-numeric:lining-nums}.card .ix i{font-style:normal;font-size:15px;margin-top:1px}'
      '.card .ix.r{left:auto;top:auto;right:15px;bottom:13px;transform:rotate(180deg)}'
      '.card .big{position:absolute;left:0;right:0;top:17%;text-align:center;font-family:PF;font-weight:700;font-size:118px;line-height:1;font-variant-numeric:lining-nums}'
      '.card .nm{position:absolute;left:34px;right:34px;bottom:27%;text-align:center;font-family:PF;font-weight:700;font-size:18px;line-height:1.18;color:#26296b}'
      '@media(max-width:520px){.card .big{font-size:84px;top:19%}.card .nm{font-size:15px;left:28px;right:28px;bottom:25%}.card .ix b{font-size:18px}.card .ix i{font-size:13px}.card .ix{left:12px;top:11px}.card .ix.r{right:12px;bottom:11px}}'
      '.card .done{position:absolute;right:13px;top:13px;z-index:2;width:30px;height:30px;border-radius:50%;background:#e4572e;color:#fff;font:700 16px/30px Inter,system-ui,sans-serif;text-align:center;box-shadow:0 2px 5px rgba(0,0,0,.15);transform:rotate(8deg)}'
      '.card .stars{position:absolute;left:0;right:0;bottom:16%;text-align:center;font-size:17px;letter-spacing:2px;color:#d9d5c7;z-index:1}.card .stars b{color:#e8a92c;font-weight:400}'
      '.mine{margin:10px 0 0;font-size:15px;color:#26296b}.mine b{color:#e4572e}.mine span{color:var(--soft);font-size:13px;margin-left:6px}'
      '@media(max-width:520px){.card .done{width:24px;height:24px;font-size:13px;line-height:24px;right:10px;top:10px}.card .stars{font-size:14px;bottom:13%}}'
      '.paper{display:grid;grid-template-columns:1fr auto;gap:4px 16px;align-items:center;padding:18px 20px;background:#fffdf8;border:1px solid #d9d5c7;border-radius:14px;box-shadow:0 1px 2px rgba(38,41,107,.10),0 6px 14px rgba(38,41,107,.08);text-decoration:none;color:#26296b;max-width:640px}.paper .pt{font-family:PF;font-weight:700;font-size:21px}.paper .pd{grid-column:1;font-size:15px;color:var(--soft)}.paper .pg{grid-column:2;grid-row:1/3;font-weight:700;color:#e4572e;white-space:nowrap}'
      '.offer{max-width:640px;margin:14px 0 0;padding:16px 18px;background:#fffdf8;border:1.5px solid #26296b;border-radius:14px}.offer p{margin:0 0 12px;font-family:PF;font-style:italic;font-weight:700;font-size:18px;line-height:1.35;color:#26296b}.offer p b{display:block;font:700 11px Inter,system-ui,sans-serif;font-style:normal;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:3px}.offer div{display:flex;gap:10px;flex-wrap:wrap;align-items:center}.offer .ob{background:#e4572e;color:#fff;font-weight:800;font-size:15px;border-radius:999px;padding:9px 18px;text-decoration:none}.offer .ox{font:600 14px Inter,system-ui,sans-serif;background:none;border:none;color:var(--soft);cursor:pointer;padding:8px}.offer small{display:block;margin-top:10px;font-size:12.5px;color:var(--soft)}'
      '.card.back{background:#26296b;border-color:#26296b;--k:#f39a7c}.card.back:before{inset:9px;border-color:#f39a7c;opacity:1;background:repeating-linear-gradient(45deg,rgba(255,255,255,.06) 0 7px,transparent 7px 14px),repeating-linear-gradient(-45deg,rgba(255,255,255,.06) 0 7px,transparent 7px 14px)}.card.back:after{border-color:#f39a7c;opacity:.5}'
      '.card.back .seal{position:absolute;left:50%;top:40%;transform:translate(-50%,-50%);width:58px;height:58px;border-radius:50%;background:#26296b;border:1.5px solid #f39a7c;color:#f39a7c;display:flex;align-items:center;justify-content:center;font-size:30px;z-index:1}'
      '.card.back .nm{top:auto;bottom:22px;left:18px;right:18px;z-index:1;background:#fffdf8;color:#26296b;border-radius:6px;padding:6px 6px;font-size:13px;font-family:Inter,system-ui,sans-serif;font-weight:600}'
      '@media(max-width:520px){.card.back .nm{font-size:11.5px;bottom:18px;left:14px;right:14px}.card.back .seal{width:46px;height:46px;font-size:24px}}</style>')
PROG = r"""<script>document.querySelectorAll('.card').forEach(function(a){a.addEventListener('click',function(){pbEv('card_open',{chapter:(a.getAttribute('href')||'').replace('.html','').toUpperCase(),locked:a.classList.contains('back')})})});(function(){var done={},rec={};try{done=JSON.parse(localStorage.getItem('pb_learn_done_v1')||'{}')||{}}catch(e){}try{rec=JSON.parse(localStorage.getItem('pb_drill_records_v1')||'{}')||{}}catch(e){}
var n=0,tot=0;document.querySelectorAll('.card[data-k]').forEach(function(a){tot++;var k=a.getAttribute('data-k'),d=a.getAttribute('data-dr'),lv=a.getAttribute('data-lv'),best=-1;
if(d){Object.keys(rec).forEach(function(key){var p=key.split('|');if(p[0]===d&&p[2]==='lesson'&&(!lv||p[1]===lv)){var b=rec[key]&&rec[key].best;if(typeof b==='number'&&b>best)best=b}})}
var fin=!!done[k]||best>=0;if(!fin)return;n++;var s=document.createElement('span');s.className='done';s.title='Done';s.textContent='\u2713';a.appendChild(s);
if(best>=0){var st=best>=9?3:best>=7?2:best>=1?1:0,e=document.createElement('span');e.className='stars';e.title='Best '+best+' / 10';e.innerHTML='<b>'+'\u2605'.repeat(st)+'</b>'+'\u2606'.repeat(3-st);a.appendChild(e)}});
var signed=false;try{for(var i=0;i<localStorage.length;i++){if(/^sb-.*-auth-token$/.test(localStorage.key(i))&&localStorage.getItem(localStorage.key(i))){signed=true;break}}}catch(e){}if(n){var p=document.createElement('p');p.className='mine';p.innerHTML='Your deck: <b>'+n+'</b> of '+tot+' cards done <span>'+(signed?'Signed in: your drill scores are saved to your account.':'Saved on this device.')+'</span>';var h=document.querySelector('main .lead');if(h)h.after(p);var off=0;try{off=+localStorage.getItem('pb_learn_offer_off_v1')||0}catch(e){}if(!signed&&n>=3&&Date.now()-off>14*864e5){var o=document.createElement('div');o.className='offer';o.innerHTML='<p><b>The Butler</b>“'+n+' cards done. Shall I keep your record safe? Then your stars follow you to any device.”</p><div><a class="ob" href="/join.html?from=learn">Keep my record</a><button type="button" class="ox">Not now</button></div><small>Free. One email with a sign-in link, no password. Under 13? Ask a parent.</small>';p.after(o);pbEv('signup_offer_shown',{cards:n});o.querySelector('.ob').addEventListener('click',function(){pbEv('signup_offer_click',{cards:n})});o.querySelector('.ox').addEventListener('click',function(){try{localStorage.setItem('pb_learn_offer_off_v1',String(Date.now()))}catch(e){}o.remove();pbEv('signup_offer_later',{cards:n})})}}})();</script>"""
hhead = hhead if 'googletagmanager' in hhead else hhead.replace('</head>', GA + '</head>')
if 'og:image' not in hhead: hhead = hhead.replace('</head>', '<meta name="description" content="Free piano theory lessons, one card at a time: listen to the Butler and Clara, check it with ten quick questions, and print the page."><meta property="og:title" content="Learn piano theory, one card at a time | Piano Butler"><meta property="og:description" content="Listen, check it with ten quick questions, print the page. Free."><meta property="og:type" content="website"><meta property="og:site_name" content="Piano Butler"><meta property="og:image" content="https://thepianobutler.com/learn/og-learn.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"></head>')
PAPER = ('<h2 class="part">On paper</h2><a class="paper" href="/printables/practice-diary.html" onclick="pbEv(\'diary_open\',{from:\'learn_hub\'})">'
         '<span class="pt">The free practice diary</span><span class="pd">Plan the week, tick each day, and draw what you learned. Twelve weeks to print, A4 or a small booklet for children.</span><span class="pg">Open ›</span></a>')
hub = hhead.replace('</head>', LS + '</head>') + '<main><div class="kick">Learn</div><h1>Piano theory, one small win at a time</h1><p class="lead">Watch, listen, then check it straight away. No need to read music to start.</p>' + g + PAPER + '</main>' + PROG + '</body></html>'
open(OUT + 'index.html', 'w').write(fixnav(hub))
print(len(chs), 'pages; open', sum(c['open'] for c in chs))

# STOP, 27 Dec 2026: the 25 chapter pages in learn/ are now built by _workspace/learn-screen-1223/build_sample.py (the lesson screen).
# Never copy p1-p10, t1-t12 or b1-b3 from this script's output over them: it writes the old layout.
# Since 4 Dec the pages live in learn/ (learn-preview/ holds only redirects). Same pages, with the head changed as the opening
# script did: open pages get a canonical link (and, while HELD, the hold tag); locked pages keep "noindex, follow".
LEARN_OUT = '/tmp/claude-0/pv/learn/'; HELD = True   # HELD: hidden until Sohyun says go (learn-go-public-1204.py removes the tag)
_NOIDX = '<meta name="robots" content="noindex, nofollow">'; _HOLD = '<meta name="robots" content="noindex, nofollow"><!-- held: her check first (4 Dec) -->'
os.makedirs(LEARN_OUT, exist_ok=True); _n = 0
for _f in sorted(os.listdir(OUT)):
    if not re.fullmatch(r'(index|[a-z]\d+)\.html', _f): continue
    _h = open(OUT + _f).read(); assert _h.count(_NOIDX) == 1, _f
    _url = 'https://thepianobutler.com/learn/' + ('' if _f == 'index.html' else _f)
    if _f == 'index.html' or 'class="dlg"' in _h: _h = _h.replace(_NOIDX, (_HOLD if HELD else '') + f'<link rel="canonical" href="{_url}">')
    else: _h = _h.replace(_NOIDX, '<meta name="robots" content="noindex, follow">')
    open(LEARN_OUT + _f, 'w').write(_h); _n += 1
print('learn/ pages written:', _n, '(held)' if HELD else '(public)')
for _k in sorted(OPEN_CHAPTERS):
    for _b in ('hb', 'wb'):
        if not os.path.exists(f'{LEARN_OUT}print/{_b}-{_k.lower()}.pdf'): print(f'warning: OPEN_CHAPTERS {_k}: learn/print/{_b}-{_k.lower()}.pdf not found here (learn-print-recut-1205.py)')
    print(f'reminder: OPEN_CHAPTERS {_k}: add learn/{_k.lower()}.html to learn-sitemap-block-1204.xml before it goes public')
