#!/usr/bin/env python3
"""python3 build4.py <repo root> <out dir>: Cadences and melody, Non-chord notes, Chromatic chords and transposition, drawn (her 19 Dec 17:10).
Run engrave4.py first; then print.js, one-kit-1219/no-number.py and pages4.py. The words are the old sheets' own words (app print of 10 Dec) unless the README says otherwise."""
import json, os
import build as B
from build import sheet, e, HERE
from sheets import SHEETS, CAP
import build2 as B2
NEW = {'cadences-and-melody': dict(title='Cadences and melody', page='cadences-and-melody'),
 'non-chord-notes': dict(title='Non-chord notes', page='non-chord-notes'),
 'chromatic-and-transposition': dict(title='Chromatic chords and transposition', page='chromatic-chords-and-transposition')}
SHEETS.update(NEW); B.EX.update(json.load(open(os.path.join(HERE, 'engraved4.json')))); ex = B.ex
CAP.update({k: 1.2 for k in NEW})
CSS = """
.gx{display:grid;gap:8px}.gx .op-box{font-size:13.3px;line-height:1.36;padding:7px 10px;display:flex;flex-direction:column;min-width:0}
.gx b,.ml b{font-weight:800;font-size:13.8px}.gx .p{display:flex;justify-content:center;align-items:flex-end;flex:1;padding-top:5px}
.gx .num{font-weight:800;color:#c0431f;white-space:nowrap}.gx small{font-size:11px;font-weight:800;color:#c0431f}
.cad{display:grid;grid-template-columns:repeat(4,1fr);gap:0 8px}.cad>div{text-align:center;font-size:13.4px;line-height:1.35;padding:2px 0;display:flex;flex-direction:column;align-items:center}.cad b{font-weight:800;font-size:14px}.cad .r{grid-column:1/-1;align-items:flex-start;font-size:11px;font-weight:800;color:rgb(109,111,156);padding:5px 0 0;border-top:1px solid rgba(38,41,107,.14);margin-top:4px}
.ml{display:grid;grid-template-columns:minmax(0,1fr) 90mm;column-gap:11px}.ml>div{display:flex;align-items:center;border-bottom:1px solid rgba(38,41,107,.12);padding:4px 0;font-size:13.5px;line-height:1.3}.ml>div.l{border-bottom:0}.ml p{margin:0}.ml p+p{margin-top:3px}.ml .v{justify-content:center}
.tt{display:grid;grid-template-columns:auto auto;gap:2px 10px;font-size:12.6px;line-height:1.35}.tt b{font-size:12.6px}
.op-note{font-size:13.3px;color:#4a4d86}
"""
def S(k, bl, css=''): sheet(k, bl, CSS + css)
sec = B2.sec; note = B2.note
def cadences():
    C = [('perf', 'perfect', 'a full stop', 'V – I'), ('plag', 'plagal', 'the “Amen”', 'IV – I'), ('impf', 'imperfect', 'a comma', '… – V'), ('intr', 'interrupted', 'the surprise', 'V – vi')]
    h = '<div class="op-box"><div class="cad">' + ''.join(f'<div><b>{n}</b><span>{t}</span><b style="color:#c0431f">{r}</b></div>' for _, n, t, r in C)
    for k, lab in (('c', 'In C major'), ('a', 'In A minor (harmonic minor: the G♯ makes V a major chord)')):
        h += f'<div class="r">{lab}</div>' + ''.join(f'<div>{ex(k + "-" + c[0], 1.36)}</div>' for c in C)
    a = sec('The four cadences: the last two chords of a phrase', h + '</div></div><div class="op-note" style="margin-top:4px">The first chord only leads in. Coral: the chord where the cadence lands.</div>')
    M = [(['<b>phrase</b> · a musical sentence, often two or four bars, ending at a cadence', '<b>question and answer</b> · the first phrase stops on an open note, often from chord V; the answer comes home to the key note'], 'm-qa'),
         (['<b>motif</b> · a short idea of a few notes that the tune is built from', '<b>repetition</b> · the same idea again, so the ear can follow', '<b>sequence</b> · the idea repeated higher or lower, often by a step'], 'm-seq'),
         (['<b>contour, high point</b> · the shape of the line, rising to one high point'], 'm-contour'),
         (['<b>step and leap</b> · mostly steps; after a leap, step back the other way'], 'm-leap'),
         (['<b>writing a tune</b> · start and end on the tonic chord’s notes, outline the chords, end with a cadence'], 'm-write'),
         (['<b>setting words</b> · strong syllables on strong beats; one phrase for each line','<b>a longer verse</b> · phrases that go away and come home, with phrase marks and rests'], 'm-words')]
    h = '<div class="op-box"><div class="ml">'
    for i, (t, k) in enumerate(M):
        l = ' l' if i == len(M) - 1 else ''; h += f'<div class="{l}"><div>' + ''.join(f'<p>{x}</p>' for x in t) + f'</div></div><div class="v{l}">{ex(k, min(1.36, 89 / B.EX[k]["w"]))}</div>'
    S('cadences-and-melody', [a, sec('Melody words', h + '</div></div>')])
def nonchord():
    N = [('n-pass', 'passing note', 'weak beat', 'steps between two chord notes, in one direction'), ('n-aux', 'auxiliary note', 'weak beat', 'steps away and back to the same chord note'),
         ('n-apass', 'accented passing note', 'strong beat', 'a passing note on a strong beat'), ('n-app', 'appoggiatura', 'strong beat', 'leaps to a clash on a strong beat, then steps to the chord note'),
         ('n-susp', 'suspension', 'strong beat', 'held over from the chord before, then falls by step: prepare, hold, resolve (4-3, 7-6, 9-8, counted from the bass)'), ('n-ant', 'anticipation', 'weak beat', 'a note of the next chord arrives early'),
         ('n-ech', 'échappée', 'weak beat', 'steps away, then leaps the other way to the chord note'), ('n-chg', 'changing notes', 'weak beat', 'one step above and one below, then the chord note'),
         ('n-ped', 'pedal point', 'stays', 'one note held, often the tonic or dominant in the bass, while the chords change above (coral: the held note)')]
    h = '<div class="gx" style="grid-template-columns:1fr 1fr">' + ''.join(f'<div class="op-box"><div><b>{n}</b>{"" if w in ("stays",) else f" <small>{w}</small>"}<br>{t}</div><div class="p">{ex(k, 1.45)}</div></div>' for k, n, w, t in N)
    h += ('<div class="op-box"><div><b>Find them in your piece</b></div><div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly"><div><b style="color:#c0431f">1</b> Name the chord under the bar: its notes.</div>'
          '<div><b style="color:#c0431f">2</b> Mark every tune note that is not one of them.</div><div><b style="color:#c0431f">3</b> Look how it moves in and out: that gives its name.</div></div></div></div>')
    S('non-chord-notes', [note('Coral: the note outside the chord. All in C major, the chord in the left hand (the pedal point has its chords in the right). Beside each name: the beat it usually falls on.'), h])
def chromatic():
    X = [('x-vv', 'secondary dominant', 'the dominant of another degree, borrowed for a moment: V of V leads to V', 'D F♯ A → V'),
         ('x-dim', 'diminished 7th', 'on the leading note, three minor 3rds stacked; it leads home', 'B D F A♭ → I'),
         ('x-nea', 'Neapolitan 6th', 'a major chord on the flat 2nd, in first inversion; it leads to\u00a0V', 'F A♭ D♭ → V'),
         ('x-iv', 'borrowed chord', 'a chord from the tonic minor, used in a major key', 'iv: F A♭ C → I'),
         ('x-it', 'Italian 6th', 'A♭ and F♯, an augmented 6th, open out to the octave\u00a0G', 'A♭ C F♯ → V'),
         ('x-fr', 'French 6th', 'the Italian with D added, the 2nd of the key', 'A♭ C D F♯ → V'),
         ('x-ger', 'German 6th', 'the Italian with E♭ added, the minor 3rd of the key; often goes to Ic (I over G), then V', 'A♭ C E♭ F♯ → Ic → V')]
    bx = lambda k, n, t, ns: f'<div class="op-box"><div><b>{n}</b><br>{t}<br><span class="num">{ns}</span></div><div class="p">{ex(k, 1.4)}</div></div>'
    h = ('<div class="op-note" style="margin-bottom:5px">Chromatic: a note from outside the key (coral). It leans into the next chord. All in C major.</div><div class="gx" style="grid-template-columns:repeat(4,1fr)">' + ''.join(bx(*x) for x in X[:4]) + '</div><div class="gx" style="grid-template-columns:repeat(3,1fr);margin-top:8px">' + ''.join(bx(*x) for x in X[4:]) + '</div>'
         '')
    t = ('<div class="op-box" style="display:grid;grid-template-columns:minmax(0,1fr) 70mm;gap:12px;align-items:center;font-size:12.8px;line-height:1.38"><div>'
         '<b style="font-weight:800">1.</b> Choose the new key and write its key signature.<br><b style="font-weight:800">2.</b> Move every note by the same interval (here up a major 2nd: C → D, E → F♯).<br>'
         '<b style="font-weight:800">3.</b> An accidental moves with its note: a raised note stays raised in the new key (a ♯ may become a ♮).<br>Up or down an octave: the same letters, a new clef or ledger lines.</div>'
         f'<div><div style="font-weight:800;margin-bottom:3px">For clarinet in B♭: it sounds a major 2nd lower, so write it a major 2nd higher</div>{ex("t-clar", 1.42)}</div></div>')
    I = [('clarinet, trumpet in B♭', 'a major 2nd lower'), ('clarinet in A', 'a minor 3rd lower'), ('horn in F', 'a perfect 5th lower'), ('alto saxophone in E♭', 'a major 6th lower'), ('piccolo', 'an octave higher'), ('double bass, guitar', 'an octave lower')]
    i = '<div class="op-box" style="display:grid;grid-template-columns:1fr 1fr;gap:0 18px">' + ''.join('<div class="tt" style="align-content:start">' + ''.join(f'<b style="font-weight:800">{a}</b><span>{b}</span>' for a, b in I[j:j + 3]) + '</div>' for j in (0, 3)) + '</div>'
    S('chromatic-and-transposition', [sec('Chromatic chords, and where they go', h), sec('Transposing a tune', t), sec('Transposing instruments: what you hear, against what is written', i)])
if __name__ == '__main__': cadences(); nonchord(); chromatic(); print('built', *NEW)
