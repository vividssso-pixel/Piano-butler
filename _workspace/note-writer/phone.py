# One page for the phone: the fifteen Note Writer books, each week's PDF behind its thumbnail.
import json, html, sys
sys.argv = ['x']
import books, keys, minors, book
SUB = {1: 'Middle C', 2: 'The whole staff', 3: 'Ledger lines', 4: 'Sharps and flats', 5: 'D and B♭ major', 6: 'A and E♭ major', 7: 'E and A♭ major', 8: 'B and D♭ major', 9: 'All twelve keys', 10: 'A and E minor', 11: 'D and B minor', 12: 'G and F♯ minor', 13: 'C and C♯ minor', 14: 'F and G♯ minor', 15: 'B♭ and E♭ minor'}
def plain(t): return t.replace('{', '').replace('}', '')
data = []
for n in range(1, 16):
    wks = book.WEEKS if n == 1 else books.BOOKS[n]['weeks']
    parts = [dict(k='00', lab='Start here', t='Cover, how to use, my progress', s='', a=1, b=2)]; p = 3
    for i, w in enumerate(wks): parts.append(dict(k=f'{i + 1:02d}', lab=f'Week {i + 1}', t=plain(w['title']), s=w['tune'][0], a=p, b=p + 5)); p += 6
    parts.append(dict(k='10', lab='Week 10', t='Check-up and certificate', s='All the tunes again', a=p, b=p + 3)); p += 4
    parts.append(dict(k='11', lab='Answers', t='For the teacher or a grown-up', s='', a=p, b=65))
    for q in parts:
        q['f'] = f"w/{n}-{q['k']}.pdf"
        q['i'] = 'data:image/jpeg;base64,' + __import__('base64').b64encode(open(f"shelf/thumbs/nw{n}-{q['k']}.jpg", 'rb').read()).decode()
    data.append(dict(n=n, sub=SUB[n], blurb=plain(books.BOOKS[n]['blurb']), parts=parts))
D = json.dumps(data, ensure_ascii=False)
page = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Note Writer books</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet">
<style>
/* VOICE: a teacher's shelf, calm and exact. IDEA: a row of workbooks on a shelf; tap one, its weeks lie open below.
   PICTURE: the open book's week pages as thumbnails. COLOUR and TYPE: Piano Butler navy and coral on white; Playfair titles, Atkinson text.
   LAYOUT: one column on a phone: title, a sideways shelf of fifteen spines, the open book's weeks in a two-up grid. */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#13152e);--ink:light-dark(#26296b,#e9eaf6);--soft:light-dark(#5a5d8f,#b6b8d8);--line:light-dark(#e3e3ef,#2b2e55);--coral:#e4572e;--card:light-dark(#fff,#1b1e3d)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 'Atkinson Hyperlegible',system-ui,sans-serif;overflow-x:clip}
.wrap{max-width:1100px;margin:0 auto;padding:22px max(4vw,16px) 60px}
h1{font:800 clamp(32px,7vw,48px)/1.05 'Playfair Display',Georgia,serif;margin:0;text-wrap:balance}
.lead{color:var(--soft);margin:8px 0 18px;max-width:38em}
.shelf{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 14px;border-bottom:6px solid #b59a68}
.spine{flex:none;scroll-snap-align:start;width:92px;min-height:132px;border:1.5px solid var(--ink);border-radius:3px 6px 6px 3px;background:var(--card);color:var(--ink);
  padding:10px 8px;display:flex;flex-direction:column;gap:4px;text-decoration:none;box-shadow:inset 5px 0 0 rgba(38,41,107,.12)}
.spine b{font:800 22px/1 'Playfair Display',serif}.spine span{font-size:12.5px;line-height:1.25;color:var(--soft)}
.spine small{font-size:11px;font-weight:700;color:var(--coral);margin-top:auto}
.spine[aria-current=true]{background:var(--ink);color:var(--bg)}.spine[aria-current=true] span{color:var(--bg);opacity:.85}
h2{font:800 clamp(24px,5vw,32px)/1.1 'Playfair Display',serif;margin:22px 0 4px}
.whole{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 16px}
.whole a{min-height:44px;display:inline-flex;align-items:center;padding:0 16px;border-radius:999px;border:1.5px solid var(--ink);color:var(--ink);text-decoration:none;font-weight:700;font-size:15px}
.whole a:first-child{background:var(--coral);border-color:var(--coral);color:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,150px),1fr));gap:16px 12px}
.wk{color:inherit;text-decoration:none;display:flex;flex-direction:column}
.wk img{width:100%;aspect-ratio:210/297;object-fit:cover;border:1px solid var(--line);border-radius:4px;background:#fff;display:block}
.wk em{font-style:normal;font-size:13px;font-weight:700;color:var(--coral);margin-top:6px}
.wk strong{font-size:15px;line-height:1.25}.wk span{font-size:13px;color:var(--soft);line-height:1.3}
.note{font-size:13px;color:var(--soft);margin-top:24px}
@media(max-width:600px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style></head><body><div class="wrap">
<h1>Note Writer</h1>
<p class="lead">Homework for the six days between lessons: one page a day, the range a little wider every week. Fifteen books, one a term: twelve major keys first, then the minor keys. Tap a book, then a week to open its pages.</p>
<nav class="shelf" id="shelf"></nav>
<main id="book"></main>
<p class="note">Tap a week to open its PDF. Every book also comes whole, with letter names (C D E) or Do Re Mi.</p>
</div>
<script>
{
const D = ''' + D + ''';
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const shelf = document.getElementById('shelf'), main = document.getElementById('book');
shelf.innerHTML = D.map(b => `<a class="spine" href="#book-${b.n}" data-n="${b.n}"><small>Note Writer</small><b>Book ${b.n}</b><span>${esc(b.sub)}</span></a>`).join('');
function show(){
  const m = /^#book-(\\d)$/.exec(location.hash); const n = m ? +m[1] : 1; const b = D.find(x => x.n === n) || D[0];
  shelf.querySelectorAll('.spine').forEach(a => a.setAttribute('aria-current', +a.dataset.n === b.n));
  main.innerHTML = `<h2>Book ${b.n} · ${esc(b.sub)}</h2><p class="lead" style="margin:4px 0 0">${esc(b.blurb)}</p>
    <div class="whole"><a href="b/${b.n}-letters.pdf">Whole book · C D E</a><a href="b/${b.n}-doremi.pdf">Whole book · Do Re Mi</a></div>
    <div class="grid">${b.parts.map(p => `<a class="wk" href="${esc(p.f)}"><img src="${p.i}" alt="" loading="lazy"><em>${esc(p.lab)}</em><strong>${esc(p.t)}</strong><span>${esc(p.s)}</span><span>${p.b - p.a + 1} pages</span></a>`).join('')}</div>`;
  const cur = shelf.querySelector('[aria-current=true]'); if (cur) cur.scrollIntoView({block:'nearest', inline:'nearest'});
}
addEventListener('hashchange', show); show();
}
</script></body></html>'''
open('phone/index.html', 'w').write(page)
print('ok', len(page))
