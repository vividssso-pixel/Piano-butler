#!/usr/bin/env python3
"""python3 build2.py <repo root> <out dir>: second part of the one-page reference sheets (Director queue item 7 i-p, her 19 Dec 16:20-16:41).
Run after build.py into the same folder: it replaces scales-and-intervals, chords and kinds-of-chords and adds the rest."""
import sys, re, json, os
import build as B            # runs nothing (its main is guarded); same argv
from build import sheet, frag, e, soup, blocks_of, titles_out, double_accidentals, HERE, REPO
from sheets import SHEETS
EX = json.load(open(os.path.join(HERE, 'engraved2.json')))
B.EX.update(EX)
ex = B.ex
CSS2 = """
.k2{display:grid;grid-template-columns:1fr 1fr;gap:8px;grid-template-rows:auto repeat(8,1fr)}
.k2 .op-box{display:grid;grid-row:1/-1;grid-template-rows:subgrid;grid-template-columns:27.5mm minmax(0,1fr) minmax(0,1fr);gap:0 10px;align-items:center;padding:4px 10px}
.k2 .op-box>div{display:flex;flex-direction:column;justify-content:center;height:100%;border-bottom:1px solid rgba(38,41,107,.1);font-weight:800;font-size:13.5px;white-space:nowrap;padding:3px 0}.k2 .op-box>div.l{border-bottom:0}
.k2 small,.cnt{font-size:10.5px;font-weight:800;color:#c0431f}
.gt{display:grid;align-items:stretch}.gt>div{display:flex;align-items:center;border-bottom:1px solid rgba(38,41,107,.1);padding:3px 0;font-size:11.5px;line-height:1.38;min-width:0}.gt>div.l{border-bottom:0}
.gt b{font-weight:800;font-size:12.5px}.gt .v{flex-direction:column;align-items:center;justify-content:center;gap:0}.gt .v small{font-size:10px;color:rgb(109,111,156);font-weight:700}
.gt .op-h{align-items:flex-end;font-size:10.5px;padding-bottom:2px}
.rules{columns:2;column-gap:16px;font-size:11px;line-height:1.42;color:#26296b}.rules p{margin:0 0 4px;break-inside:avoid}.rules b{font-weight:800}
.ch{display:inline-flex;gap:3px;flex-wrap:wrap}.ch i{font-style:normal;font-weight:800;font-size:10px;border:1px solid #8587b0;border-radius:5px;padding:1px 5px}.ch i.s{border-color:#e4572e;color:#c0431f}
.bk{display:flex;gap:2px;width:100%}.bk i{flex:1 1 0;min-width:0;font-style:normal;font-weight:800;font-size:10px;line-height:16px;text-align:center;border-radius:3px;background:#26296b;color:#fff;white-space:nowrap}
.bk .b{background:#e4572e}.bk .c{background:#fff;color:#26296b;box-shadow:inset 0 0 0 1.2px #26296b}.bk .d{background:#c9cae2;color:#26296b}.bk .e{background:#fbe3db;color:#26296b}
.cols3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3px 12px;font-size:10.8px;line-height:1.36;color:#26296b}.cols2{grid-template-columns:repeat(2,minmax(0,1fr))}.cols3 b{font-weight:800}
.pc{display:grid;column-gap:8px;grid-template-columns:28mm minmax(0,1fr)}.pc>div{border-bottom:1px solid rgba(38,41,107,.12);padding:4px 0;font-size:10.8px;line-height:1.4}.pc>div.l{border-bottom:0}.pc b{font-weight:800}.pc .p{font-weight:900;font-size:13.5px;white-space:nowrap;line-height:1.2}.pc .p small{display:block;font-size:10.5px;color:#c0431f;font-weight:800;margin-top:2px}
.pc .k{font-weight:800;font-size:9px;letter-spacing:.05em;text-transform:uppercase;color:#c0431f;margin-right:4px}.pc .cm b{white-space:nowrap}.pc .cm span{white-space:nowrap;color:rgb(90,92,140)}
"""
def S(slug, bl, css=''): sheet(slug, bl, CSS2 + css)
def sec(t, inner): return f'<div><div class="rs-sec">{e(t)}</div>{inner}</div>'
def note(t): return f'<div class="op-note">{t}</div>'
import importlib
page_is_open = B.mrs.page_is_open

# ------------------------------------------------------------------ (i) Keys: signature | major | relative minor (her 19 Dec 17:26)
# Both boxes share the same 8 rows, so sharps and flats stand level; the flats end with an empty row (21 Dec).
def keys():
    M = [('c', 'C', 'A', ''), ('g', 'G', 'E', '1♯'), ('d', 'D', 'B', '2♯'), ('a', 'A', 'F♯', '3♯'), ('e', 'E', 'C♯', '4♯'), ('b', 'B', 'G♯', '5♯'), ('fis', 'F♯', 'D♯', '6♯'), ('cis', 'C♯', 'A♯', '7♯')]
    F = [('f', 'F', 'D', '1♭'), ('bes', 'B♭', 'G', '2♭'), ('ees', 'E♭', 'C', '3♭'), ('aes', 'A♭', 'F', '4♭'), ('des', 'D♭', 'B♭', '5♭'), ('ges', 'G♭', 'E♭', '6♭'), ('ces', 'C♭', 'A♭', '7♭')]
    linked = []
    def nm(n, mode):
        sl = 'scale-' + n[0].lower() + {'♯': '-sharp', '♭': '-flat'}.get(n[1:], '') + '-' + mode
        if page_is_open(os.path.join(REPO, 'printables', sl + '.html')):
            linked.append(sl); return f'<a class="rs-key" href="https://thepianobutler.com/printables/{sl}.html">{n} {mode}</a>'
        return f'{n} {mode}'
    def box(rows, title, cls=''):
        h = f'<div class="op-box{cls}"><div class="op-h" style="font-size:10.5px;white-space:normal;line-height:1.2">{title}</div><div class="op-h" style="font-size:10.5px">Major</div><div class="op-h" style="font-size:10.5px;white-space:normal;line-height:1.2">Relative minor</div>'
        for i, (k, M_, m_, n) in enumerate(rows):      # no count under the major name: the signature shows it (her 21 Dec 00:21)
            l = ' class="l"' if i == len(rows) - 1 else ''
            h += f'<div{l}>{ex("key-" + k, 1.3).replace("<svg ", "<svg data-k ", 1)}</div><div{l}>{nm(M_, "major")}</div><div{l}>{nm(m_, "minor")}</div>'
        return h + '</div>'
    order = ('<div class="op-box" style="display:grid;grid-template-columns:27mm 1fr 27mm 1fr;gap:10px;align-items:center;font-size:11.5px;line-height:1.45">'
             f'{ex("key-cis", 1.35)}<div><b style="font-weight:800">Sharps: F C G D A E B</b><br>Always in this order. A semitone above the last sharp is the major key.</div>'
             f'{ex("key-ces", 1.35)}<div><b style="font-weight:800">Flats: B E A D G C F</b><br>The sharps backwards. The second-last flat names the major key (one flat: F major).</div></div>')
    n = note('The relative minor shares its major’s signature; its key note is three semitones lower. Enharmonic, one key with two names: B and C♭, F♯ and G♭, C♯ and D♭ major; G♯ and A♭, D♯ and E♭, A♯ and B♭ minor.')
    S('keys', [order, '<div class="k2">' + box(M, 'Key signature: sharps') + box(F, 'Key signature: flats') + '</div>', n])
    return len(linked)

# ------------------------------------------------------------------ (j) Intervals; Scale patterns
Q = ['diminished', 'minor', 'major', 'perfect', 'augmented']
def intervals():
    from engrave2 import IV
    h = '<div class="op-box"><div class="gt" style="grid-template-columns:17mm repeat(5,minmax(0,1fr));column-gap:8px"><div class="op-h">Number</div>' + ''.join(f'<div class="op-h" style="justify-content:center">{q}</div>' for q in Q)
    for i, nm in enumerate(['unison', '2nd', '3rd', '4th', '5th', '6th', '7th', 'octave']):
        l = ' l' if i == 7 else ''
        h += f'<div class="{l}"><b>{nm}</b></div>'
        for q in Q:
            if (i + 1, q) in IV:
                s = IV[(i + 1, q)][1]; h += f'<div class="v{l}">{ex(f"iv-{i+1}-{q}", 1.6)}<small>{s} semitone{"" if s == 1 else "s"}</small></div>'
            else: h += f'<div class="v{l}" style="color:#b9bbd3">–</div>'
    h += '</div></div>'
    r = ('<div class="op-box"><div class="rules"><p><b>The number:</b> count the letters, both ends included. C to E is C D E: a 3rd. Sharps and flats never change the number.</p>'
         '<p><b>The quality:</b> count the semitones. A semitone is the very next key, a tone two semitones. To count them: the keys in between, plus one.</p>'
         '<p>Unisons, 4ths, 5ths and octaves are perfect; 2nds, 3rds, 6ths and 7ths are major or minor.</p>'
         '<p><b>Augmented:</b> a semitone wider than major or perfect. <b>Diminished:</b> a semitone narrower than minor or perfect.</p>'
         '<p>In a minor key (the harmonic minor), above the tonic: the 3rd and 6th are minor, the 7th major.</p>'
         '<p><b>Upside down:</b> the numbers add to 9; major and minor swap, augmented and diminished swap, perfect stays perfect.</p></div></div>')
    S('intervals', [h, r])
def patterns():
    from engrave2 import PAT
    R = [('major', 'major', 'the pattern to know first'), ('natural', 'natural minor', 'the notes of its relative major'), ('harmonic', 'harmonic minor', 'the 7th raised: a gap of a tone and a half before it'),
         ('melodic', 'melodic minor, going up', 'the 6th and 7th raised; coming down, the natural minor'), ('chromatic', 'chromatic', 'every key, black and white: twelve semitones'),
         ('pent', 'pentatonic', 'five notes: the black keys, from G♭'), ('lydian', 'Lydian mode', 'the major with its 4th raised')]
    h = '<div class="op-box"><div class="gt" style="grid-template-columns:minmax(0,1fr) 78mm;column-gap:14px"><div class="op-h">Scale · its steps</div><div class="op-h">From C (the pentatonic from G♭)</div>'
    nm = {1: 'S', 2: 'T', 3: 'T+S'}
    for i, (k, n, t) in enumerate(R):
        l = ' class="l"' if i == len(R) - 1 else ''
        steps = PAT[k][1]
        ch = '<span class="ch"><i class="s">S</i><i style="border:0;padding:1px 0">× 12</i></span>' if k == 'chromatic' else '<span class="ch">' + ''.join(f'<i{" class=s" if x == 1 else ""}>{nm[x]}</i>' for x in steps) + '</span>'
        h += f'<div{l}><div><b>{n}</b><br>{t}<div style="margin-top:4px">{ch}</div></div></div><div{l}>{ex("sc-" + k, min(2, 76 / EX["sc-" + k]["w"]))}</div>'
    h += '</div></div>'
    S('scales-and-intervals', [h, note('T = tone (two semitones) · S = semitone (the very next key) · T+S = a tone and a semitone, three semitones. Every pattern works from any note.')])

# ------------------------------------------------------------------ (k) Chords, three sheets
def chords():
    D = [('I', 'tonic', 'major', 'C', 'i', 'minor', 'Am'), ('ii', 'supertonic', 'minor', 'Dm', 'ii°', 'diminished', 'B°'), ('iii', 'mediant', 'minor', 'Em', 'III+', 'augmented', 'C+'),
         ('IV', 'subdominant', 'major', 'F', 'iv', 'minor', 'Dm'), ('V', 'dominant', 'major', 'G', 'V', 'major', 'E'), ('vi', 'submediant', 'minor', 'Am', 'VI', 'major', 'F'), ('vii°', 'leading note', 'diminished', 'B°', 'vii°', 'diminished', 'G♯°')]
    a = sec('In a major key: C major', f'<div class="op-box" style="display:flex;justify-content:center;padding:8px">{ex("deg-major", 3)}</div>')
    b = sec('In a minor key: A minor, the harmonic minor', f'<div class="op-box" style="display:flex;justify-content:center;padding:8px">{ex("deg-minor", 3)}</div>')
    h = '<div class="op-box"><div class="gt" style="grid-template-columns:1.25fr .6fr 1fr .6fr .7fr 1fr .6fr;column-gap:8px">' + ''.join(f'<div class="op-h">{x}</div>' for x in ('Name', 'Major', 'Its chord', 'In C', 'Minor', 'Its chord', '<span>In <span style="text-transform:none">Am</span></span>'))
    for i, (n1, nm, k1, c1, n2, k2, c2) in enumerate(D):
        l = ' class="l"' if i == 6 else ''; st = ' style="color:#c0431f"' if i in (0, 3, 4) else ''
        h += f'<div{l}><b>{nm}</b></div><div{l}><b{st}>{n1}</b></div><div{l}>{k1}</div><div{l}>{c1}</div><div{l}><b{st}>{n2}</b></div><div{l}>{k2}</div><div{l}>{c2}</div>'
    h += '</div></div>'
    r = ('<div class="op-box"><div class="rules"><p><b>The numeral</b> is the note of the scale the chord stands on: capitals are major, small numerals minor, ° diminished, + augmented.</p>'
         '<p><b>I, IV and V</b> (in coral) are the primary triads: between them they hold every note of the scale.</p>'
         '<p><b>In a minor key</b> the raised 7th (here G♯) makes V major, III augmented and vii diminished.</p><p>The same kinds in the same places in every key.</p></div></div>')
    S('chords', [a, b, h, r])
    # inversions and figured bass
    bx = lambda t, pic, txt: f'<div class="op-box" style="display:flex;flex-direction:column;align-items:center;gap:4px;padding:6px 8px;font-size:10.8px;line-height:1.38;text-align:center"><b style="font-weight:800;font-size:12px">{t}</b>{pic}<div>{txt}</div></div>'
    top = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">'
           + bx('A triad: C major', ex('inv', 1.9), 'In the bass, a: the root (root position)<br>b: the 3rd (first inversion)<br>c: the 5th (second inversion)')
           + bx('The dominant 7th of C: V7', ex('v7', 1.75), 'In the bass, a: the root · b: the 3rd<br>c: the 5th · d: the 7th')
           + bx('The cadential 6-4', ex('cad64', 1.35), 'Ic before V: it leans on the dominant,<br>then V takes us home to I')
           + bx('The diminished 7th', ex('dim7', 1.9), 'Built on the leading note: in C major B D F A♭, with the A♭ borrowed from C minor. It leads to I.') + '</div>')
    FB = [('53', '5 3', 'root position (often no figures at all)', 'G B D'), ('6', '6', 'first inversion (6\u00a03)', 'B D G'), ('64', '6 4', 'second inversion', 'D G B'), ('7', '7', 'a 7th chord, root position', 'G B D F'),
          ('65', '6 5', '7th chord, first inversion', 'B D F G'), ('43', '4 3', '7th chord, second inversion', 'D F G B'), ('42', '4 2', '7th chord, third inversion (or just 2)', 'F G B D'), ('acc', '♯', 'alone, it changes the 3rd above the bass: ♯ up, ♭ down, ♮ natural', 'D F♯ A')]
    h = '<div class="op-box"><div class="gt" style="grid-template-columns:14mm minmax(0,1fr) 26mm 14mm minmax(0,1fr) 26mm;column-gap:8px">' + ('<div class="op-h">Figures</div><div class="op-h">Means</div><div class="op-h">The chord</div>' * 2)
    for i in range(4):
        l = ' class="l"' if i == 3 else ''
        for k, f, t, ns in (FB[i], FB[i + 4]):
            fig = '<br>'.join(f.split()); h += f'<div{l}><b style="font-size:14px;line-height:1.05">{fig}</b></div><div{l}><div>{t}<br><span style="color:rgb(109,111,156);font-weight:700;font-size:10.5px">{ns}</span></div></div><div{l}>{ex("fb-" + k, 1.45)}</div>'
    h += '</div></div>'
    S('inversions', [sec('Inversions: the same notes, a different one in the bass', top), sec('Figured bass: the numbers under the bass', h),
                     note('Count the letters up from the bass; the bass is 1. The coral note is the root: to find it, put the letters in 3rds (every other letter), and it is the lowest.')])
    SY = [('maj', 'major', 'C', 'M3 · P5', 'C E G'), ('min', 'minor', 'Cm', 'm3 · P5', 'C E♭ G'), ('dim', 'diminished', 'C°', 'm3 · d5', 'C E♭ G♭'), ('aug', 'augmented', 'C+', 'M3 · A5', 'C E G♯'),
          ('7', 'dominant 7th', 'C7', 'M3 · P5 · m7', 'C E G B♭'), ('maj7', 'major 7th', 'Cmaj7', 'M3 · P5 · M7', 'C E G B'), ('m7', 'minor 7th', 'Cm7', 'm3 · P5 · m7', 'C E♭ G B♭'),
          ('hd7', 'half-diminished', 'Cm7♭5 (Cø7)', 'm3 · d5 · m7', 'C E♭ G♭ B♭'), ('d7', 'diminished 7th', 'C°7', 'm3 · d5 · d7', 'C E♭ G♭ B\U0001D12B'), ('6', 'major 6th (added 6th)', 'C6', 'M3 · P5 · M6', 'C E G A'), ('m6', 'minor 6th', 'Cm6', 'm3 · P5 · M6', 'C E♭ G A')]
    h = '<div class="op-box"><div class="gt" style="grid-template-columns:24mm minmax(0,1.35fr) minmax(0,1fr) minmax(0,1fr) minmax(0,1fr);column-gap:10px">' + ''.join(f'<div class="op-h">{x}</div>' for x in ('On C', 'Kind of chord', 'Symbol', 'From the root', 'Notes'))
    for i, (k, n, s, iv, ns) in enumerate(SY):
        l = ' class="l"' if i == 10 else ''; h += f'<div{l}>{ex("sy-" + k, 1.5)}</div><div{l}><b>{n}</b></div><div{l}><b style="color:#c0431f;font-size:13.5px">{s}</b></div><div{l}>{iv}</div><div{l}>{ns}</div>'
    h += '</div></div>'
    S('kinds-of-chords', [frag(h).div, note('M major, m minor, P perfect, A augmented, d diminished: each counted from the root. 9, 11 and 13 are the 2nd, 4th and 6th an octave higher; in an 11th chord the 3rd is often left out, in a 13th the 11th.')])

# ------------------------------------------------------------------ (n) Form; Texture
def bk(*bs):                       # ('A','a'), width
    return '<div class="bk">' + ''.join(f'<i class="{c}" style="flex-grow:{w}">{t}</i>' for t, c, w in bs) + '</div>'
def form():
    a, b, c, d = 'a', 'b', 'c', 'd'; s = lambda seq: bk(*[(t, {'A': a, 'B': b, 'C': c, 'D': d}[t[0]], 1) for t in seq.split()])
    R = [('binary', 'two halves, each often repeated; the first often moves to a new key, the second comes home', bk(('A', a, 1), ('B', b, 1))),
         ('rounded binary', 'binary whose second half ends with the opening tune again', bk(('A', a, 2), ('B', b, 1), ('A′', a, 1))),
         ('ternary', 'a contrasting middle, then the first part again', s('A B A')),
         ('minuet and trio', 'two dances; the minuet is played again after the trio', bk(('minuet', a, 1), ('trio', b, 1), ('minuet', a, 1))),
         ('scherzo and trio', 'the same plan, usually faster and more playful', bk(('scherzo', a, 1), ('trio', b, 1), ('scherzo', a, 1))),
         ('da capo aria', 'a song in three parts; the singer decorates the second A', bk(('A', a, 1), ('B', b, 1), ('A decorated', a, 1))),
         ('rondo', 'a refrain that keeps coming back between episodes', s('A B A C A')),
         ('sonata-rondo', 'a rondo whose B returns in the home key, as in sonata form', s('A B A C A B A')),
         ('arch form', 'the sections come back in mirror order', s('A B C B A')),
         ('theme and variations', 'a theme, then new versions of it', s('A A¹ A² A³')),
         ('ground bass, passacaglia, chaconne', 'a short bass line or set of chords repeats while the music above it changes', '<div style="width:100%">' + bk(('new 1', b, 1), ('new 2', c, 1), ('new 3', d, 1), ('new 4', 'e', 1)) + '<div style="height:2px"></div>' + bk(*[('bass', a, 1)] * 4) + '</div>'),
         ('ritornello', 'the full group’s theme keeps returning, often shortened, between solos', bk(('all', a, 1.2), ('solo', c, 1), ('all', a, .8), ('solo', c, 1), ('all', a, 1))),
         ('fugue', 'the voices enter one by one with the subject (the 2nd entry, the answer, is usually in the dominant); episodes come between', '<div class="fg" style="width:100%">' + bk(('subject', a, 1), ('goes on', c, 2), ('episode', d, 1), ('subject', a, 1)) + bk(('', 'n', 1), ('answer', a, 1), ('goes on', c, 1), ('episode', d, 1), ('goes on', c, 1)) + bk(('', 'n', 2), ('subject', a, 1), ('episode', d, 1), ('goes on', c, 1)) + '</div>'),
         ('strophic', 'the same music for every verse', s('A A A')),
         ('through-composed', 'new music all the way through', s('A B C D')),
         ('32-bar song', 'four phrases of eight bars; B is the bridge', s('A A B A')),
         ('verse and chorus', 'the chorus words stay the same', bk(('verse', a, 1), ('chorus', b, 1), ('verse', a, 1), ('chorus', b, 1))),
         ('12-bar blues', 'twelve bars on three chords, again and again', bk(*[(x, {'I': a, 'IV': d, 'V': b}[x], 1) for x in 'I I I I IV IV I I V IV I I'.split()]))]
    h = '<div class="op-box"><div class="gt fm" style="grid-template-columns:minmax(0,1fr) 78mm;column-gap:12px">'
    for i, (n, t, p) in enumerate(R):
        l = ' class="l"' if i == len(R) - 1 else ''; h += f'<div{l}><span><b>{n}</b> · {t}</span></div><div{l}>{p}</div>'
    h += '</div></div>'
    sf = sec('Sonata form, in detail', '<div class="op-box" style="padding:6px 10px"><div class="bk" style="gap:6px;align-items:flex-end;font-size:10.5px;line-height:1.35;color:#26296b">'
        '<div style="flex:4.8"><b style="font-weight:800">exposition</b>: two subjects, two keys; often repeated' + bk(('1st subject', a, 1.25), ('transition', c, 1.1), ('2nd subject', b, 1.35), ('codetta', d, .9)) + '</div>'
        '<div style="flex:2.1"><b style="font-weight:800">development</b>: the themes taken apart' + bk(('through new keys', c, 1)) + '</div>'
        '<div style="flex:4"><b style="font-weight:800">recapitulation</b>: both subjects in the home key' + bk(('1st subject', a, 1.2), ('transition', c, 1.1), ('2nd subject', b, 1.2)) + '</div>'
        '<div style="flex:.9"><b style="font-weight:800">coda</b>' + bk(('ending', d, 1)) + '</div></div></div>')
    P = [('introduction', 'music before the main tune'), ('motif', 'a short idea of a few notes that comes back'), ('phrase', 'a musical sentence, often four bars'), ('period', 'two phrases, question and answer'), ('sequence', 'the same shape, starting higher or lower'),
         ('episode', 'music between returns of the main idea'), ('link, transition', 'joins one section to the next'), ('bridge', 'in a song, the contrasting middle'), ('codetta, coda', 'the ending of a section, of the whole piece')]
    pt = sec('The parts of a piece', '<div class="op-box cols3" style="display:grid;padding:6px 10px">' + ''.join(f'<div><b>{n}</b> · {t}</div>' for n, t in P) + '</div>')
    S('form', [h, sf, pt, note('Same music, same letter; new music, the next letter; a little changed, a small number or mark (A¹, A′). In each plan, the same colour is the same music.')], '.fg .bk+.bk{margin-top:1.5px}.fg .bk i{font-size:8.5px;line-height:11px}.bk .n{background:none}.gt.fm>div{padding:2.5px 0;font-size:10.8px;line-height:1.32}.gt.fm b{font-size:11.8px}')
def texture():
    R = [('tx-mono', 'monophonic', 'one line alone, or the same line in octaves'), ('tx-homo', 'homophonic', 'a tune with chords underneath'), ('tx-chordal', 'chordal', 'a kind of homophonic: every part moves together, like a hymn'),
         ('tx-alberti', 'melody and accompaniment', 'also homophonic: the tune on top, a pattern underneath; here an Alberti bass: low, high, middle, high'), ('tx-poly', 'polyphonic (counterpoint)', 'two or more lines, each a tune of its own'),
         ('tx-imit', 'imitation, canon', 'one voice copies another a little later: here the left hand plays the whole tune again, one bar behind'), ('tx-hetero', 'heterophonic', 'versions of one tune at the same time: here one plain, one decorated')]
    h = '<div class="op-box"><div class="gt" style="grid-template-columns:minmax(0,1fr) 100mm;column-gap:14px">'
    for i, (k, n, t) in enumerate(R):
        l = ' class="l"' if i == 6 else ''; h += f'<div{l}><div><b style="font-size:14px">{n}</b><br>{t}</div></div><div{l}>{ex(k, min(1.7, 98 / EX[k]["w"]))}</div>'
    S('texture', [h + '</div></div>', note('Texture: how many lines sound at once, and how they fit together. One piece often uses several.')], '.gt>div{padding:5px 0;font-size:12px}')

# ------------------------------------------------------------------ (o) Kinds of pieces
def kinds():
    K = [('sonata', 'a work for one or two players, usually in several movements', 'first movement: sonata form'), ('sonatina', 'a small, light sonata', 'as a sonata, shorter'), ('concerto', 'a soloist with an orchestra', 'three movements'),
         ('suite, partita', 'a set of dances', 'dances in binary form'), ('prelude', 'an opening piece, or a short free one', 'free'), ('fugue', 'one subject, taken up by each voice in turn', 'subject and episodes'), ('invention', 'a short piece in two-part counterpoint', ''),
         ('toccata', 'a brilliant piece for the fingers', 'free'), ('variations', 'one tune in many new versions', 'theme and variations'), ('étude', 'a study of one technique', ''), ('nocturne', 'a night piece: a singing tune over broken chords', 'often ternary'),
         ('berceuse, lullaby', 'a cradle song over a rocking left hand', ''), ('barcarolle', 'a boat song, rocking in 6/8 or 12/8', ''), ('ballade', 'a long piece that seems to tell a story', ''), ('scherzo', 'a quick, playful piece or movement', 'scherzo and trio'),
         ('impromptu', 'as if made up on the spot', 'often ternary'), ('fantasia, rhapsody', 'free in form, full of changes', 'free'), ('song without words', 'a song for the piano alone', ''), ('romance', 'a tender, songlike piece', ''),
         ('bagatelle, album leaf', 'a short, light piece', ''), ('character piece', 'one mood or picture, often with a title', ''), ('march', 'music to walk to, in two or four', 'often with a trio'), ('ragtime', 'a syncopated tune over a steady left hand', '')]
    h = '<div class="op-box"><div class="gt kd" style="grid-template-columns:36mm minmax(0,1fr) 44mm;column-gap:10px"><div class="op-h">Called</div><div class="op-h">What it is</div><div class="op-h">Usually in</div>'
    for i, (n, t, f) in enumerate(K):
        l = ' class="l"' if i == len(K) - 1 else ''; h += f'<div{l}><b>{n}</b></div><div{l}>{t}</div><div{l} >{f}</div>'
    h += '</div></div>'
    D = [('allemande', '4/4', 'moderate and flowing, from a short upbeat'), ('courante', '3/4 or 3/2', '“running”: quick in 3/4 (Italian), grander in 3/2 (French)'), ('sarabande', '3/4 or 3/2', 'slow, leaning on the second beat'), ('gigue', '6/8, 12/8, 3/8', 'fast and skipping; ends the suite'),
         ('minuet', '3/4', 'graceful, not too fast'), ('gavotte', '2/2 or 4/4', 'starts halfway through the bar'), ('bourrée', '2/2', 'quick, from a one-crotchet upbeat'), ('passepied', '3/8', 'like a quick minuet'), ('siciliano', '6/8, 12/8', 'slow, with a dotted, swaying rhythm'),
         ('polonaise', '3/4', 'a stately Polish dance'), ('mazurka', '3/4', 'Polish, leaning on beat 2 or 3'), ('waltz', '3/4', 'felt one in a bar'), ('polka', '2/4', 'a lively dance from Bohemia'), ('tarantella', '6/8', 'a very fast dance from Italy'), ('habanera', '2/4', 'from Cuba, over a dotted bass'), ('tango', '2/4 or 4/4', 'from Argentina, with off-beat accents')]
    d = sec('Dances', '<div class="op-box cols3 cols2" style="display:grid;padding:6px 10px;gap:2.5px 16px">' + ''.join(f'<div><b>{n}</b> <span class="cnt">{ts}</span> · {t}</div>' for n, ts, t in D) + '</div>')
    S('kinds-of-pieces', [h, d, note('A suite is usually allemande, courante, sarabande and gigue, with others added before the gigue. “Usually in” names the plan the piece most often has (see the Form sheet); a blank means no one plan.')], '.gt.kd>div{padding:2.5px 0;font-size:11px;line-height:1.32}.gt.kd b{font-size:11.8px}')
    return len(K), len(D)

# ------------------------------------------------------------------ (p) Periods and composers
PER = [('Renaissance', '1400–1600', 'several voices weaving together, each one a real tune (polyphony)', 'light and clear; let every voice sing', [('Tallis', 'c. 1505–1585'), ('Palestrina', 'c. 1525–1594'), ('Byrd', 'c. 1540–1623')]),
 ('Baroque', '1600–1750', 'independent lines at once (counterpoint); loud or soft in blocks; a steady beat', 'clear, often detached fingers; little or no pedal; trills usually from the note above', [('Purcell', '1659–1695'), ('F. Couperin', '1668–1733'), ('Vivaldi', '1678–1741'), ('Handel', '1685–1759'), ('J. S. Bach', '1685–1750'), ('D. Scarlatti', '1685–1757')]),
 ('Classical', '1750–1820', 'a clear tune with a light accompaniment, such as the Alberti bass; tidy four-bar phrases', 'light and even; the left hand quiet under the tune; short slurs; careful pedal; steady time', [('Haydn', '1732–1809'), ('Clementi', '1752–1832'), ('Mozart', '1756–1791'), ('Beethoven', '1770–1827')]),
 ('Romantic', '1820–1900', 'long, singing melodies full of feeling; rich chords; from very soft to very loud', 'a deep legato; rubato; rich pedal', [('Schubert', '1797–1828'), ('Mendelssohn', '1809–1847'), ('Chopin', '1810–1849'), ('R. Schumann', '1810–1856'), ('Liszt', '1811–1886'), ('C. Schumann', '1819–1896'), ('Brahms', '1833–1897'), ('Tchaikovsky', '1840–1893'), ('Grieg', '1843–1907'), ('Rachmaninoff', '1873–1943')]),
 ('Modern', '1900–1950', 'new scales and chords, surprising rhythms, and sometimes no home key at all', 'pedal and time as marked; touch for colour in Debussy and Ravel; strong, exact rhythm in Bartók and Prokofiev', [('Debussy', '1862–1918'), ('Joplin', 'c. 1868–1917'), ('Ravel', '1875–1937'), ('Bartók', '1881–1945'), ('Prokofiev', '1891–1953'), ('Shostakovich', '1906–1975')]),
 ('Contemporary', '1950–today', 'anything goes: silence, chance, patterns that repeat, everyday noises', 'follow the score’s own instructions', [('Messiaen', '1908–1992'), ('Cage', '1912–1992'), ('Sculthorpe', '1929–2014'), ('Pärt', 'b. 1935'), ('Reich', 'b. 1936'), ('Glass', 'b. 1937'), ('Kats-Chernin', 'b. 1957')])]
def periods():
    X = lambda y: (y - 1400) * 600 / 630
    def row(items, y, h, fs, lab):
        o = ''
        for i, (a0, b0, t, *fs2) in enumerate(items):
            x, w = X(a0), X(b0) - X(a0)
            o += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{"rgba(38,41,107,.12)" if (i + lab) % 2 == 0 else "#fff"}" stroke="#26296b"></rect>'
            f_ = fs2[0] if fs2 else fs; ls = t.split('|')
            for j, q in enumerate(ls): o += f'<text x="{x+w/2:.1f}" y="{y + h/2 + f_*.36 + (j - (len(ls)-1)/2) * f_*1.05:.1f}" font-size="{f_}" font-weight="800" text-anchor="middle" fill="#26296b">{q}</text>'
        return o
    tl = ('<svg viewBox="0 0 602 78" style="display:block;width:100%">'
        + row([(1400, 1600, 'Renaissance'), (1600, 1750, 'Baroque'), (1750, 1820, 'Classical'), (1820, 1900, 'Romantic'), (1900, 1950, 'Modern', 10.5), (1950, 2030, 'Contemporary', 9.6)], 1, 22, 12, 0)
        + ''.join(f'<text x="{X(y)+1:.1f}" y="36" font-size="10.5" font-weight="900" fill="#c0431f">{y}</text>' for y in (1400, 1600, 1750, 1820, 1900, 1950))
        + row([(1400, 1770, 'organ · clavichord · harpsichord'), (1770, 1830, 'fortepiano', 9.5), (1830, 1880, 'the piano|grows', 8.8), (1880, 2030, 'the modern grand piano', 11)], 42, 22, 11, 1)
        + '<text x="1" y="75" font-size="9" font-weight="700" fill="rgb(109,111,156)">The keyboard of each time. New instruments and old ones overlapped for years.</text></svg>')
    h = '<div class="op-box"><div class="pc">'
    for i, (n, y, snd, pl, cs) in enumerate(PER):
        l = ' class="l"' if i == 5 else ''
        yr = lambda s: int(re.search(r'\d{4}', s).group()); assert [yr(c[1]) for c in cs] == sorted(yr(c[1]) for c in cs), n
        h += (f'<div{l}><div class="p">{n}<small>{y}</small></div></div><div{l}><div><span class="k">The sound</span>{snd}</div><div><span class="k">At the piano</span>{pl}</div>'
              '<div class="cm"><span class="k" style="color:#c0431f">Composers</span>' + '<span style="color:inherit"> ·</span> '.join(f'<span style="white-space:nowrap;color:inherit"><b>{a_}</b> <span>{b_}</span></span>' for a_, b_ in cs) + '</div></div>')
    S('periods', [tl, h + '</div></div>', note('Composers are in order of birth, a few of those pianists meet most. The dates are a guide: styles overlap, Beethoven and Schubert stand between two periods, and some books count everything from 1900 as Modern.')])
    return sum(len(p[4]) for p in PER)

if __name__ == '__main__':
    print('keys: links to open key pages', keys()); intervals(); patterns(); chords(); form(); texture(); print('kinds, dances', kinds()); print('composers', periods())
