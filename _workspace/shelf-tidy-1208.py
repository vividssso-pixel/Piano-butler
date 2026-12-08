# Library, nightly run 8 Dec 2026: tidy the books shelf (board request, her 5 Dec 14:59 colours yes, her 8 Dec 19:57).
# - the regular books are one family, coloured by job (navy Handbook, coral Workbook and Note Writer (?), cream Scales and
#   Chords and Music Box, white Diary), same centred cover layout (handover CSS), bow tie in the cover's ink colour;
# - the January set is a print pack (a folder card with a contents list), not a book cover, on a shelf of its own;
# - Games, On screen and Older versions are flat cards, not book covers; Learn and Ear training tiles untouched;
# - "Where do I start? The Handbook check" moves to Older versions (file kept); scale book cards updated.
# Usage: python3 tidy.py in.html out.html
import re,sys
s=open(sys.argv[1]).read()
def sub1(old,new):
    global s
    n=s.count(old); assert n==1,(n,old[:80]); s=s.replace(old,new)

CSS="""
/* tidy 8 Dec: one book family, coloured by job */
.cv.fam .fr{align-items:center;justify-content:center;text-align:center;padding:10% 8%}
.cv.fam .fr .bw{order:1;margin:9% 0 3%}
.cv.fam .fr .se{order:0}
.cv.fam .fr .ki{order:2;margin-top:0}
.cv.fam .fr .ti{order:3;white-space:normal}
.cv.fam .fr .mbg,.cv.fam .fr .nwg{order:4}
.cv.fam .fr .dv{order:4;width:16%;height:0;border:0;border-top:2px solid #e4572e;opacity:1;margin:7% auto}
.cv.fam .fr .bl{order:5;min-height:0;font-size:4.6cqw}
.bw svg path{stroke:currentColor}
.cv.u-read{background:var(--dk);box-shadow:inset 6px 0 0 rgba(0,0,0,.25),0 8px 18px rgba(28,30,79,.25)}
.cv.u-read .fr{color:#fffdf7;border-color:rgba(255,253,247,.7);outline-color:rgba(255,253,247,.4)}
.cv.u-read .ki{color:#f6b49f}
.cv.u-track{background:#e4572e;box-shadow:inset 6px 0 0 rgba(0,0,0,.18),0 8px 18px rgba(28,30,79,.22)}
.cv.u-track .fr{color:#fffdf7;border-color:rgba(255,253,247,.75);outline-color:rgba(255,253,247,.45)}
.cv.u-track .ki{color:#fffdf7}
.cv.u-track .dv{border-top-color:#fffdf7!important}
.cv.u-write{background:linear-gradient(90deg,#efe6cf,#f8f1de 18%,#f3ead3);box-shadow:inset 6px 0 0 rgba(120,90,40,.18),0 8px 18px rgba(28,30,79,.18)}
.cv.u-write .fr{color:#26296b;border-color:rgba(38,41,107,.55);outline-color:rgba(38,41,107,.3)}
.cv.u-write .ki{color:#e4572e}
.cv.u-play{background:#fffefa;box-shadow:inset 6px 0 0 rgba(38,41,107,.12),0 8px 18px rgba(28,30,79,.18)}
.cv.u-play .fr{color:#26296b;border-color:#26296b;outline-color:rgba(38,41,107,.35)}
.cv.u-play .ki{color:#e4572e}
.famkey{display:flex;flex-wrap:wrap;gap:6px 16px;margin:10px 0 0;font-size:12.5px;color:var(--muted);font-weight:600}
.famkey i{display:inline-block;width:12px;height:16px;border-radius:1px 3px 3px 1px;margin-right:6px;vertical-align:-3px;border:1px solid rgba(38,41,107,.35)}
/* a print pack: a folder with its contents, not a book cover */
.pk{display:flex;flex-direction:column;aspect-ratio:210/297;position:relative;margin-top:14px;background:#fff;border:1.5px solid #26296b;border-radius:0 10px 10px 10px;padding:9% 9% 8%;color:#26296b;container-type:inline-size;transition:transform .2s;box-shadow:0 6px 14px rgba(28,30,79,.12)}
.pk:before{content:"PRINT PACK";position:absolute;left:-1.5px;top:-15px;height:14px;padding:0 10px;background:#26296b;color:#fff;font-size:9px;line-height:14px;font-weight:800;letter-spacing:.18em;border-radius:6px 6px 0 0}
.pk .pkt{font-family:'Playfair Display',serif;font-weight:800;font-size:12cqw;line-height:1.05}
.pk .pks{font-size:5cqw;font-weight:700;color:#6d6f9c;margin:3% 0 7%}
.pk ul{list-style:none;margin:0;padding:0;border-top:1px solid #e8e1d0}
.pk li{font-size:5.2cqw;line-height:1.3;padding:4.2% 0;border-bottom:1px solid #e8e1d0;display:flex;gap:6%}
.pk li b{color:#e4572e;min-width:9%}
.pk .pkf{margin-top:auto;font-size:4.4cqw;color:#6d6f9c}
.book:hover .pk,.book[aria-expanded=true] .pk{transform:translateY(-8px)}
.book[aria-expanded=true] .pk{outline:3px solid var(--coral);outline-offset:4px}
/* on-screen things, loose sheets and the put-away shelf: flat cards, not book covers */
.cv.panel{background:#fff;border:1.5px solid #d9d3c2;border-radius:12px;box-shadow:0 4px 10px rgba(28,30,79,.08);padding:7%}
.cv.panel .fr{border:0;outline:0;color:#26296b;padding:8% 6%}
.cv.panel .ki{color:#e4572e;margin-top:10%}
.cv.panel .dv{border-color:#26296b;opacity:.35}
.cv.panel .bw{display:none}
.cv.panel.off{background:#f3f1ea;border-style:dashed}
.cv.panel.off .fr{color:#6d6f9c}
"""
_i=s.find('</style>'); s=s[:_i]+CSS+s[_i:]

BOW=r'<span class="bw"><svg.*?</svg></span>'
def tile(series):
    m=re.search(r'<button type="button" class="book top[^"]*" data-series="'+series+r'".*?</button>',s,re.S); return m
def set_cover(series,cls,ki=None,ti=None,bl=None,cap=None,tistyle=None):
    global s
    m=tile(series); t=m.group(0)
    t=re.sub(r'<span class="cv [^"]*">','<span class="cv '+cls+'">',t,count=1)
    t=re.sub(r'<span class="ki" style="[^"]*">','<span class="ki">',t,count=1) if 'fam' in cls or 'panel' in cls else t
    if ki: t=re.sub(r'(<span class="ki"[^>]*>)[^<]*',lambda x:x.group(1)+ki,t,count=1)
    if ti: t=re.sub(r'<span class="ti"[^>]*>[^<]*','<span class="ti">'+ti,t,count=1)
    if bl: t=re.sub(r'(<span class="bl">)[^<]*',lambda x:x.group(1)+bl,t,count=1)
    if cap: t=re.sub(r'(<span class="cap"><b>)[^<]*(</b><span>)[^<]*',lambda x:x.group(1)+cap[0]+x.group(2)+cap[1],t,count=1)
    s=s[:m.start()]+t+s[m.end():]
    return t

# the book family
set_cover('hb','hb fam u-read')
set_cover('wb','wb fam u-track')
set_cover('xx','fam u-write',ki='Technique',ti='Scales &amp; Chords',bl='One book, two parts: scales (with the chromatic scale and the minors), then chords',cap=('Scales and Chords','1 book · tap to open'))
s=s.replace('<span class="ti">Scales &amp; Chords','<span class="ti" style="font-size:10cqw">Scales &amp; Chords',1)
set_cover('pd','fam u-play')
set_cover('nw','nwx fam u-track')
# Music Box tile is the Dollhouse's: only its colour class (cream) is added
m=tile('mb'); t=m.group(0).replace('<span class="cv mbx">','<span class="cv mbx u-write">',1); s=s[:m.start()]+t+s[m.end():]

# January: a print pack, on a shelf of its own
m=tile('jan'); t=m.group(0)
pack=('<span class="pk"><span class="pkt">January</span><span class="pks">For the first lessons in my studio</span><ul>'
      '<li><b>4</b>Level bundles, student and teacher: Beginner, Prelim, Grade 1, Grade 2</li>'
      '<li><b>2</b>Placement test, English and Korean</li><li><b>1</b>Print test page</li><li><b>1</b>Start guide</li></ul>'
      '<span class="pkf">Print by 5 Jan</span></span>')
t2=re.sub(r'<span class="cv hb jn">.*?</span></span></span>(?=<span class="cap">)',pack,t,count=1,flags=re.S)
assert t2!=t
t2=t2.replace('<b>January print set</b>','<b>January print pack</b>')
s=s[:m.start()]+s[m.end():]
# the "For print" heading becomes the books; the pack gets its own shelf right after it
sub1('<h3 class="shl"><span>For print</span><em>Books to print and use in lessons</em></h3><div class="shelf top">',
     '<h3 class="shl"><span>The books</span><em>One family, coloured by job</em></h3>'
     '<p class="famkey"><span><i style="background:#1c1e4f"></i>Navy: reference</span><span><i style="background:#e4572e"></i>Coral: practice pages</span>'
     '<span><i style="background:#f3ead3"></i>Cream: technique and songs</span><span><i style="background:#fffefa"></i>White: diary</span></p><div class="shelf top fam6">')
# move the Songs and drills books (Music Box, Note Writer) into the same shelf after the Diary
mb=tile('mb').group(0); s=s.replace(mb,'',1); nw=tile('nw').group(0); s=s.replace(nw,'',1)
pd=tile('pd'); s=s[:pd.end()]+mb+nw+s[pd.end():]
sub1('<h3 class="shl"><span>Songs and drills</span><em>Songbooks and writing books</em></h3><div class="shelf top"></div>',
     '<h3 class="shl"><span>Print packs</span><em>Sets to print for my own studio, not books</em></h3><div class="shelf top">'+t2+'</div>')

# flat cards for the things that are not books
set_cover('ag','panel'); set_cover('sc','panel'); set_cover('old','panel off')

# Scales and Chords section: two books; the Handbook check put away
x0=s.find('id="s-xx"'); x1=s.find('<section class="series"',x0)
X=s[x0:x1]
hc=re.search(r'<div class="card"><a class="sheet" href="Where do I start - the Handbook check.pdf".*?</div></div></div>',X,re.S).group(0)
X=X.replace(hc,'')
X=X.replace('<h2>Scales and Chords, and more</h2><span class="whole">3 books</span>','<h2>Scales and Chords</h2><span class="whole">1 book · 2 parts</span>')
X=X.replace('The two Scale and Chord books and the Handbook check.','One book in two parts, Scales then Chords (her 8 Dec). On the site only, it will also be offered as Part 1 and Part 2 downloads.')
# her change 7 (8 Dec): one book; the two-book cards go to Older versions
cards=re.findall(r'<div class="card"><a class="sheet" href="Whole books \(later\)/scales-and-chords-book-[12]\.pdf".*?</div></div></div>',X,re.S)
assert len(cards)==2
one=(cards[0].replace('scales-and-chords-book-1.pdf','scales-and-chords.pdf').replace('_thumbs/xx-sc1.jpg','_thumbs/xx-sc.jpg')
     .replace('<h3>Scales and Chords, Book 1</h3>','<h3>Scales and Chords</h3>'))
one=re.sub(r'<p>Five fingers.*?</p>','<p>Part 1 Scales: five fingers, every major scale, the chromatic scale, natural, harmonic and melodic minors. Part 2 Chords: triads, arpeggios, diminished, augmented, sevenths, chords of the key. Both hands.</p>',one,flags=re.S)
one=re.sub(r'<span class="meta">\d+ pages</span>','<span class="meta">72 pages · Part 1 pp. 2-31 · Part 2 pp. 32-72</span>',one)
X=X.replace(cards[0],one).replace(cards[1],'')
OLDSC=[c.replace('<div class="topic">Book</div>','<div class="topic">Replaced</div>').replace('</h3><p>','</h3><p>Replaced by the one book (her 8 Dec). ',1) for c in cards]
s=s[:x0]+X+s[x1:]
hc2=hc.replace('<div class="topic">Free</div>','<div class="topic">Put away</div>').replace(
    '<p>A short check that points to the right part of the Handbook.</p>',
    '<p>Replaced by the placement test in the January print pack (her 1 Dec): not printed or linked. File kept.</p>')
o0=s.find('id="s-old"'); g=s.find('<div class="grid">',o0)+len('<div class="grid">')
s=s[:g]+hc2+''.join(OLDSC)+s[g:]
o1=s.find('<section class="series"',o0+10); o1=o1 if o1>0 else s.find('</body>')
n_old=s[o0:o1].count('<div class="card">')
s=re.sub(r'(id="s-old"[^>]*><div class="ph"><h2>Older versions</h2><span class="whole">)\d+ items',lambda m:m.group(1)+f'{n_old} items',s,count=1)
m=tile('old'); t=re.sub(r'\d+ items · tap to open',f'{n_old} items · tap to open',m.group(0)); s=s[:m.start()]+t+s[m.end():]
# the "Working on now" box: the pack's new name
s=s.replace('Open <i>January print set</i> on the shelf','Open <i>January print pack</i> on the shelf',1)
open(sys.argv[2],'w').write(s); print('ok; old items',n_old)
s2=open(sys.argv[2]).read()
s2=s2.replace('<li><b>Scales and Chords, Books 1 and 2:</b> drafts finished, waiting for your check.</li>','<li><b>Scales and Chords:</b> now one book in two parts (72 pages), draft waiting for your check.</li>',1)
open(sys.argv[2],'w').write(s2)
