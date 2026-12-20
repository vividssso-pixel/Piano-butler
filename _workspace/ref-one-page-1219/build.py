#!/usr/bin/env python3
"""One-page reference sheets (Library, 19 Dec 2026; her 16:16-16:19; claude/director-queue-2026-12-18.md item 7).
  python3 build.py <repo root> <out dir>     writes <out>/<slug>.html; print.js prints them to A4 PDFs
Every reference sheet is ONE A4 page; a sheet about signs draws them. Head, foot and template are the shared ones
(_workspace/reference-sheets-1214/make-ref-sheets.py); src/ holds the app's own print of the sheets (drills.app.js
md5 3ad2344c..., 19 Dec) for the content that did not change. drills.src.html is not touched."""
import sys, os, re, io, json, copy, html
from bs4 import BeautifulSoup
import qrcode, qrcode.image.svg
HERE = os.path.dirname(os.path.abspath(__file__)); REPO, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)
REF = os.path.join(REPO, '_workspace', 'reference-sheets-1214'); sys.path[:0] = [HERE, REF]
sys.argv = ['make-ref-sheets.py', REPO, OUT]
import importlib.util
sp = importlib.util.spec_from_file_location('mrs', os.path.join(REF, 'make-ref-sheets.py')); mrs = importlib.util.module_from_spec(sp); sp.loader.exec_module(mrs)
from content import SIGNS, WORDS, SAY
from new_signs import new_glyphs
import notes as N
from sheets import SHEETS, CAP, NUM
EX = json.load(open(os.path.join(HERE, 'engraved.json')))
e = html.escape
mrs.FIT_JS = mrs.FIT_JS.replace('function(fill, perPage){', 'function(fill, perPage, cap){').replace('let lo=1,hi=2.2;', 'let lo=0.8,hi=cap||2.2;')
assert 'cap||2.2' in mrs.FIT_JS
def soup(slug): return BeautifulSoup(open(os.path.join(HERE, 'src', slug + '.html'), encoding='utf-8').read(), 'html.parser')
def frag(s): return BeautifulSoup(s, 'html.parser')
def ex(name, mm):                       # an engraved example at mm per staff space
    v = EX[name]
    return v['svg'].replace('<svg ', f'<svg style="width:{v["w"]*mm:.2f}mm;height:{v["h"]*mm:.2f}mm" ', 1)

CSS = """
.stf-head{background-image:none !important}.stf-head i{position:absolute;left:0;right:0;height:1.6px;background:#26296b}.stf-title{position:relative;z-index:1}
.bk-body{font-variant-numeric:lining-nums}
.bk-body svg{overflow:visible !important}
.ly,.nt{display:block;overflow:visible}
.rs-z+.rs-z{margin-top:4px}
.op-box{border:1.5px solid rgba(38,41,107,.22);border-radius:10px;background:#fff;padding:4px 10px;color:#26296b}
.op-h{font-size:10.5px;font-weight:900;color:rgb(109,111,156);letter-spacing:.06em;text-transform:uppercase}
.op-note{font-size:11.5px;color:rgb(109,111,156);line-height:1.45;margin:0 2px}
.nr{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.nr .op-box{display:grid;grid-template-columns:19mm 19mm minmax(0,1fr) 38px;align-items:center;column-gap:9px}
.nr .c{border-bottom:1px solid rgba(38,41,107,.1);height:100%;display:flex;align-items:center;padding:1.5px 0}.nr .c.l{border-bottom:0}
.nr svg{width:19mm}.nr b{font-weight:800;font-size:13px}.nr .n b{font-size:12.5px}
.rw{display:grid;grid-template-columns:1fr 1fr;gap:6px 8px}
.nr{grid-template-rows:auto repeat(6,auto);gap:0 8px}.nr .op-box{grid-row:1/-1;grid-template-rows:subgrid;padding-bottom:6px}.nr .fr{font-feature-settings:'frac' 1}
.rw .op-box{display:grid;grid-template-columns:44mm minmax(0,1fr);column-gap:9px;align-items:center;padding:5px 9px;font-size:11px;line-height:1.35}
.rw .pic{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:5px}.rw b{font-weight:800;font-size:12px}
.rw .pic i{font-style:normal;font-weight:800;color:#e4572e}
.or{display:grid;grid-template-columns:25mm minmax(0,1fr) 48mm;column-gap:16px;align-items:center}
.or>div{border-bottom:1px solid rgba(38,41,107,.1);height:100%;display:flex;align-items:center;padding:3px 0;font-size:11.5px;line-height:1.4}
.or>div.l{border-bottom:0}.or b{font-weight:800;font-size:12.5px}
"""
def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=1, box_size=10)
    b = io.BytesIO(); img.save(b); s = b.getvalue().decode(); s = s[s.index('<svg'):]
    s = re.sub(r'(<path[^>]*?)fill="[^"]*"', r'\1', s).replace('<path ', '<path fill="#26296b" ', 1)
    s = re.sub(r'<svg ', '<svg aria-hidden="true" style="width: 11mm; height: 11mm; background: rgb(255, 255, 255); flex: 0 0 auto;" ', s, count=1)
    return re.sub(r' (width|height)="[^"]*mm"', '', s)

def sheet(slug, blocks, css=''):
    """One page: the template's head and foot with this sheet's own title, address and QR; blocks are HTML strings / tags."""
    m = SHEETS[slug]; doc = soup('signs')
    pg, body = mrs.shell(doc, 0); pg['data-ref-page'] = '1'; pg['data-cap'] = str(CAP.get(slug, 1.55))
    pg.select_one('.lb-head span:last-child').string = (f'Reference {NUM[slug]:02d} · ' if slug in NUM else '') + m.get('head', m['title'])      # her 19 Dec 17:34
    t = mrs.title_block(doc); t['data-ref-sec'] = slug; t.select_one('.stf-title').string = m['title']; body.append(t)
    url = f"https://thepianobutler.com/printables/{m['page']}.html"
    a = pg.select_one('[data-sheet-foot]'); a['href'] = url + '?from=pdf'; a.clear()
    a.append(frag('<span style="font-size: 9px; font-weight: 700; letter-spacing: 0.04em; line-height: 1.2;">Free at thepianobutler.com'
                  f'<span style="font-weight: 500; opacity: 0.75;"> · {url[8:]}</span></span>' + qr_svg(url + '?from=pdf')))
    pg.select_one('.lb-no').decompose()      # no page number on a one-page sheet (her 19 Dec 17:07)
    blocks = [b if isinstance(b, str) else copy.copy(b) for b in blocks]
    for b in blocks:
        if not isinstance(b, str): double_accidentals(b)
    for b in blocks:
        if not isinstance(b, str) and b.has_attr('data-ref-sec'): body.append(b)               # a second title bar: the same size as the first
        else: mrs.wrap_z(body, b if not isinstance(b, str) else frag(b).find(True))
    # the title's five staff lines as plain bars: the app's repeating gradient prints as a shading the site's viewer paints solid pink
    for hd in pg.select('.stf-head'):
        for k in range(5): hd.insert(k, frag(f'<i style="top:{7.4 + 6 * k:.1f}px"></i>').i)
    open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf-8').write(mrs.page_doc(doc, [pg], CSS + css).replace('<title>sheet</title>', f'<title>{e(m["title"])} | Piano Butler</title>', 1))

# ------------------------------------------------------------------ sheets whose content is the app's, only split
def draw_clefs(doc):
    """The app sets its clefs as text, so their size and height depend on the font that happens to be there. Here each is drawn as
    LilyPond's outline with its own line through it: G clef on line 2, F clef on line 4, C clef on line 3 (alto) or 4 (tenor)."""
    for sv in doc.select('[data-ref-page] .bk-body svg'):
        for t in sv.find_all('text'):
            c = t.get_text().strip()
            if c not in '\U0001D11E\U0001D122\U0001D121' or not c: continue
            ls = [l for l in sv.find_all('line') if l.get('y1') == l.get('y2')]
            long_ = max(float(l['x2']) - float(l['x1']) for l in ls)
            st = [l for l in ls if abs(float(l['x2']) - float(l['x1']) - long_) < .5]; ys = sorted({float(l['y1']) for l in st}); sp = ys[1] - ys[0]
            staff = ys[:5] if c != '\U0001D122' else ys[-5:]          # top line first
            line = {'\U0001D11E': 2, '\U0001D122': 4, '\U0001D121': 4 if 'Tenor' in sv.parent.get_text() else 3}[c]
            y = staff[5 - line]; x = float(st[0]['x1']) + .55 * sp
            g = N.g({'\U0001D11E': 'clefs.G', '\U0001D122': 'clefs.F', '\U0001D121': 'clefs.C'}[c], 0, 0)
            el = t
            while el.parent.name == 'g' and len(el.parent.find_all(recursive=False)) == 1: el = el.parent
            el.replace_with(frag(f'<g data-clef="{line}" transform="translate({x:.2f} {y:.2f}) scale({sp})">{g}</g>').g)
    return doc
def blocks_of(slug, i):
    """The app page's blocks, in order: a coral heading keeps its table, a grey note stays with what it explains."""
    out = []
    for sec in draw_clefs(soup(slug)).select('[data-ref-page]')[i].select_one('.bk-body').find_all(recursive=False):
        kids = sec.find_all(recursive=False)
        if len(kids) == 2 and kids[0].has_attr('data-ref-sec'): out.append(('T', kids[0])); kids = kids[1].find_all(recursive=False)
        for k in kids:
            st = k.get('style', '')
            if k.name != 'svg' and not k.get_text(strip=True) and not k.find('svg'): continue          # spacers
            kind = 'H' if 'uppercase' in st and 'rgb(228, 87, 46)' in st and 'grid' not in st else 'N' if 'font-size: 12.5px' in st else 'B'
            out.append((kind, k))
    res, hold = [], None
    for kind, k in out:
        k = copy.copy(k)
        if kind == 'T': res.append(k)
        elif kind == 'H': hold = k
        elif kind == 'N' and res: 
            d = frag('<div></div>').div; p = res.pop(); d.append(p); d.append(k); res.append(d)
        else:
            if hold is not None: d = frag('<div></div>').div; d.append(hold); d.append(k); k = d; hold = None
            res.append(k)
    return res
def double_accidentals(tag):
    """Double sharps and flats in the text as outlines: the text font has none, and the music font sets them tiny and low."""
    for ch, gl, w in (('\U0001D12A', 'accidentals.doublesharp', 1.06), ('\U0001D12B', 'accidentals.flatflat', 1.75)):
        for t in tag.find_all(string=re.compile(ch)):
            col = 'currentColor'; b = N.bb(gl); h = b[3] - b[1]
            svg = (f'<svg data-acc="{gl}" viewBox="{b[0]:.2f} {-b[3]:.2f} {b[2]-b[0]:.2f} {h:.2f}" style="display:inline-block;vertical-align:{"0.12em" if "sharp" in gl else "0.1em"};'
                   f'height:{"0.5em" if "sharp" in gl else "0.85em"};width:auto;margin-left:{".06em" if "sharp" in gl else ".16em"};overflow:visible">{N.g(gl, 0, 0, col)}</svg>')
            par = t.parent
            if par.name == 'span' and t.strip() == ch: par['style'] = 'font-size:1em'; t.replace_with(frag(svg))
            else: t.replace_with(frag(html.escape(str(t)).replace(ch, svg)))
def titles_out(bl): return [b for b in bl if not b.has_attr('data-ref-sec')]

# ------------------------------------------------------------------ Notes, rests and rhythm
TABLE = [('breve', -1, 0, '8'), ('dotted semibreve', 0, 1, '6'), ('semibreve', 0, 0, '4'), ('dotted minim', 1, 1, '3'), ('minim', 1, 0, '2'), ('dotted crotchet', 2, 1, '1½'),
         ('crotchet', 2, 0, '1'), ('dotted quaver', 3, 1, '¾'), ('quaver', 3, 0, '½'), ('semiquaver', 4, 0, '¼'), ('demisemiquaver', 5, 0, '⅛'), ('hemidemisemiquaver', 6, 0, '1/16')]
def notes_rhythm():
    h = '<div><div class="nr">'
    for half in (TABLE[:6], TABLE[6:]):
        h += '<div class="op-box"><div class="op-h">Note</div><div class="op-h">Rest</div><div class="op-h">Name</div><div class="op-h">Beats</div>'
        for i, (nm, lg, dot, beats) in enumerate(half):
            kw = dict(w=8.6, top=-N.STEM.get(lg, 0) - .1 if lg > 4 else -3.3, h=(8.4 if lg == 6 else 6.4) if lg > 4 else 5.6)       # one box per row: note and rest share the staff
            l = ' l' if i == len(half) - 1 else ''; shy = nm.replace('hemidemisemi', 'hemi\u00addemi\u00adsemi\u00ad').replace('demisemi', 'demi\u00adsemi\u00ad')
            h += f'<div class="c{l}">{N.note(lg, dot, **kw)}</div><div class="c{l}">{N.rest(lg, dot, **kw)}</div><div class="c n{l}"><b>{shy}</b></div><div class="c{l}"><b class="fr">{beats}</b></div>'
        h += '</div>'
    h += ('</div><div class="op-note" style="margin-top:5px">Beats with the crotchet as one beat (2/4, 3/4, 4/4). Each plain note is half the plain note before it. '
          'A dot adds half the note’s value; a second dot adds a quarter.</div></div>')
    def mmof(k): return min(1.5, 43.5 / EX[k]['w'])
    R = [('r-tie', 'tie', 'joins two notes of the same pitch: play once, hold through both'),
         ('r-anacrusis', 'anacrusis (upbeat)', 'notes before the first full bar; the last bar is short by the same amount'),
         ('r-triplet', 'triplet', 'three notes in the time of two'),
         ('r-duplet', 'duplet', 'two notes in the time of three, in compound time'),
         ('r-groups', 'quintuplet, sextuplet', 'five, or six, notes in the time of four'),
         ('r-wholebar', 'whole-bar rest', 'the semibreve rest, centred: a silent bar in any time signature'),
         ('r-group44', 'grouping in 4/4', 'beams show the beats: one beat or two, never across the middle of the bar'),
         ('r-group68', 'grouping in 6/8', 'quavers are beamed in threes: two dotted crotchet beats'),
         ('r-syncopation', 'syncopation', 'the stress falls off the beat: here (coral) on the “and” after 1'),
         ('r-hemiola', 'hemiola', 'two bars of three felt as three bars of two (coral: each two begins)'),
         ('swing', 'swing', 'pairs of quavers played long–short, like a triplet'),
         ('r-poly', 'polyrhythm', 'two rhythms at once: here three against two')]
    h2 = '<div><div class="rs-sec">Rhythm words</div><div class="rw">'
    for k, nm, txt in R:
        pic = ex('r-swing-w', 1.5) + '<i>→</i>' + ex('r-swing-p', 1.5) if k == 'swing' else ex(k, 1.25 if k == 'r-poly' else mmof(k))
        h2 += f'<div class="op-box"><div class="pic"{" style=" + chr(34) + "align-items:flex-end" + chr(34) if k == "swing" else ""}>{pic}</div><div><b>{e(nm)}</b><br>{e(txt)}</div></div>'
    h2 += '</div><div class="op-note" style="margin-top:5px"><b style="color:#26296b;font-weight:800">rubato</b> · time stretched and then given back, for expression; the pulse always returns.</div></div>'
    sheet('rhythm', [h, h2])

# ------------------------------------------------------------------ Ornaments
def ornaments():
    mm = 1.8
    R = [('trill-s', 'trill-p', 'trill', 'the note and the one above, quickly back and forth'),
         ('trill-s', 'trillb-p', 'trill in Baroque music', 'the same sign, but it usually starts on the note above, not on the note itself'),
         ('umord-s', 'umord-p', 'upper mordent', 'the note, the one above, the note: one flick (in Bach, a short trill from the note above)'),
         ('lmord-s', 'lmord-p', 'lower mordent', 'the note, the one below, the note'),
         ('turn-s', 'turn-p', 'turn', 'above, the note, below, the note'),
         ('iturn-s', 'iturn-p', 'inverted turn', 'below, the note, above, the note'),
         ('app-s', 'app-p', 'appoggiatura', 'no slash: it leans on the beat and takes about half the main note (two-thirds of a dotted note)'),
         ('acc-s', 'acc-p', 'acciaccatura', 'a slash: crushed in, as fast as you can, just before the beat (here, the bar line)'),
         ('slide-s', 'slide-p', 'slide', 'two small notes stepping up into the main note'),
         ('arp-s', 'arp-p', 'spread chord', 'a wavy line: the notes one after another from the bottom, each one held'),
         ('trem-s', 'trem-p', 'tremolo, one note', 'slashes on the stem: the note repeated very fast'),
         ('trem2-s', 'trem2-p', 'tremolo, two notes', 'beams between two notes: they take turns, very fast')]
    h = '<div class="op-box"><div class="or"><div class="op-h">The sign</div><div class="op-h">Its name</div><div class="op-h">How it is played</div>'
    for i, (a, b, nm, t) in enumerate(R):
        l = ' class="l"' if i == len(R) - 1 else ''
        h += f'<div{l}>{ex(a, mm)}</div><div{l}><div><b>{e(nm)}</b><br>{e(t)}</div></div><div{l}>{ex(b, mm)}</div>'
    h += '</div></div>'
    n = ('<div class="op-note">All of them begin on the beat except the acciaccatura. The written-out notes show the order; the speed depends on the piece. '
         'Play an ornament in the style of its period; an edition’s footnote often writes it out.</div>')
    sheet('ornaments', [h, n])

# ------------------------------------------------------------------ Signs, two sheets
NAVY = '#26296b'
def svgbox(inner): return f'<svg viewBox="0 0 64 48" style="display:block;overflow:visible">{inner}</svg>'
def ems(names, size, cx=32, cy=24):      # a run of Emmentaler glyphs, centred in the card's box; size = px per staff space
    xs, x, lo, hi = [], 0, 9, -9
    for n in names:
        b = N.bb(n); xs.append(x); x += N.GS[n].width / N.U; lo = min(lo, b[1]); hi = max(hi, b[3])
    x0 = cx / size - x / 2; y = -(cy / size) - (lo + hi) / 2
    return f'<g transform="scale({size})">' + ''.join(N.g(n, x0 + a, y) for n, a in zip(names, xs)) + '</g>'
def sign_glyphs():
    doc = soup('signs'); gl = {c['data-ref-sign']: str(c.find('svg')) for c in doc.select('[data-ref-sign]')}
    gl['staccatissimo'] = gl['staccatissimo'].replace('M27 38 L33 38 L30 47 Z', 'M27 47 L33 47 L30 38 Z')
    gl['mezzostacc'] = ('<svg viewBox="0 0 64 48" style="display:block;overflow:visible">' + ''.join(
        f'<ellipse cx="{x}" cy="24" rx="5.6" ry="4" fill="#26296b" transform="rotate(-20 {x} 24)"></ellipse><line x1="{x+5.1}" y1="24" x2="{x+5.1}" y2="2" stroke="#26296b" stroke-width="1.6"></line>'
        f'<circle cx="{x}" cy="33" r="2.2" fill="#26296b"></circle>' for x in (20, 44)) + '<path d="M14 37 Q32 49 50 37" fill="none" stroke="#26296b" stroke-width="1.6" stroke-linecap="round"></path></svg>')
    gl['breath'] = gl['breath'].replace('x="33" y="18"', 'x="33" y="23"'); gl['gliss'] = gl['gliss'].replace('x="34" y="36"', 'x="37" y="40"')
    gl.update(new_glyphs())
    for k in ('ppp', 'pp', 'p', 'mp', 'mf', 'f', 'ff', 'fff', 'sfp', 'fp', 'rfz'): gl[k] = svgbox(ems(list(k), 9.5))
    gl['sf'] = svgbox(ems(list('sfz'), 9.5))
    gl['timesig'] = svgbox(''.join(f'<line x1="6" x2="58" y1="{12+6*i}" y2="{12+6*i}" stroke="#26296b" stroke-opacity=".5"></line>' for i in range(5)) + f'<g transform="translate(27 24) scale(6)">{N.g("three", 0, 0)}{N.g("four", 0, -2)}</g>')
    rp = gl['repeat']                                    # 1st / 2nd time bars: the end repeat sign where the two brackets meet
    bars = ('<line x1="27.6" x2="27.6" y1="18" y2="42" stroke="#26296b" stroke-width="1"></line><rect x="29.4" y="18" width="3" height="24" fill="#26296b"></rect>'
            '<circle cx="24.4" cy="27" r="1.6" fill="#26296b"></circle><circle cx="24.4" cy="33" r="1.6" fill="#26296b"></circle>')
    gl['volta'] = gl['volta'].replace('<path', bars + '<path', 1); assert bars in gl['volta']
    five = ''.join(f'<line x1="6" x2="58" y1="{16+6*i}" y2="{16+6*i}" stroke="#26296b" stroke-opacity=".5"></line>' for i in range(5))
    gl['breath'] = svgbox(five + f'<g transform="scale(13)">{N.g("scripts.rcomma", 32/13-.25, -9.5/13)}</g>')           # a comma above the top line
    gl['caesura'] = svgbox(five + f'<g transform="scale(8)">{N.g("scripts.caesura.straight", 25/8, -16/8)}</g>')         # two strokes through the top line
    for k, x in (('sharp', 'sharp'), ('flat', 'flat'), ('natural', 'natural'), ('dsharp', 'doublesharp'), ('dflat', 'flatflat')): gl[k] = svgbox(ems(['accidentals.' + x], 10))
    gl['segno'] = svgbox(ems(['scripts.segno'], 10)); gl['coda'] = svgbox(ems(['scripts.coda'], 10)); gl['fermata'] = svgbox(ems(['scripts.ufermata'], 10))
    gl['ped'] = svgbox(ems(['pedal.Ped'], 7, 22) + ems(['pedal.*'], 7, 53, 27))
    for k, x in (('mord', 'prall'), ('lmord', 'mordent'), ('turn', 'turn'), ('iturn', 'reverseturn')): gl[k] = svgbox(f'<g transform="scale(11)">{N.g("scripts." + x, 32/11, -24/11)}</g>')
    gl['trill'] = svgbox(f'<g transform="translate(16 32) scale(9)">{N.g("scripts.trill", 0, 0)}' + ''.join(N.g('scripts.trill_element', 1.6 + i, .55) for i in range(3)) + '</g>')
    return gl
def signs():                             # both sheets are written again by build3.py (19 Dec, no item twice)
    gl = sign_glyphs(); card = {c[0]: c for pg in SIGNS for _, cs in pg for c in cs}
    text = {'iturn': 'below, note, above, note', 'tremolo': card['tremolo'][3]}
    from sheets import SIGN_GROUPS
    used = []
    for slug, groups in SIGN_GROUPS.items():
        bl = []
        for name, ids in groups:
            h = f'<div><div class="rs-sec">{e(name)}</div><div class="rs-cards">'
            for cid in ids.split():
                _, g, nm, mean, _src = card[cid]; used.append(cid)
                h += f'<div class="rs-card" data-ref-sign="{cid}">{gl[cid] if cid in gl else mrs.text_glyph(g)}<div class="t"><b>{e(nm)}</b><span>: {e(mean)}</span></div></div>'
            bl.append(h + '</div></div>')
        sheet(slug, bl)
    assert sorted(used) == sorted(card), (set(card) ^ set(used))       # every sign of the old two pages once, none lost
    return len(used)

# ------------------------------------------------------------------ Words for how to play, two sheets
def words():
    n = 0
    for slug, secs in zip(('how-to-play', 'words-touch-mood'), WORDS):
        bl = []
        for name, ws in secs:
            h = f'<div><div class="rs-sec">{e(name)}</div><div class="rs-words say">'
            for w, mean, _ in ws:
                g = ('[' + SAY[w] + ']').split(' '); n += 1
                sign = f' <svg viewBox="-1.6 -1.6 3.2 1.9" style="display:inline;width:17px;height:10px">{N.g("scripts.ufermata", 0, 0)}</svg>' if w == 'fermata' else ''
                h += f'<div class="rs-w"><b>{e(w)}</b>{sign}<i> ' + ' '.join(f'<s>{e(t)}</s>' for t in g) + f'</i><span class="d">\u00a0· </span>{e(mean)}</div>'
            bl.append(h + '</div></div>')
        sheet(slug, bl)
    return n

LEDGERS = [0]
if __name__ == '__main__':
    st = titles_out(blocks_of('staff-and-notes', 0))
    for b in st:
        for x in b.find_all(string=re.compile('line [24]$')): x.replace_with(str(x).replace('line ', 'line\u00a0'))
        for sv in b.select('svg[data-ref-grand]'):        # 21 Dec: neighbouring ledger lines no longer join (15 apart, were 17 long, now 13)
            for ln in sv.find_all('line'):
                if ln.get('stroke-width') == '1.3' and ln['y1'] == ln['y2'] and float(ln['x2']) - float(ln['x1']) == 17:
                    ln['x1'] = f"{float(ln['x1']) + 2:g}"; ln['x2'] = f"{float(ln['x2']) - 2:g}"; LEDGERS[0] += 1
    assert LEDGERS[0] == 10, LEDGERS; sheet('staff-and-notes', st)
    notes_rhythm(); ornaments(); print('signs', signs(), 'words', words())
    sheet('scales-and-intervals', blocks_of('scales-and-intervals', 0)[1:], '.rs-z+.rs-z{margin-top:0}')   # the title block of Scales is the sheet's own; Intervals keeps its bar
    ev = blocks_of('scales-and-intervals', 1); row = ev[0]
    while len(row.find_all(recursive=False)) < 2: row = row.find(True)
    row['style'] = row['style'].replace('align-items: start', 'align-items: stretch')
    left = row.find_all(recursive=False)[0]; left['style'] = 'display:flex;flex-direction:column'           # both boxes end level, as on Keys (her 14 Dec)
    bx = left.find_all(recursive=False)[1]; bx['style'] = bx['style'] + ';flex:1;grid-auto-rows:1fr'
    sheet('every-scale', ev)
    sheet('chords', titles_out(blocks_of('chords', 0))); sheet('kinds-of-chords', blocks_of('chords', 1))
    ins = titles_out(blocks_of('instruments', 0))
    kb = [d for d in ins[0].find_all('div') if d.get_text().startswith('Keyboards')]; kb = min(kb, key=lambda d: -len(d.get_text())) if kb else None
    for d in ins[0].find_all('div'):
        if d.parent and 'grid' in d.parent.get('style', '') and d.get_text().startswith('Keyboards'): d['style'] = d.get('style', '') + ';grid-column:1/-1'
    sheet('instruments', ins)                 # build3.py writes Instruments again, with the ranges
    pe = titles_out(blocks_of('periods', 0))
    for d in pe[-1].find_all('div'):
        if 'padding: 5px 0px' in d.get('style', ''): d['style'] = d['style'].replace('padding: 5px 0px', 'padding: 12px 0px')
    tl = pe[0] if pe[0].name == 'svg' else pe[0].find('svg'); tl['viewbox'] = '0 0 600 52'
    for x in tl.find_all('rect'): x['height'] = '24'
    for x in tl.find_all('text'):
        if x['y'] == '33': x['y'] = '45'; x['font-size'] = '12'
        else:
            x['y'] = '21.5'; nm = x.get_text(); x['font-size'] = {'Contemporary': '9', 'Modern': '11', 'Romantic': '11.5', 'Classical': '11.5'}.get(nm, '13')
    sheet('periods', pe)
    sty = blocks_of('periods', 1); hd = sty[0].find(True); assert hd.get_text().startswith('In between'); hd.extract()   # the sheet's title says it
    sheet('styles-in-between', sty)
