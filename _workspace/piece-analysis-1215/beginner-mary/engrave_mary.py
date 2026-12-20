#!/usr/bin/env python3
"""Mary Had a Little Lamb on three notes: our own engraving (LilyPond -> SVG) and our own sound data (notes.json).

In C, 4/4, eight bars, four lines of two bars (her 16 Dec 19:08: the "E G G" bar is played E E E):
  E D C D | E E E-  //  D D D- | E E E-  //  E D C D | E E E E  //  D D E D | C---
Right hand in the C five-finger position: C = 1, D = 2, E = 3. The same tune as Music Box Book 1 (me2.json gig.song_grid).
Every notehead carries id "n<i>" so the page can light it while it sounds. 4/4 stands on line 1 only, as in a printed song.

Usage: python3 engrave_mary.py <outdir> [me2.json]   -> line1.svg .. line4.svg, line1.ly .. line4.ly, notes.json
"""
import json, os, subprocess, sys
import lilypond

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT, exist_ok=True)
MIDI, FING = {'C': 60, 'D': 62, 'E': 64}, {'C': 1, 'D': 2, 'E': 3}
# one letter per beat, "-" = keep holding; one syllable per note, "-" at its end = the word goes on
LINES = [('E D C D | E E E -', 'Ma- ry had a | lit- tle lamb,'),
         ('D D D - | E E E -', 'lit- tle lamb, | lit- tle lamb.'),
         ('E D C D | E E E E', 'Ma- ry had a | lit- tle lamb, its'),
         ('D D E D | C - - -', 'fleece was white as | snow.')]
SAY = {1: 'ta', 2: 'ta-a', 4: 'ta-a-a-a'}

if len(sys.argv) > 2:   # the tune is the Music Box's, beat for beat
    g = json.load(open(sys.argv[2]))['gig']['song_grid']
    assert [b['r'].split() for r in g for b in r] == [b.split() for l, _ in LINES for b in l.split('|')], 'not the Music Box tune'
    print('same tune as', sys.argv[2])

# notes.json: [beat, length, midi, loudness, id, finger, syllable, count, say, line, bar]
notes, beat, bar = [], 0, 0
for li, (tune, words) in enumerate(LINES):
    for tb, wb in zip(tune.split('|'), words.split('|')):
        bar += 1
        syl = iter(wb.split()); cells = tb.split(); assert len(cells) == 4
        for q, c in enumerate(cells):
            if c == '-':
                notes[-1][1] += 1; notes[-1][7] += ' %d' % (q + 1)
            else:
                notes.append([beat, 1, MIDI[c], .55, len(notes), FING[c], next(syl), str(q + 1), '', li + 1, bar])
            beat += 1
        assert next(syl, None) is None, wb
for n in notes: n[8] = SAY[n[1]]
assert beat == 32 and all(abs(a[2] - b[2]) <= 2 for a, b in zip(notes, notes[1:])), 'the page says: only steps and repeated notes'

HEAD = r'''\version "2.24.0"
#(set-global-staff-size 22)
\paper { indent = 0 line-width = 97\mm ragged-right = ##f print-page-number = ##f
  oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f }
\header { tagline = ##f }
'''
LY = {60: "c'", 62: "d'", 64: "e'"}; DUR = {1: '4', 2: '2', 4: '1'}
for li in range(4):
    ns = [n for n in notes if n[9] == li + 1]; mus, words, last = [], [], ns[0][10]
    for n in ns:
        if n[10] != last: mus.append('|'); last = n[10]
        mus.append("\\tweak output-attributes #'((id . \"n%d\") (class . \"nh\")) %s%s-%d" % (n[4], LY[n[2]], DUR[n[1]], n[5]))
        if n[1] == 4: words.append(r"\once \override LyricText.extra-spacing-width = #'(0 . 7)")   # the semibreve gets the room of its four beats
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
  \addlyrics { \override LyricText.font-size = #0 \override LyricSpace.minimum-distance = #1.2 \override LyricHyphen.minimum-distance = #1.0 %s }
  \layout { \context { \Lyrics \override VerticalAxisGroup.nonstaff-relatedstaff-spacing.padding = #2.2 } \context { \Score \remove "Bar_number_engraver" \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/8) } }
}
''' % ('' if li == 0 else r'\omit Staff.TimeSignature', r"\override Staff.BarLine.space-alist.next-note = #'(minimum-fixed-space . 3.2)" if li == 3 else '',
       ' '.join(mus), 's1 s1',
        '|.' if li == 3 else '|', ' '.join(words))
    p = os.path.join(OUT, 'line%d' % (li + 1)); open(p + '.ly', 'w').write(src)
    subprocess.run([lilypond.executable(), '-dbackend=svg', '-dcrop', '-dno-point-and-click', '-o', p, p + '.ly'], check=True, capture_output=True)
    s = open(p + '.cropped.svg').read(); s = s[s.index('<svg'):]; open(p + '.svg', 'w').write(s)
    for n in ns: assert s.count('id="n%d"' % n[4]) == 1, n
for n in notes: n[6] = n[6].rstrip('-')
json.dump(notes, open(os.path.join(OUT, 'notes.json'), 'w'))
print('ok', len(notes), 'notes,', beat, 'beats')
