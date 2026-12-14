#!/usr/bin/env python3
"""Reference single sheets on one shared template (Library, 14 Dec 2026; her 12 Dec 14:02 "전체적으로 너무 위에 쏠려 있는데").

  python3 make-ref-sheets.py <repo> <out dir>

Writes <out>/<slug>.html for keys, signs and how-to-play. print-ref-sheets.js prints them to A4 PDFs.

The sheets used to print from the app (drills.html?print=1&book=reference&sheet=...). Their head, foot (address, QR,
page number) and drawings are kept from that print (snapshots in src/, taken from drills.html md5 170bea93 on 14 Dec):
nothing in drills.src.html is changed. What this adds:
  * one shared template (TEMPLATE_CSS + FIT_JS): every page's content is scaled up (type, rows, pictures) as far as the
    page allows and its blocks are spread from under the title to just above the foot, so no page is top-heavy and no
    bottom is blank; the title keeps its size;
  * Keys: each key name links to its key page (printables/scale-<key>.html) ONLY when that page is open (robots
    index): until then plain text, so a held page is never linked from a sheet;
  * Signs: the basic set from the Handbook (content.SIGNS), meanings in the Handbook's words;
  * Words for how to play: only the Italian words the Handbook explains (content.WORDS), meanings in its words.
"""
import sys, os, re, copy, html
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SIGNS, WORDS, SAY
from new_signs import new_glyphs   # drawings for the signs added 14 Dec 13:31

REPO, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
NAVY, CORAL, SOFT = '#26296b', '#e4572e', 'rgb(109, 111, 156)'

TEMPLATE_CSS = """
/* ---- shared template for the reference single sheets (14 Dec) ---- */
[data-ref-page] .bk-body{gap:0 !important;justify-content:flex-start}
[data-ref-page].rs-done .bk-body{justify-content:space-between}
.rs-z{zoom:var(--z,1);width:calc(100% / var(--z,1))}
.rs-sec{font-size:12px;font-weight:900;color:#e4572e;letter-spacing:.06em;text-transform:uppercase;margin:0 2px 5px}
.rs-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}
.rs-card{border:1.2px solid rgba(38,41,107,.22);border-radius:8px;background:#fff;padding:3px 6px;display:grid;
  grid-template-columns:50px minmax(0,1fr);gap:7px;align-items:center;color:#26296b;break-inside:avoid}
.rs-card>svg{width:50px !important;height:37.5px !important}
.rs-card .t{font-size:10px;line-height:1.25}.rs-card .t b{font-weight:800}.rs-card .t span{font-weight:500}
.rs-words{column-count:3;column-gap:14px;font-size:11px;color:#26296b}
.rs-w{padding:3px 0;border-bottom:1px solid rgba(38,41,107,.08);break-inside:avoid;line-height:1.35}
.rs-w b{font-weight:800}.rs-w i{white-space:nowrap;color:rgb(109,111,156);font-size:.82em}.rs-w .d{color:rgb(109,111,156)}
/* Words for how to play, every word with its guide (14 Dec 13:54): the guide smaller and the rows tighter, so the words
   keep the size they had with 55 guides (scale 1.188); a guide breaks only between its words */
.rs-words.say{column-gap:10px}.rs-words.say .rs-w{padding:2px 0;line-height:1.27}
.rs-words.say .rs-w i{white-space:normal;font-size:.68em}.rs-w i s{text-decoration:none;white-space:nowrap}
a.rs-key{color:inherit;text-decoration:none}
"""

# Scale every page's content up as far as it fits, the same factor on every page of a sheet; then spread the blocks.
FIT_JS = """
window.rsFit = function(fill, perPage){
  const pages=[...document.querySelectorAll('[data-ref-page]')];
  pages.forEach(pg=>{const b=pg.querySelector('.bk-body'),ft=pg.querySelector('[data-sheet-foot]');
    b.style.flex='none';b.style.height=(ft.getBoundingClientRect().top-14-b.getBoundingClientRect().top)+'px'});
  const widen=pg=>{const b=pg.querySelector('.bk-body'),W=b.getBoundingClientRect().width;
    b.querySelectorAll('.rs-z').forEach(e=>{let p=100;for(let i=0;i<4;i++){e.style.width=p+'%';const w=e.getBoundingClientRect().width;if(Math.abs(w-W)<0.3)break;p*=W/w}})};
  const need=(pg,z)=>{const b=pg.querySelector('.bk-body');b.style.setProperty('--z',z);
    const top=b.getBoundingClientRect().top;let bot=top;
    widen(pg);for(const k of b.children){const r=k.getBoundingClientRect();bot=Math.max(bot,r.bottom)}
    return {h:bot-top,H:b.clientHeight,w:Math.max(...[...b.querySelectorAll('.rs-z')].map(e=>e.scrollWidth-e.clientWidth),0)}};
  const best=pages.map(pg=>{let lo=1,hi=2.2;for(let i=0;i<30;i++){const m=(lo+hi)/2,r=need(pg,m);(r.h<=r.H*fill&&r.w<=0)?lo=m:hi=m}return lo});
  const z=Math.min(...best);
  pages.forEach((pg,i)=>{pg.querySelector('.bk-body').style.setProperty('--z',perPage?Math.min(best[i],z*1.08):z);widen(pg);pg.classList.add('rs-done')});
  return {z, best};
};
"""

def soup(path):
    return BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')

def frag(s):
    return BeautifulSoup(s, 'html.parser')

def shell(doc, page_index):
    """A copy of the app's printed page (head, foot, QR, page number) with an empty body."""
    pg = copy.copy(doc.select('[data-ref-page]')[page_index])
    body = pg.select_one('.bk-body')
    body.clear()
    return pg, body

def title_block(doc):
    return copy.copy(doc.select_one('.bk-body [data-ref-sec]'))

def page_doc(doc, pages, extra_css=''):
    styles = ''.join(str(s) for s in doc.find_all('style'))
    out = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>sheet</title>' + styles +
           '<style>' + TEMPLATE_CSS + extra_css + '</style></head><body>' +
           '<div class="bk-print">' + ''.join(str(p) for p in pages) + '</div>' +
           '<script>' + FIT_JS + '</script></body></html>')
    return out

def wrap_z(body, *nodes):
    for n in nodes:
        d = frag('<div class="rs-z"></div>').div
        d.append(n)
        body.append(d)

def text_glyph(t):
    n = len(t)
    fs = 25 if n <= 3 else 19 if n <= 5 else 13.5 if n <= 8 else 11
    return (f'<svg viewBox="0 0 64 48" width="39.68" height="29.76" style="display:block;overflow:visible">'
            f'<text x="32" y="31" text-anchor="middle" font-family="Georgia, serif" font-style="italic" '
            f'font-weight="900" font-size="{fs}" fill="{NAVY}">{html.escape(t)}</text></svg>')

def page_is_open(path):
    if not os.path.exists(path):
        return False
    m = re.search(r'<meta name="robots" content="([^"]*)"', open(path, encoding='utf-8').read())
    return bool(m) and 'noindex' not in m.group(1)

# ------------------------------------------------------------------ Keys and key signatures
def build_keys():
    doc = soup(os.path.join(HERE, 'src', 'keys.html'))
    old = doc.select_one('.bk-body > div')            # min-width wrapper: [title block, content, note]
    title, content = old.find_all(recursive=False)[:2]
    top, table, note = content.find_all(recursive=False)[:3]
    pg, body = shell(doc, 0)
    body.append(copy.copy(title))
    links = {}
    for b in table.find_all(['b', 'span']):
        t = b.get_text(strip=True)
        m = re.fullmatch(r'([A-G])([♯♭]?) (major|minor)', t)
        if not m or b.find(['b', 'span']):
            continue
        slug = 'scale-' + m.group(1).lower() + {'♯': '-sharp', '♭': '-flat', '': ''}[m.group(2)] + '-' + m.group(3)
        f = os.path.join(REPO, 'printables', slug + '.html')
        b['data-key'] = slug
        if page_is_open(f):
            a = frag(f'<a class="rs-key" href="https://thepianobutler.com/printables/{slug}.html"></a>').a
            b.wrap(a)
            links[t] = 'linked'
        else:
            links[t] = 'plain (page held)' if os.path.exists(f) else 'plain (no key page)'
    for t in top.find_all(string=re.compile('The key note is a semitone above the last sharp')):
        t.replace_with(str(t).replace('The key note is a semitone above the last sharp.', 'Last sharp, then the next key up.'))   # HB p. 79
    for t in note.find_all(string=re.compile('Same sounds, two names')):
        t.replace_with(str(t).replace('Same sounds, two names:', 'Enharmonic, one key with two names:'))   # HB p. 33
    # her 14 Dec 12:00 "맞춰줘" (Director's note 12:01): the flats box (7 rows) ended shorter than the sharps box (8 rows).
    # Both boxes now end at the same height: the boxes stretch to the taller one and the shorter box's rows share its
    # height evenly (header row as before). The taller box is unchanged.
    boxes = table.find_all(recursive=False)
    table['style'] = re.sub(r'align-items:\s*start', 'align-items: stretch', table['style'])
    rows = [(len(b.find_all(recursive=False)) - 3) // 3 for b in boxes]
    for b, n in zip(boxes, rows):
        if n < max(rows):
            b['style'] = b['style'].rstrip('; ') + f'; grid-template-rows: auto repeat({n}, 1fr);'
    wrap_z(body, top, table, note)
    open(os.path.join(OUT, 'keys.html'), 'w', encoding='utf-8').write(page_doc(doc, [pg]))
    return links

# ------------------------------------------------------------------ Signs
def build_signs():
    doc = soup(os.path.join(HERE, 'src', 'signs.html'))
    glyph = {c['data-ref-sign']: str(c.find('svg')) for c in doc.select('[data-ref-sign]')}
    # fixes from the 14 Dec review (the app's drawings, ref42, are not changed here):
    # staccatissimo: a wedge below the note points UP to the notehead (Handbook p. 61)
    glyph['staccatissimo'] = glyph['staccatissimo'].replace('M27 38 L33 38 L30 47 Z', 'M27 47 L33 47 L30 38 Z')
    # mezzo-staccato (portato): two notes, a dot under each, one slur under the dots (Handbook p. 61)
    glyph['mezzostacc'] = ('<svg viewBox="0 0 64 48" width="39.68" height="29.76" style="display:block;overflow:visible">'
      + ''.join(f'<ellipse cx="{x}" cy="24" rx="5.6" ry="4" fill="#26296b" transform="rotate(-20 {x} 24)"></ellipse>'
                f'<line x1="{x+5.1}" y1="24" x2="{x+5.1}" y2="2" stroke="#26296b" stroke-width="1.6"></line>'
                f'<circle cx="{x}" cy="33" r="2.2" fill="#26296b"></circle>' for x in (20, 44))
      + '<path d="M14 37 Q32 49 50 37" fill="none" stroke="#26296b" stroke-width="1.6" stroke-linecap="round"></path></svg>')
    # breath mark: down inside the card (its top was cut by the card's border)
    glyph['breath'] = glyph['breath'].replace('x="33" y="18"', 'x="33" y="23"')
    # gliss.: the word clear of the line
    glyph['gliss'] = glyph['gliss'].replace('x="34" y="36"', 'x="37" y="40"')
    # 14 Dec 13:31: the added signs (clefs, staff, key signature, common / cut common time, triplet, multi-bar rest,
    # phrase mark, tremolo, finger numbers, r.h. / l.h., m.d. / m.s., D.C. al Fine, D.S. al Coda)
    glyph.update(new_glyphs())
    pages, used = [], []
    for i, secs in enumerate(SIGNS):
        pg, body = shell(doc, i)
        if i == 0:
            body.append(title_block(doc))
        for name, cards in secs:
            h = f'<div><div class="rs-sec">{html.escape(name)}</div><div class="rs-cards">'
            for cid, g, nm, meaning, src in cards:
                svg = glyph[cid] if g is None else text_glyph(g)
                used.append(cid)
                h += (f'<div class="rs-card" data-ref-sign="{cid}">{svg}<div class="t"><b>{html.escape(nm)}</b>'
                      f'<span>: {html.escape(meaning)}</span></div></div>')
            h += '</div></div>'
            wrap_z(body, frag(h).div)
        pages.append(pg)
    open(os.path.join(OUT, 'signs.html'), 'w', encoding='utf-8').write(page_doc(doc, pages))
    return sorted(set(glyph) - set(used))   # app signs not on the new sheet

# ------------------------------------------------------------------ Words for how to play
def build_words():
    # Every word has its guide (content.SAY, her 14 Dec 13:32 "발음 표시 전부"); stop if one is missing.
    doc = soup(os.path.join(HERE, 'src', 'how-to-play.html'))
    missing = [w for pg in WORDS for _, ws in pg for w, _, _ in ws if not SAY.get(w)]
    assert not missing, f'no pronunciation guide for {missing}'
    pages = []
    for i, secs in enumerate(WORDS):
        pg, body = shell(doc, i)
        if i == 0:
            body.append(title_block(doc))
        else:   # the continued page's head says "(cont.)" already
            pass
        for name, ws in secs:
            h = f'<div><div class="rs-sec">{html.escape(name)}</div><div class="rs-words say">'
            for w, meaning, p in ws:
                pr = None   # the guide, each of its words kept whole: [MED-dzoh FOR-teh] breaks only at a space
                g = ('[' + SAY[w] + ']').split(' ')
                h += (f'<div class="rs-w"><b>{html.escape(w)}</b>' + ('<i> ' + ' '.join(f'<s>{html.escape(t)}</s>' for t in g) + '</i>') +
                      f'<span class="d"> · </span>{html.escape(meaning)}</div>')
            h += '</div></div>'
            wrap_z(body, frag(h).div)
        pages.append(pg)
    open(os.path.join(OUT, 'how-to-play.html'), 'w', encoding='utf-8').write(page_doc(doc, pages))
    return sum(len(ws) for pg in WORDS for _, ws in pg)

if __name__ == '__main__':
    print('keys', build_keys())
    print('signs: app signs left off', build_signs())
    print('words: entries, each with its guide', build_words())
