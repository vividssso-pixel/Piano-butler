#!/usr/bin/env python3
"""Twinkle, Twinkle, Little Star: our own engraving (LilyPond -> SVG) and our own sound data (notes.json).

In C, 4/4, twelve bars, six lines of two bars, the tune of Music Box Book 1 (me6.json gig.song_grid), with its fingers:
  CCGG AAG-  /  FFEE DDC-  /  GGFF EED-  /  GGFF EED-  /  CCGG AAG-  /  FFEE DDC-
Lines 5 and 6 are lines 1 and 2; line 4 has the notes of line 3. Right hand: home is thumb on middle C; in lines 1 and 5 the hand
moves one key up after the two Cs (4 on G, 5 on A). Every notehead carries id "n<i>". 4/4 stands on line 1 only.

Usage: python3 engrave_twinkle.py <outdir> [me6.json]   -> line1.svg .. line6.svg, line1.ly .. line6.ly, notes.json
"""
import json, os, subprocess, sys
import lilypond

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT, exist_ok=True)
MIDI = {'C': 60, 'D': 62, 'E': 64, 'F': 65, 'G': 67, 'A': 69}
# one letter per beat, "-" = keep holding; one syllable per note, "-" at its end = the word goes on
A1 = ('C C G G | A A G -', 'Twin- kle, twin- kle, | lit- tle star,', '1 1 4 4 | 5 5 4 -')
A2 = ('F F E E | D D C -', 'How I won- der | what you are.', '4 4 3 3 | 2 2 1 -')
LINES = [A1, A2,
         ('G G F F | E E D -', 'Up a- bove the | world so high,', '5 5 4 4 | 3 3 2 -'),
         ('G G F F | E E D -', 'Like a dia- mond | in the sky.', '5 5 4 4 | 3 3 2 -'),
         A1, A2]
SAY = {1: 'ta', 2: 'ta-a'}

if len(sys.argv) > 2:   # the tune is the Music Box's, beat for beat
    g = json.load(open(sys.argv[2]))['gig']['song_grid']
    for key, k in (('r', 0), ('f', 2)):
        assert [b[key].split() for r in g for b in r] == [b.split() for l in LINES for b in l[k].split('|')], 'not the Music Box ' + key
    print('same tune and fingers as', sys.argv[2])

# notes.json: [beat, length, midi, loudness, id, finger, syllable, count, say, line, bar, hyphen after it]
notes, beat, bar = [], 0, 0
for li, (tune, words, fing) in enumerate(LINES):
    for tb, wb, fb in zip(tune.split('|'), words.split('|'), fing.split('|')):
        bar += 1
        syl = iter(wb.split()); cells = tb.split(); fs = fb.split(); assert len(cells) == len(fs) == 4
        for q, c in enumerate(cells):
            if c == '-':
                notes[-1][1] += 1; notes[-1][7] += ' %d' % (q + 1)
            else:
                notes.append([beat, 1, MIDI[c], .55, len(notes), int(fs[q]), next(syl), str(q + 1), '', li + 1, bar])
            beat += 1
        assert next(syl, None) is None, wb
for n in notes: n[8] = SAY[n[1]]
# what the page says, counted here
P = [n[2] for n in notes]; per = [[(n[1], n[2]) for n in notes if n[9] == l] for l in range(1, 7)]
assert beat == 48 and len(notes) == 42 and per[0] == per[4] and per[1] == per[5] and per[2] == per[3]
assert all([d for d, _ in l] == [1] * 6 + [2] for l in per), 'every line has the same rhythm'
assert all(l[k][1] == l[k + 1][1] for l in per for k in (0, 2, 4)), 'two of each key, then one long'
leaps = [(a[2], b[2], a[9], b[9]) for a, b in zip(notes, notes[1:]) if abs(a[2] - b[2]) > 2]
assert leaps == [(60, 67, 1, 1), (60, 67, 2, 3), (62, 67, 3, 4), (60, 67, 5, 5)], leaps   # four leaps, every one up to G
assert max(P) == 69 and {n[9] for n in notes if n[2] == 69} == {1, 5} and min(P) == P[0] == P[-1] == 60
assert all(n[2] - 60 in {1: (0,), 2: (2,), 3: (4,), 4: (5,), 5: (7,)}[n[5]] for n in notes if n[9] not in (1, 5)), 'lines 2, 3, 4, 6: one finger for each key'

HEAD = r'''\version "2.24.0"
#(set-global-staff-size 22)
\paper { indent = 0 line-width = 97\mm ragged-right = ##f print-page-number = ##f
  oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f }
\header { tagline = ##f }
'''
LY = {60: "c'", 62: "d'", 64: "e'", 65: "f'", 67: "g'", 69: "a'"}; DUR = {1: '4', 2: '2'}
for li in range(6):
    ns = [n for n in notes if n[9] == li + 1]; mus, words, last = [], [], ns[0][10]
    for n in ns:
        if n[10] != last: mus.append('|'); last = n[10]
        mus.append("\\tweak output-attributes #'((id . \"n%d\") (class . \"nh\")) %s%s-%d" % (n[4], LY[n[2]], DUR[n[1]], n[5]))
        words.append(n[6][:-1] + ' --' if n[6].endswith('-') else n[6])
    src = HEAD + r'''
\score {
  \new Staff {
    \numericTimeSignature \clef treble %s \time 4/4 \key c \major
    \set fingeringOrientations = #'(up)
    \override Staff.TimeSignature.space-alist.first-note = #'(fixed-space . 3.6)
    %s
    \override Staff.Clef.space-alist.first-note = #'(minimum-fixed-space . 6.6)
    \override Fingering.font-size = #-2
    \override Staff.BarLine.extra-spacing-width = #'(-1.0 . 0.6)
    << { %s } { %s } >> \bar "%s" 
  }
  \addlyrics { \override LyricText.font-size = #0 \override LyricSpace.minimum-distance = #1.2 \override LyricHyphen.minimum-distance = #1.5 %s }
  \layout { \context { \Lyrics \override VerticalAxisGroup.nonstaff-relatedstaff-spacing.padding = #2.2 } \context { \Score \remove "Bar_number_engraver" \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/8) } }
}
''' % ('' if li == 0 else r'\omit Staff.TimeSignature', r"\override Staff.BarLine.space-alist.next-note = #'(minimum-fixed-space . 3.3)",
       ' '.join(mus), 's1 s1',
        '|.' if li == 5 else '|', ' '.join(words))
    p = os.path.join(OUT, 'line%d' % (li + 1)); open(p + '.ly', 'w').write(src)
    subprocess.run([lilypond.executable(), '-dbackend=svg', '-dcrop', '-dno-point-and-click', '-o', p, p + '.ly'], check=True, capture_output=True)
    s = open(p + '.cropped.svg').read(); s = s[s.index('<svg'):]; open(p + '.svg', 'w').write(s)
    for n in ns: assert s.count('id="n%d"' % n[4]) == 1, n
for n in notes: n.append(int(n[6].endswith('-'))); n[6] = n[6].rstrip('-')
json.dump(notes, open(os.path.join(OUT, 'notes.json'), 'w'))
print('ok', len(notes), 'notes,', beat, 'beats')
