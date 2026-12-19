#!/usr/bin/env python3
"""python3 build3.py <repo root> <out dir>: no item twice (her 19 Dec 17:11 "겹치는 거 없이?"). Run after build.py and build2.py into the same folder:
it writes again the sheets that gave an entry away to its home sheet, with more of their own subject in the space. The list: overlap.md."""
import os, json
import build2 as T                       # its main is guarded
from build2 import S, sec, note, e, B, HERE, bk
from build import N, svgbox, ems, WORDS, SAY, SIGNS
EX = json.load(open(os.path.join(HERE, 'engraved3.json'))); B.EX.update(EX); ex = B.ex
P = lambda t: note(t)
NAVY, CORAL = '#26296b', '#e4572e'

# ------------------------------------------------------------------ Signs, two sheets
CARD = {c[0]: c for pg in SIGNS for _, cs in pg for c in cs}
def two(a, b): return svgbox(''.join(f'<text x="32" y="{y}" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-weight="900" font-size="15" fill="{NAVY}">{t}</text>' for t, y in ((a, 21), (b, 39))))
FIVE = ''.join(f'<line x1="6" x2="58" y1="{12+6*i}" y2="{12+6*i}" stroke="{NAVY}" stroke-opacity=".5"></line>' for i in range(5))
NEW = {  # not in the Handbook: standard signs
 'percent': (svgbox(FIVE + f'<line x1="8" x2="8" y1="12" y2="36" stroke="{NAVY}"></line><line x1="56" x2="56" y1="12" y2="36" stroke="{NAVY}"></line><path d="M25 32 L39 16" stroke="{NAVY}" stroke-width="3.4"></path><circle cx="25" cy="20.5" r="2" fill="{NAVY}"></circle><circle cx="39" cy="27.5" r="2" fill="{NAVY}"></circle>'),
             'repeat the bar', 'play the bar before once more'),
 'dsfine': (two('D.S.', 'al Fine'), 'D.S. al Fine', 'go back to the segno, then stop at Fine'),
 'caution': (svgbox(ems(['accidentals.leftparen', 'accidentals.natural', 'accidentals.rightparen'], 10)), 'reminder', 'an accidental in brackets only reminds you: the note would be so without it'),
 'marcato_': (svgbox(f'<ellipse cx="32" cy="25" rx="5.6" ry="4" fill="{NAVY}" transform="rotate(-20 32 25)"></ellipse><line x1="26.9" x2="26.9" y1="26" y2="48" stroke="{NAVY}" stroke-width="1.6"></line><path d="M26 15 L32 3 L38 15" fill="none" stroke="{NAVY}" stroke-width="2"></path>'), 'marcato roof', 'a bigger accent, with a small gap after it'),
 'pedch': (svgbox(ems(['pedal.*'], 7, 14, 27) + ems(['pedal.Ped'], 7, 42)), '✱ Ped.', 'up and straight down again: a clean change of pedal'),
}
def cards(name, ids, over={}):
    h = f'<div><div class="rs-sec">{e(name)}</div><div class="rs-cards">'
    for cid in ids.split():
        if cid in NEW: g, nm, t = NEW[cid]
        else: _, gg, nm, t, _s = CARD[cid]; g = GL[cid] if cid in GL else B.mrs.text_glyph(gg)
        nm, t = over.get(cid, (nm, t))
        h += f'<div class="rs-card" data-ref-sign="{cid.strip("_")}">{g}<div class="t"><b>{e(nm)}</b><span>: {e(t)}</span></div></div>'
    return h + '</div></div>'
def road(bars, marks, order, title):
    """A row of numbered bars with the signs over it, and under it the bars in the order they are played."""
    n = len(bars); W, x0 = 300, 4; w = (W - 2 * x0) / n; o = ''
    for i in range(5): o += f'<line x1="{x0}" x2="{W-x0}" y1="{26+4*i}" y2="{26+4*i}" stroke="{NAVY}" stroke-opacity=".45" stroke-width=".7"></line>'
    for i, b in enumerate(bars):
        o += f'<line x1="{x0+w*i}" x2="{x0+w*i}" y1="26" y2="42" stroke="{NAVY}"></line><rect x="{x0+w*(i+.5)-6}" y="27.5" width="12" height="13" fill="#fff"></rect><text x="{x0+w*(i+.5)}" y="38" font-size="11" font-weight="800" text-anchor="middle" fill="{NAVY}">{b}</text>'
    X = lambda p: x0 + w * p
    o += f'<line x1="{X(n)-4}" x2="{X(n)-4}" y1="26" y2="42" stroke="{NAVY}"></line><rect x="{X(n)-2.4}" y="26" width="2.4" height="16" fill="{NAVY}"></rect>' if marks.get('final', 1) else ''
    for p, k in marks['at']:
        x = X(p)
        if k in ('segno', 'coda'): o += f'<g transform="translate({x} 16) scale(4.4)">{N.g("scripts." + k, 0, 0)}</g>'
        elif k == 'start': o += f'<rect x="{x}" y="26" width="2.6" height="16" fill="{NAVY}"></rect><line x1="{x+4.4}" x2="{x+4.4}" y1="26" y2="42" stroke="{NAVY}"></line><circle cx="{x+7}" cy="32" r="1.2" fill="{NAVY}"></circle><circle cx="{x+7}" cy="36" r="1.2" fill="{NAVY}"></circle>'
        elif k == 'end': o += f'<rect x="{x-2.6}" y="26" width="2.6" height="16" fill="{NAVY}"></rect><line x1="{x-4.4}" x2="{x-4.4}" y1="26" y2="42" stroke="{NAVY}"></line><circle cx="{x-7}" cy="32" r="1.2" fill="{NAVY}"></circle><circle cx="{x-7}" cy="36" r="1.2" fill="{NAVY}"></circle>'
        elif k == 'double': o += f'<line x1="{x-2.5}" x2="{x-2.5}" y1="26" y2="42" stroke="{NAVY}"></line>'
        elif k[0] == '[': o += f'<path d="M{x+1} 23 V13 H{x+w-2}{" V23" if k == "[1." else ""}" fill="none" stroke="{NAVY}"></path><text x="{x+5}" y="22" font-size="8.5" font-weight="800" fill="{NAVY}">{k[1:]}</text>'
        else: o += f'<text x="{x}" y="20" font-size="9.5" font-weight="900" font-style="italic" font-family="Georgia, serif" text-anchor="end" fill="{NAVY}">{k}</text>'
    ch = '<span class="ch" style="gap:1.5px;flex-wrap:nowrap">' + '<i style="border:0;padding:1px 0;color:#c0431f">→</i>'.join(''.join(f'<i style="padding:1px 3.6px">{b}</i>' for b in g.split()) for g in order) + '</span>'
    return f'<div class="op-box" style="padding:6px 10px"><div style="font-size:11.5px;font-weight:800">{title}</div><svg viewBox="0 4 300 42" style="display:block;width:100%">{o}</svg><div style="font-size:10.5px;display:flex;gap:6px;align-items:center;margin-top:3px"><b style="color:rgb(109,111,156);font-weight:800;white-space:nowrap">You play</b>{ch}</div></div>'
def signs():
    r1 = road('12345', dict(at=[(0, 'start'), (3, '[1.'), (4, 'end'), (4, '[2.')]), ['1 2 3 4', '1 2 3 5'], 'A repeat with 1st and 2nd time bars')
    r2 = road('12345678', dict(at=[(4, 'Fine'), (4, 'double'), (8, 'D.C. al Fine')]), ['1 2 3 4 5 6 7 8', '1 2 3 4'], 'D.C. al Fine')
    r3 = road('12345678', dict(at=[(1.14, 'segno'), (4, 'To Coda'), (6, 'D.S. al Coda'), (6, 'double'), (6.4, 'coda')]), ['1 2 3 4 5 6', '2 3 4', '7 8'], 'D.S. al Coda')
    acc = f'<div class="op-box" style="padding:6px 10px"><div style="font-size:11.5px;font-weight:800">How long an accidental lasts</div><div style="display:flex;justify-content:center;margin:1px 0 5px">{ex("acc-bar", 1.95)}</div><div style="font-size:10.5px;line-height:1.35">To the end of its bar, on that line or space only. After the bar line the sharp is gone, unless the note is tied over.</div></div>'
    g = f'<div><div class="rs-sec">In the score, and the bars in the order you play them</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">{r1}{r2}{r3}{acc}</div></div>'
    S('signs', [cards('Staff and bars', 'staff brace bar dbar fbar multirest'), cards('Repeats', 'repeat volta percent'), cards('Finding your way', 'dc dcfine fine ds dsfine dscoda segno tocoda coda'),
                cards('Sharps and flats', 'sharp flat natural dsharp dflat caution'), g,
                P('On their own sheets: the clefs and octave signs (The staff and the clefs), ties and triplets (Notes, rests and rhythm), time signatures, key signatures, ornaments.')])
    # ---- loud, soft, touch, pedals: the sign and what the hand does; the Italian word, its meaning and how to say it are on the Words sheets
    L = ['ppp', 'pp', 'p', 'mp', 'mf', 'f', 'ff', 'fff']
    strip = ('<div><div class="rs-sec">Loud and soft</div><div class="op-box" style="padding:7px 10px 5px"><div style="display:grid;grid-template-columns:repeat(8,1fr);align-items:center">'
             + ''.join(f'<div data-ref-sign="{k}" style="display:flex;justify-content:center"><svg viewBox="0 0 64 34" style="width:58px;overflow:visible">{ems(list(k), 10.5, 32, 17)}</svg></div>' for k in L)
             + f'</div><svg viewBox="0 0 600 13" style="display:block;width:100%;margin-top:3px"><path d="M2 6.5 L598 1 M2 6.5 L598 12" stroke="{CORAL}" stroke-width="1.3" fill="none"></path></svg>'
             '<div style="display:flex;justify-content:space-between;font-size:10.5px;font-weight:800"><span>the softest</span><span>the loudest</span></div></div></div>')
    over = {'cresc': ('opening hairpin', 'louder from its point to its open end'), 'dim': ('closing hairpin', 'softer from its open end to its point'), 'sf': ('sfz, sf', 'this one note much stronger than its neighbours'),
            'sfp': ('sfp', 'strike, then drop to soft straight away'), 'fp': ('fp', 'start loud, go on soft'), 'rfz': ('rfz, rf', 'push this note, or these few notes'),
            'slur': ('slur', 'a curve over different notes: join them, no gap'), 'stacc': ('staccato dot', 'let the key go early'), 'staccatissimo': ('staccatissimo wedge', 'let go sooner still'),
            'mezzostacc': ('portato', 'dots under a slur: part the notes gently'), 'ten': ('tenuto line', 'keep the key down for the whole note, leaning a little'),
            'fermata': ('pause sign (fermata)', 'stay on the note, then go on')}
    S('signs-loud-soft-touch', [strip, cards('Getting louder or softer, and sudden accents', 'cresc dim sf sfp fp rfz', over), cards('Touch', 'slur phrase stacc staccatissimo mezzostacc ten accent marcato_ gliss', over),
                                cards('Hands, speed and pauses', 'finger rhlh metro fermata breath caesura', over), cards('Pedals', 'ped pedline pedch conped senzaped simile unacorda trecorde sost'),
                                P('The Italian words for loudness and touch, and how to say them: Words for speed and loudness, Words for touch and mood. Trills, spread chords and tremolo: Ornaments.')])

# ------------------------------------------------------------------ Words: the word, how to say it, what it means; its sign is drawn on the Signs sheet
def words():
    ch = {'marcato': 'marked: each note stressed', 'rubato': 'see Notes, rests and rhythm', 'm.d. (mano destra)': 'right hand (French M.D.)', 'm.s. (mano sinistra)': 'left hand (French M.G.)'}
    for slug, secs in zip(('how-to-play', 'words-touch-mood'), WORDS):
        bl = []
        for name, ws in secs:
            see = {'Loud and soft': 'the signs are drawn on Signs: loud, soft, touch, pedals', 'Touch': 'the signs are drawn on Signs: loud, soft, touch, pedals'}.get(name, '')   # a pointer that takes no room
            see = f'<span style="font-size:10px;font-weight:600;letter-spacing:0;text-transform:none;color:rgb(109,111,156);margin-left:8px">{see}</span>' if see else ''
            h = f'<div><div class="rs-sec">{e(name)}{see}</div><div class="rs-words say">'
            for w, mean, _ in ws:
                h += f'<div class="rs-w"><b>{e(w)}</b><i> ' + ' '.join(f'<s>{e(x)}</s>' for x in ('[' + SAY[w] + ']').split(' ')) + f'</i><span class="d">\u00a0· </span>{e(ch.get(w, mean))}</div>'
            bl.append(h + '</div></div>')
        S(slug, bl)

# ------------------------------------------------------------------ Scale patterns, Inversions
def patterns():
    from engrave2 import PAT
    R = [('major', 'major', 'the pattern to know first'), ('natural', 'natural minor', 'the notes of its relative major'), ('harmonic', 'harmonic minor', 'the 7th raised: a gap of a tone and a half before it'),
         ('melodic', 'melodic minor, going up', 'the 6th and 7th raised; coming down, the natural minor'), ('chromatic', 'chromatic', 'every key, black and white: twelve semitones'),
         ('pent', 'pentatonic', 'five notes: the black keys, from G♭'), ('whole', 'whole-tone', 'six notes, every step the same size, so no note sounds like home')]
    nm = {1: 'S', 2: 'T', 3: 'T+S'}; st = dict({k: v[1] for k, v in PAT.items()}, whole=[2] * 6)
    h = '<div class="op-box"><div class="gt" style="grid-template-columns:minmax(0,1fr) 78mm;column-gap:14px"><div class="op-h">Scale · its steps</div><div class="op-h">From C (the pentatonic from G♭)</div>'
    for i, (k, n, t) in enumerate(R):
        l = ' class="l"' if i == len(R) - 1 else ''
        ch = '<span class="ch"><i class="s">S</i><i style="border:0;padding:1px 0">× 12</i></span>' if k == 'chromatic' else '<span class="ch">' + ''.join(f'<i{" class=s" if x == 1 else ""}>{nm[x]}</i>' for x in st[k]) + '</span>'
        h += f'<div{l}><div><b>{n}</b><br>{t}<div style="margin-top:4px">{ch}</div></div></div><div{l}>{ex("sc-" + k, min(2, 76 / B.EX["sc-" + k]["w"]))}</div>'
    S('scales-and-intervals', [h + '</div></div>', P('T = tone (two semitones) · S = semitone (the very next key) · T+S = a tone and a semitone, three semitones. Every pattern works from any note. Coral notes are the raised ones. The modes: Related keys, modulation and transposition.')])
def swap(slug, pairs):
    """Exact-once changes to a sheet build2.py has written."""
    f = os.path.join(B.OUT, slug + '.html'); s = open(f, encoding='utf-8').read()
    for a, b in pairs: assert s.count(a) == 1, (slug, s.count(a), a[:70]); s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)
def inversions():
    f = os.path.join(B.OUT, 'inversions.html'); s = open(f, encoding='utf-8').read()
    a = s.index('The diminished 7th</b>'); a = s.rindex('<div class="op-box"', 0, a); z = 'It leads to I.</div></div>'; b = s.index(z, a) + len(z)
    box = ('<div class="op-box" style="display:flex;flex-direction:column;align-items:center;gap:4px;padding:6px 8px;font-size:10.8px;line-height:1.38;text-align:center"><b style="font-weight:800;font-size:12px">V7 going home</b>'
           + ex('v7home', 1.75) + '<div>F, the 7th, steps down to E; B, the leading note,<br>steps up to C: so V7b goes to I, and V7d to Ib</div></div>')
    open(f, 'w', encoding='utf-8').write(s[:a] + box + s[b:])

# ------------------------------------------------------------------ Related keys and modes (was the app's print)
def related():
    R = [('relative', 'see the sheet Keys and key signatures', 'A minor', 'C major'), ('dominant', 'a 5th up: one sharp more, or one flat fewer', 'G major', 'E minor'), ('subdominant', 'a 5th down: one flat more, or one sharp fewer', 'F major', 'D minor'),
         ('relative of the dominant', '', 'E minor', 'G major'), ('relative of the subdominant', '', 'D minor', 'F major'), ('tonic major or minor', 'the same key note, but further away', 'C minor', 'A major')]
    h = '<div class="op-box"><div class="gt" style="grid-template-columns:minmax(0,1fr) 25mm 25mm;column-gap:10px"><div class="op-h">Related key</div><div class="op-h">C major</div><div class="op-h">A minor</div>'
    for i, (n, t, a, b) in enumerate(R):
        l = ' class="l"' if i == 5 else ''; h += f'<div{l}><span><b>{n}</b>{" · " + t if t else ""}</span></div><div{l}><b>{a}</b></div><div{l}><b>{b}</b></div>'
    h += '</div></div>'
    m = ('<div class="op-box"><div class="rules"><p><b>Spot it:</b> look for a new accidental that keeps coming back. F♯ in C major points to G major; B♭ points to F major. Then a cadence in the new key (its V – I) confirms it.</p>'
         '<p><b>Most often:</b> a major key goes to its dominant, a minor key to its relative major.</p></div></div>')
    from engrave3 import MODES
    D = [('ionian', 'Ionian', 'the major scale'), ('dorian', 'Dorian', 'minor, with a raised 6th'), ('phrygian', 'Phrygian', 'minor, with a flat 2nd'), ('lydian', 'Lydian', 'major, with a raised 4th'), ('mixolydian', 'Mixolydian', 'major, with a flat 7th'), ('aeolian', 'Aeolian', 'the natural minor'), ('locrian', 'Locrian', 'minor, with a flat 2nd and a flat 5th')]
    k = '<div class="op-box"><div class="gt" style="grid-template-columns:minmax(0,1fr) 46mm 40mm;column-gap:12px"><div class="op-h">Mode</div><div class="op-h">Steps</div><div class="op-h">On the white keys</div>'
    plain = {'ionian': 'the white keys from C', 'aeolian': 'the white keys from A'}
    for i, (q, n, t) in enumerate(D):
        l = ' class="l"' if i == 6 else ''
        st = '<span style="color:rgb(109,111,156)">see Scale patterns</span>' if q in ('ionian', 'aeolian') else '<span class="ch">' + ''.join(f'<i{" class=s" if x == "S" else ""}>{x}</i>' for x in MODES[q][1]) + '</span>'
        k += f'<div{l}><div><b>{n}</b><br>{t}</div></div><div{l}>{st}</div><div{l}>{plain[q] if q in plain else ex("mo-" + q, 1.45)}</div>'
    k += '</div></div>'
    S('related-keys-and-modes', [sec('Related keys', h + P('The first five are the closest: they share all, or all but one, of the key’s notes. The last shares fewer: three sharps or flats lie between the two.').replace('margin', 'margin-top:4px;margin', 1)),
        sec('Modulation: moving to a new key', m), sec('The seven modes', k),
        P('In coral on the staff: the note that gives the mode its colour; in the steps: the semitones. On another key note keep the steps: D Dorian has no sharps or flats, G Dorian has one flat. From the brightest to the darkest: Lydian, Ionian, Mixolydian, Dorian, Aeolian, Phrygian, Locrian.')])

# ------------------------------------------------------------------ Form: the words about a tune are on Cadences and melody
def form():
    old = [('motif', 'a short idea of a few notes that comes back'), ('phrase', 'a musical sentence, often four bars'), ('period', 'two phrases, question and answer'), ('sequence', 'the same shape, starting higher or lower')]
    new = [('section', 'one part of the plan, named by a letter'), ('reprise', 'an earlier section played again'), ('interlude', 'a short passage between two sections'), ('cadenza', 'a free, brilliant passage for the soloist, often just before the end')]
    swap('form', [(f'<div><b>{a}</b> · {t}</div>', f'<div><b>{c}</b> · {u}</div>') for (a, t), (c, u) in zip(old, new)]
         + [('<div><b>codetta, coda</b> · the ending of a section, of the whole piece</div>', '<div><b>codetta</b> · ends a section; <b>coda</b> · ends the whole piece</div>'),
            ('In each plan, the same colour is the same music.', 'Navy is the first or main part. For cadences, see the sheet Cadences and non-chord notes.')])
def kinds():
    row = lambda n, t, f: f'<div><b>{n}</b></div><div>{t}</div><div>{f}</div>'
    swap('kinds-of-pieces', [(row('fugue', 'one subject, taken up by each voice in turn', 'subject and episodes'), row('overture', 'the orchestra’s opening to an opera or ballet, or a concert piece', 'often sonata form')),
        (row('variations', 'one tune in many new versions', 'theme and variations'), row('arabesque', 'a graceful piece of winding, decorated lines', '')),
        (row('scherzo', 'a quick, playful piece or movement', 'scherzo and trio'), row('intermezzo', 'once a piece between two others; later a short piece of its own', 'often ternary')),
        ('“Usually in” names the plan the piece most often has (see the Form sheet); a blank means no one plan.', '“Usually in” names the plan the piece most often has; “free” means no set plan, and a blank that it varies. Fugue, variations, rondo, passacaglia, minuet and scherzo: the Form sheet.')])

# ------------------------------------------------------------------ Styles in between: composers who are not on Periods and composers
def styles():
    R = [('Medieval', 'before 1400', 'plainchant: one line, sung; then the first music in parts', [('Hildegard of Bingen', '1098–1179'), ('Machaut', 'c. 1300–1377')]),
         ('Galant (Rococo)', 'c. 1730–1770', 'light and ornamented, between the Baroque and the Classical', [('C. P. E. Bach', '1714–1788'), ('J. C. Bach', '1735–1782')]),
         ('Late Romantic', 'c. 1850–1910', 'huge orchestras, rich chromatic harmony', [('Wagner', '1813–1883'), ('Mahler', '1860–1911'), ('R. Strauss', '1864–1949')]),
         ('Nationalism', 'c. 1850–1940', 'the folk tunes and dances of one country', [('Smetana', '1824–1884'), ('Mussorgsky', '1839–1881'), ('Dvořák', '1841–1904')]),
         ('Impressionism', 'c. 1890–1920', 'colour and mood: whole-tone and pentatonic scales, blurred with the pedal', 'Debussy and Ravel: see Periods and composers'),
         ('Jazz', 'from c. 1900', 'swung rhythms, blue notes, and music made up on the spot', [('Gershwin', '1898–1937'), ('Ellington', '1899–1974')]),
         ('Expressionism, serialism', 'c. 1908–1960', 'no home key; later, the twelve notes in a fixed row', [('Schoenberg', '1874–1951'), ('Webern', '1883–1945'), ('Berg', '1885–1935')]),
         ('Neoclassicism', 'c. 1920–1950', 'old forms and clear textures with new harmonies', [('Stravinsky', '1882–1971'), ('Poulenc', '1899–1963')]),
         ('Minimalism', 'from the 1960s', 'short patterns repeated, changing slowly', [('Riley', 'b. 1935'), ('Adams', 'b. 1947')]),
         ('Film and crossover', 'today', 'many styles at once: film, games, electronic sounds', [('Einaudi', 'b. 1955'), ('Max Richter', 'b. 1966')])]
    h = '<div class="op-box"><div class="pc" style="grid-template-columns:40mm minmax(0,1fr)">'
    for i, (n, y, t, cs) in enumerate(R):
        l = ' class="l"' if i == len(R) - 1 else ''
        c = f'<span style="color:rgb(90,92,140);font-style:normal">{cs}</span>' if isinstance(cs, str) else '<span style="color:inherit"> ·</span> '.join(f'<span style="white-space:nowrap;color:inherit"><b>{a}</b> <span>{b}</span></span>' for a, b in cs)
        h += f'<div{l}><div class="p" style="white-space:normal">{n}<small>{y}</small></div></div><div{l}><div>{t}</div><div class="cm">{c}</div></div>'
    S('styles-in-between', [h + '</div></div>', P('Brahms, Grieg, Prokofiev, Reich, Glass and others: Periods and composers. Ragtime: Kinds of pieces.')], '.pc>div{padding:5px 0;font-size:13.2px;line-height:1.34}.pc .p{font-size:13.8px}')

# ------------------------------------------------------------------ Instruments: one sheet, every instrument once, in score order
def instruments():
    F = [('Woodwind', 'you blow across a hole (the flute) or through a reed (the clarinet)', [('Piccolo', 'treble', 'D5–C8', '587 – 4,186'), ('Flute', 'treble', 'C4–C7', '262 – 2,093'), ('Oboe', 'treble', 'B♭3–A6', '233 – 1,760'), ('Clarinet in B♭', 'treble', 'D3–B♭6', '147 – 1,865'), ('Bassoon', 'bass; tenor for high notes', 'B♭1–E5', '58.3 – 659')]),
         ('Brass', 'you buzz your lips into it', [('French horn', 'treble; bass for low notes', 'B1–F5', '61.7 – 698'), ('Trumpet', 'treble', 'E3–B♭5', '165 – 932'), ('Trombone', 'bass; tenor for high notes', 'E2–F5', '82.4 – 698'), ('Tuba', 'bass', 'D1–F4', '36.7 – 349')]),
         ('Percussion', 'you hit, shake or scrape it: timpani (bass clef) first, then side drum, bass drum, cymbals, triangle, xylophone, glockenspiel', []),
         ('Harp and keyboards', 'plucked strings (harp, harpsichord), struck strings (piano, clavichord), air in pipes (organ)', [('Harp', 'grand staff', 'C1–G7', '32.7 – 3,136'), ('Piano, 88 keys', 'grand staff', 'A0–C8', '27.5 – 4,186'), ('Harpsichord, late Baroque', 'grand staff', 'F1–F6', '43.7 – 1,397'), ('Organ, hands', 'grand staff', 'C2–C7', '65.4 – 2,093'), ('Organ, with pedals', 'and a bass staff below', 'C1–C7', '32.7 – 2,093')]),
         ('Voices', 'in a score, the voices and the soloist stand just above the strings', [('Soprano', 'treble', 'C4–C6', '262 – 1,047'), ('Alto', 'treble', 'F3–F5', '175 – 698'), ('Tenor', 'treble or bass', 'C3–C5', '131 – 523'), ('Bass', 'bass', 'E2–E4', '82.4 – 330')]),
         ('Strings', 'the strings vibrate: you bow or pluck them', [('Violin', 'treble', 'G3–A7', '196 – 3,520'), ('Viola', 'alto; treble for high notes', 'C3–E6', '131 – 1,319'), ('Cello', 'bass; tenor, treble for high notes', 'C2–A5', '65.4 – 880'), ('Double bass', 'bass', 'E1–G4', '41.2 – 392'), ('Guitar (not in the orchestra)', 'treble', 'E2–B5', '82.4 – 988')])]
    h = '<div class="op-box"><div class="gt in" style="grid-template-columns:minmax(0,1.15fr) minmax(0,1fr) 24mm 31mm;column-gap:10px"><div class="op-h">Instrument</div><div class="op-h">Clef</div><div class="op-h">Notes</div><div class="op-h">Hertz</div>'
    n = 0
    for fi, (f, how, rows) in enumerate(F):
        h += f'<div class="fam" style="grid-column:1/-1"><span><b>{f}</b> · {how}</span></div>'
        for i, (a, c, r, hz) in enumerate(rows): n += 1; l = ' class="l"' if fi == 5 and i == len(rows) - 1 else ''; h += f'<div{l}><b>{a}</b></div><div{l}>{c}</div><div{l}><b>{r}</b></div><div{l}>{hz}</div>'
    S('instruments', [h + '</div></div>', P('From the lowest note to the highest, as they sound (written higher or lower: Chromatic chords and transposition). The families are in the order of an orchestral score, top to bottom; the cor anglais stands under the oboes, the bass clarinet under the clarinets, the contrabassoon under the bassoons, the celesta with the keyboards.'),
        P('Hertz (Hz): how many times a second the sound vibrates. An octave up doubles it: A3 220, A4 440 (the tuning note), A5 880; middle C is about 262. We hear about 20 to 20,000 Hz.')],
      '.gt.in>div{padding:1.6px 0;font-size:11px;line-height:1.3}.gt.in b{font-size:11.5px}.gt.in .fam{padding:4px 0 2px;font-size:10.8px}.gt.in .fam b{color:#c0431f;text-transform:uppercase;letter-spacing:.05em;font-size:11px}')
    return n

if __name__ == '__main__':
    GL = B.sign_glyphs()
    for k in NEW: GL.pop(k, None)
    signs(); words(); patterns(); inversions(); related(); form(); kinds(); styles(); print('instruments and voices', instruments())
    swap('intervals', [(' count the semitones. A semitone is the very next key, a tone two semitones. To count them: the keys in between, plus one.', ' count the semitones: the keys in between, plus one.')])
    f = os.path.join(B.OUT, 'instrument-ranges.html')
    if os.path.exists(f): os.remove(f)
