#!/usr/bin/env python3
"""python3 build5.py <repo root> <out dir>: her review batch (19 Dec 17:26-17:34; the Director's note 17:34). Run after build.py, build2.py, build3.py into the same
folder (build4.py's sheets are no longer made: their drawings are used here). Needs engraved4.json and engraved5.json.
Cadences and non-chord notes on one sheet; Chromatic chords a sheet of its own; transposing a tune on Related keys; transposing instruments only on Instruments;
the words about a tune on Form; the whole copy on Texture (build2.py, with the new drawing)."""
import json, os
import build as B
from build import sheet, e, frag, HERE
from sheets import CAP
import build2 as B2
for f in ('engraved3.json', 'engraved4.json', 'engraved5.json'): B.EX.update(json.load(open(os.path.join(HERE, f))))
ex = B.ex; sec = B2.sec; note = B2.note
CAP.update({k: 1.3 for k in ('cadences-and-non-chord-notes', 'chromatic-chords', 'related-keys-and-modes', 'form')})
RED = '#c0431f'
CSS = """
.gx{display:grid;gap:7px}.gx .op-box{font-size:11.8px;line-height:1.34;padding:6px 9px;display:flex;flex-direction:column;min-width:0}.gx b{font-weight:800;font-size:13px}.gx .p{display:flex;justify-content:center;align-items:flex-end;flex:1;padding-top:5px}.gx .num{font-weight:800;color:#c0431f;white-space:nowrap}
.tt{display:grid;grid-template-columns:auto auto;gap:1px 10px;font-size:10.8px;line-height:1.36}.tt b{font-weight:800;font-size:10.8px}
.c4{display:grid;grid-template-columns:repeat(4,1fr);gap:0 8px}.c4>div{text-align:center;font-size:11px;line-height:1.32;display:flex;flex-direction:column;align-items:center}
.c4 b{font-weight:800;font-size:12.6px}.c4 i{font-style:normal;color:rgb(109,111,156);font-size:10.4px}.c4 .r{grid-column:1/-1;align-items:flex-start;font-size:10.4px;font-weight:800;color:rgb(109,111,156);border-top:1px solid rgba(38,41,107,.14);margin-top:3px;padding-top:3px}
.c3{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.c3 .op-box{padding:5px 8px;font-size:10.8px;line-height:1.32;display:flex;flex-direction:column;min-width:0}.c3 b{font-weight:800;font-size:12px}.c3 small{font-size:9.6px;font-weight:800;color:#c0431f;white-space:nowrap}
.c3 .p{flex:1;display:flex;align-items:flex-end;justify-content:center;padding-top:3px}
"""
def S(k, bl, css=''): sheet(k, bl, B2.CSS2 + CSS + css)
def parts(slug, n):                      # the blocks of a sheet an earlier script has written
    z = frag(open(os.path.join(B.OUT, slug + '.html'), encoding='utf-8').read()).select('.bk-body > .rs-z'); assert len(z) == n, (slug, len(z)); return z
one = lambda z: str(z.find(True))

# ------------------------------------------------------------------ Cadences and non-chord notes (items 3 and 4)
def cadences():
    C = [('perf', 'perfect', 'a full stop', 'V – I', 'authentic, full close'), ('plag', 'plagal', 'the “Amen”', 'IV – I', 'Amen cadence'), ('impf', 'imperfect', 'a comma', '… – V', 'half cadence, half close'), ('intr', 'interrupted', 'the surprise', 'V – vi', 'deceptive')]
    m = 1.12
    h = '<div class="op-box" style="padding:6px 8px"><div class="c4">' + ''.join(f'<div><span><b>{n}</b> <b style="color:{RED}">{r}</b></span><span>{t}</span><i>also: {o}</i>{ex("c-" + k, m)}</div>' for k, n, t, r, o in C)
    h += '<div class="r">In A minor (the harmonic minor: the G♯ makes V a major chord)</div>' + ''.join(f'<div>{ex("a-" + c[0], m)}</div>' for c in C) + '</div></div>'
    X = [('c-phr', 'Phrygian cadence', 'ivb (iv6) – V', 'minor keys: an imperfect cadence whose bass falls a semitone, F to E'), ('c-pic', 'Picardy third', 'V – I', 'a piece in a minor key ends on the tonic major chord: its 3rd is raised, C to C♯'),
         ('c-cad', 'cadential 6-4', 'Ic – V – I', 'I with its 5th in the bass leans on V, which then goes home')]
    x = '<div class="c3" style="margin-top:6px">' + ''.join(f'<div class="op-box"><div><b>{n}</b> <b style="color:{RED}">{r}</b><br>{t}</div><div class="p">{ex(k, m)}</div></div>' for k, n, r, t in X) + '</div>'
    N = [('n-pass', 'passing note', 'weak beat', 'steps between two chord notes, in one direction'), ('n-aux', 'auxiliary note', 'weak beat', 'steps away and back to the same chord note'),
         ('n-apass', 'accented passing note', 'strong beat', 'a passing note on a strong beat'), ('n-app', 'appoggiatura', 'strong beat', 'leaps to a clash, then steps to the chord note'),
         ('n-susp', 'suspension', 'strong beat', 'held over from the chord before, then falls by step (4-3, 7-6, 9-8, counted from the bass)'), ('n-ant', 'anticipation', 'weak beat', 'a note of the next chord arrives early'),
         ('n-ech', 'échappée', 'weak beat', 'steps away, then leaps the other way to the chord note'), ('n-chg', 'changing notes', 'weak beat', 'one step above and one below, then the chord note'),
         ('n-ped', 'pedal point', '', 'one note held, often in the bass, while the chords above it change, some with it and some against it')]
    g = '<div class="c3">' + ''.join(f'<div class="op-box"><div><b>{n}</b>{" <small>" + w + "</small>" if w else ""}<br>{t}</div><div class="p">{ex(k, min(1.22, 52 / B.EX[k]["w"]))}</div></div>' for k, n, w, t in N) + '</div>'
    S('cadences-and-non-chord-notes', [sec('Cadences: the last two chords of a phrase', h + x), note('The first chord only leads in (in the cadential 6-4 all three belong). Coral: the chord where the cadence lands.'),
        sec('Non-chord notes: the note outside the chord, in coral', g), note('<b style="color:#26296b">Find them:</b> name the chord under the bar; mark every tune note that is not in it; look at how it moves in and out. Beside each name: the beat it usually falls on.')], '.op-note{font-size:10.8px;line-height:1.35}')

# ------------------------------------------------------------------ Chromatic chords (item 5)
def chromatic():
    G = [('Secondary chords: borrowed for a moment from the key they lead to',
          [('x-vv', 'V of V', 'a secondary dominant, the V of G: F♯ pushes up to G', 'D F♯ A → V'), ('y-vii', 'V of ii', 'the V of D minor: C♯ pushes up to D', 'A C♯ E → ii'),
           ('y-vvi', 'V of vi', 'the V of A minor: G♯ pushes up to A', 'E G♯ B → vi'), ('y-dimv', 'dim. 7th of V', 'on F♯, the leading note of G: F♯ goes up, E♭ goes down', 'F♯ A C E♭ → V')]),
         ('Borrowed from the tonic minor, here C minor',
          [('x-iv', 'borrowed iv', 'minor in place of major: A♭ falls to G', 'F A♭ C → I'), ('y-bvi', 'borrowed ♭VI', 'a major chord on the flat 6th: the top A♭ falls to G', 'A♭ C E♭ → I or V'),
           ('y-bvii', 'borrowed ♭VII', 'a major chord on the flat 7th: in the bass, B♭ rises a tone to C', 'B♭ D F → I'), ('x-dim', 'diminished 7th', 'on the leading note, three minor 3rds stacked: B goes up, A♭ down', 'B D F A♭ → I')]),
         ('On the flat 2nd and the flat 6th: they all lead to V',
          [('x-nea', 'Neapolitan 6th', 'a major chord on the flat 2nd, in first inversion', 'F A♭ D♭ → V'), ('x-it', 'Italian 6th', 'A♭ and F♯, an augmented 6th, open out to the octave\u00a0G', 'A♭ C F♯ → V'),
           ('x-fr', 'French 6th', 'the Italian with D added, the 2nd of the key', 'A♭ C D F♯ → V'), ('x-ger', 'German 6th', 'the Italian with E♭ added; often to Ic first, then V', 'A♭ C E♭ F♯ → Ic → V')])]
    bl = [note('Chromatic: with notes from outside the key (coral). Each one leans into the next chord. Every example is in C major.')]
    for t, X in G:
        bl.append(sec(t, '<div class="gx" style="grid-template-columns:repeat(4,1fr)">' + ''.join(f'<div class="op-box"><div><b>{n}</b><br>{d}<br><span class="num">{ns}</span></div><div class="p">{ex(k, min(1.42, 33 / B.EX[k]['w']))}</div></div>' for k, n, d, ns in X) + '</div>'))
    bl.append(note('In another key keep the distances: in G major, V of V is A C♯ E and goes to D.'))
    S('chromatic-chords', bl, '.op-note{font-size:12px}')

# ------------------------------------------------------------------ Related keys, modulation and transposition (the tune; the instruments are on Instruments)
def related():
    t = ('<div class="op-box" style="display:grid;grid-template-columns:minmax(0,1fr) 82mm;gap:12px;align-items:center;font-size:11.2px;line-height:1.38;padding:6px 10px"><div>'
         '<b style="font-weight:800">1.</b> Write the new key signature.<br><b style="font-weight:800">2.</b> Move every note by the same interval: here up a major 2nd, C to D, E to F♯.<br>'
         '<b style="font-weight:800">3.</b> An accidental (coral) moves with its note: a raised note stays raised, so F♯ becomes G♯. The sign itself may change: in F major it would be B♮.<br><b style="font-weight:800">Up or down an octave:</b> the same letters and the same signature, on other lines and spaces or in the other clef.</div>'
         f'<div>{ex("t-tune", 81 / B.EX["t-tune"]["w"])}</div></div>')
    z = parts('related-keys-and-modes', 4); assert 'The seven modes' in z[2].get_text(); i = [one(x) for x in z]
    S('related-keys-and-modes', i[:2] + [sec('Transposing: the same tune in another key', t)] + i[2:], '.gt>div{padding:2px 0}')

# ------------------------------------------------------------------ Form, with the words about a tune (moved from Cadences and melody)
def form():
    z = parts('form', 4); rows = z[0].select('.gt.fm > div'); assert len(rows) == 36
    cell = lambda a, b: f'<div><div class="tx">{a.find("span").decode_contents()}</div>{"".join(str(x) for x in b.find_all(recursive=False))}</div>'
    pr = [cell(rows[i], rows[i + 1]) for i in range(0, 36, 2)]
    for a, b in [('binary whose second half ends with the opening tune again', 'the second half ends with the opening tune'), ('two dances; the minuet is played again after the trio', 'the minuet comes again after the trio'),
                 ('the same plan, usually faster and more playful', 'the same plan, faster and more playful'), ('a song in three parts; the singer decorates the second A', 'the singer decorates the second A'),
                 ('a rondo whose B returns in the home key, as in sonata form', 'a rondo whose B returns in the home key'), ('the full group’s theme keeps returning, often shortened, between solos', 'the full group’s theme returns between solos')]:
        assert sum(a in x for x in pr) == 1, a; pr = [x.replace(a, b) for x in pr]
    h = '<div class="op-box f2">' + ''.join(f'<div class="col">{"".join(c)}</div>' for c in (pr[:10], pr[10:])) + '</div>'
    W = [('m-qa', '<b>phrase</b> · a musical sentence, often two or four bars, ending at a cadence. <b>question and answer</b> · the first phrase stops on an open note; the answer comes home'),
         ('m-seq', '<b>motif</b> · a short idea of a few notes that comes back. <b>repetition</b> · the same again. <b>sequence</b> · the same shape, starting higher or lower'),
         ('m-contour', '<b>contour, high point</b> · the shape of the line, rising to one high point'), ('m-leap', '<b>step and leap</b> · mostly steps; after a leap, step back the other way'),
         ('m-write', '<b>writing a tune</b> · start and end on the tonic chord’s notes, outline the chords, end with a cadence'),
         ('m-words', '<b>setting words</b> · strong syllables on strong beats, one phrase for each line; <b>a longer verse</b> goes away and comes home')]
    w = sec('The tune: its parts, and how to write one', '<div class="op-box mw">' + ''.join(f'<div><div class="tx">{t}</div><div class="p">{ex(k, min(1.16, 81 / B.EX[k]["w"]))}</div></div>' for k, t in W) + '</div>')
    i = [one(x) for x in z[1:]]
    S('form', [h, i[0], w, i[1], i[2]], """
.f2{display:grid;grid-template-columns:1fr 1fr;gap:0 16px;padding:4px 10px}.f2 .col{display:flex;flex-direction:column;justify-content:space-between}.f2 .col>div{padding:2.6px 0 3px;border-bottom:1px solid rgba(38,41,107,.1)}.f2 .col>div:last-child{border-bottom:0}
.f2 .tx,.mw .tx{font-size:10.3px;line-height:1.28;margin-bottom:2px}.f2 b,.mw b{font-weight:800;font-size:11px}.f2 .bk i{line-height:13px;font-size:9.2px}.f2 .fg .bk i{font-size:8.3px;line-height:10px}.fg .bk+.bk{margin-top:1.5px}.bk .n{background:none}
.mw{display:grid;grid-template-columns:1fr 1fr;gap:5px 16px;padding:5px 10px}.mw>div{display:flex;flex-direction:column;justify-content:space-between;min-width:0}.mw .p{display:flex;justify-content:center}
.cols3{font-size:10.3px !important;line-height:1.28 !important}.op-note{font-size:10.6px;line-height:1.35}""")

# ------------------------------------------------------------------ Inversions: the cadential 6-4 stands with the cadences now
def inversions():
    f = os.path.join(B.OUT, 'inversions.html'); s = open(f, encoding='utf-8').read()
    a = s.index('>The cadential 6-4</b>'); a = s.rindex('<div class="op-box"', 0, a); z = 'then V takes us home to I</div></div>'; b = s.index(z, a) + len(z)
    box = ('<div class="op-box" style="display:flex;flex-direction:column;align-items:center;gap:4px;padding:6px 8px;font-size:10.8px;line-height:1.38;text-align:center"><b style="font-weight:800;font-size:12px">What an inversion is for</b>'
           + ex('smooth', 1.2) + '<div>A smoother bass: with V in first inversion it steps<br>C B C, where the roots would leap C G C</div></div>')
    open(f, 'w', encoding='utf-8').write(s[:a] + box + s[b:])

# ------------------------------------------------------------------ Instruments: what is written and what you hear
def instruments():
    z = parts('instruments', 3)
    I = [('clarinet, trumpet in B♭', 'a major 2nd lower'), ('clarinet in A', 'a minor 3rd lower'), ('horn in F', 'a perfect 5th lower'), ('alto saxophone in E♭', 'a major 6th lower'), ('piccolo', 'an octave higher'), ('double bass, guitar, tenor voice in the treble clef', 'an octave lower')]
    t = ('<div class="op-box" style="display:grid;grid-template-columns:minmax(0,1fr) 78mm;gap:12px;align-items:center;padding:5px 10px;font-size:10.8px;line-height:1.36"><div><div style="margin-bottom:3px">These sound higher or lower than their written notes:</div><div class="tt">'
         + ''.join(f'<b>{a}</b><span>{b}</span>' for a, b in I) + f'</div></div><div>{ex("t-inst", 77 / B.EX["t-inst"]["w"])}</div></div>')
    n1 = ('From the lowest note to the highest, <b style="color:#26296b">as they sound</b>. The families are in the order of an orchestral score; the cor anglais stands under the oboes, the bass clarinet under the clarinets, the contrabassoon under the bassoons, the celesta with the keyboards.')
    S('instruments', [one(z[0]), sec('Transposing instruments: what is written, and what you hear', t), note(n1), one(z[2])],
      '.gt.in>div{padding:.6px 0;font-size:11px;line-height:1.24}.gt.in b{font-size:11.4px}.gt.in .fam{padding:2.5px 0 1px;font-size:10.8px}.gt.in .fam b{color:#c0431f;text-transform:uppercase;letter-spacing:.05em;font-size:11px}.op-note{font-size:10.6px;line-height:1.35}')

if __name__ == '__main__':
    B2.texture(); cadences(); chromatic(); related(); form(); inversions(); instruments()
    sheet('time-signatures', ['<div>&nbsp;</div>'])      # only its top label is used: head5.py puts it on the app's print, which she approved as it is
    print('built')
