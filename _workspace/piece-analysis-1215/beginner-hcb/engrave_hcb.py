#!/usr/bin/env python3
"""Hot Cross Buns: our own engraving (LilyPond -> SVG) and our own sound data (notes.json).

The tune as it is sung today, in C, 4/4, four bars:
  E D C - | E D C - | C C C C D D D D (quavers) | E D C -
Right hand in the C five-finger position: C = 1, D = 2, E = 3.
Every notehead carries id "n<i>" so the page can light it while it sounds.

Usage: python3 engrave_hcb.py <outdir>
Writes <outdir>/whole.svg, line1.svg .. line4.svg, notes.json, tune.ly (the source we engrave).
"""
import json, os, re, subprocess, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUT, exist_ok=True)

# (lily pitch, lily duration, beats, midi, finger, syllable, count, say)
BARS = [
    [("e'", '4', 1, 64, 3, 'Hot', '1', 'ta'), ("d'", '4', 1, 62, 2, 'cross', '2', 'ta'), ("c'", '2', 2, 60, 1, 'buns!', '3 4', 'ta-a')],
    [("e'", '4', 1, 64, 3, 'Hot', '1', 'ta'), ("d'", '4', 1, 62, 2, 'cross', '2', 'ta'), ("c'", '2', 2, 60, 1, 'buns!', '3 4', 'ta-a')],
    [("c'", '8', .5, 60, 1, 'One', '1', 'ti'), ("c'", '8', .5, 60, 1, 'a', '+', 'ti'),
     ("c'", '8', .5, 60, 1, 'pen', '2', 'ti'), ("c'", '8', .5, 60, 1, 'ny,', '+', 'ti'),
     ("d'", '8', .5, 62, 2, 'two', '3', 'ti'), ("d'", '8', .5, 62, 2, 'a', '+', 'ti'),
     ("d'", '8', .5, 62, 2, 'pen', '4', 'ti'), ("d'", '8', .5, 62, 2, 'ny,', '+', 'ti')],
    [("e'", '4', 1, 64, 3, 'hot', '1', 'ta'), ("d'", '4', 1, 62, 2, 'cross', '2', 'ta'), ("c'", '2', 2, 60, 1, 'buns!', '3 4', 'ta-a')],
]
# lyric hyphens: pen -- ny
HYPH = {(2, 2), (2, 6)}

HEAD = r'''\version "2.24.0"
#(set-global-staff-size %s)
\paper { indent = 0 line-width = %s\mm ragged-right = ##f print-page-number = ##f
  oddHeaderMarkup = ##f evenHeaderMarkup = ##f oddFooterMarkup = ##f evenFooterMarkup = ##f
  system-system-spacing = #'((basic-distance . 29) (minimum-distance . 29) (padding . 6) (stretchability . 0)) }
\header { tagline = ##f }
'''


def music(bars, first_id):
    out, i = [], first_id
    for b in bars:
        toks = []
        for (p, d, beats, m, f, syl, cnt, say) in b:
            toks.append("\\tweak output-attributes #'((id . \"n%d\") (class . \"nh\")) %s%s-%d" % (i, p, d, f))
            i += 1
        out.append(' '.join(toks))
    return (' | \\break ' if BREAK else ' | ').join(out)


def lyrics(bars, bar0):
    words = []
    for bi, b in enumerate(bars):
        for ni, n in enumerate(b):
            w = n[5]
            words.append('"%s"' % w if not w[0].isalpha() else w)
            if (bar0 + bi, ni) in HYPH:
                words.append('--')
    return ' '.join(words)


def score(bars, bar0, first_id, width, size, barnum):
    m = music(bars, first_id)
    return HEAD % (size, width) + r'''
\score {
  \new Staff {
    \numericTimeSignature \clef treble \time 4/4 \key c \major
    \set Timing.beamExceptions = #'()
    \set Timing.baseMoment = #(ly:make-moment 1/4)
    \set Timing.beatStructure = 1,1,1,1
    \set fingeringOrientations = #'(up)
    \override Staff.TimeSignature.space-alist.first-note = #'(fixed-space . 3.6)
    \override Fingering.font-size = #-2
    \override Staff.BarLine.extra-spacing-width = #'(-1.3 . 0)
    << { %s } { \repeat unfold %d s4 } >> \bar "%s"
  }
  \addlyrics { \override LyricText.font-size = #0 \override LyricSpace.minimum-distance = #1.4 \override LyricHyphen.minimum-distance = #1.2 %s }
  \layout { \context { \Lyrics \override VerticalAxisGroup.nonstaff-relatedstaff-spacing.padding = #2.2 \override VerticalAxisGroup.nonstaff-unrelatedstaff-spacing.padding = #3.5 } \context { \Score \remove "Bar_number_engraver" \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/16) } }
}
''' % (m, 4 * len(bars), '|.' if barnum == 4 else '|', lyrics(bars, bar0))


def run(name, src):
    p = os.path.join(OUT, name + '.ly')
    open(p, 'w').write(src)
    import lilypond
    subprocess.run([lilypond.executable(), '-dbackend=svg', '-dcrop', '-dno-point-and-click', '-o', os.path.join(OUT, name), p],
                   check=True, capture_output=True)
    svg = open(os.path.join(OUT, name + '.cropped.svg')).read()
    # keep only the svg element; drop the XML prolog
    svg = svg[svg.index('<svg'):]
    open(os.path.join(OUT, name + '.svg'), 'w').write(svg)
    return svg


BREAK = True
ids = 0
starts = []
for bi in range(4):
    starts.append(ids)
    ids += len(BARS[bi])
whole = run('whole', score(BARS, 0, 0, 62, 20, 4))
BREAK = False
for bi in range(4):
    run('line%d' % (bi + 1), score([BARS[bi]], bi, starts[bi], 85 if bi == 2 else 67, 22, bi + 1 if bi < 3 else 4))
BREAK = True
open(os.path.join(OUT, 'tune.ly'), 'w').write(score(BARS, 0, 0, 62, 20, 4))

# notes.json: [beat, length, midi, loudness, id, finger, syllable, count, say, bar]
notes, beat, i = [], 0.0, 0
for bi, b in enumerate(BARS):
    for (p, d, beats, m, f, syl, cnt, say) in b:
        notes.append([beat, beats, m, 0.55, i, f, syl, cnt, say, bi + 1])
        beat += beats
        i += 1
json.dump(notes, open(os.path.join(OUT, 'notes.json'), 'w'))

# sanity: every id present once in whole.svg and in its line svg
for i in range(ids):
    assert whole.count('id="n%d"' % i) == 1, i
for bi in range(4):
    s = open(os.path.join(OUT, 'line%d.svg' % (bi + 1))).read()
    for i in range(starts[bi], starts[bi] + len(BARS[bi])):
        assert s.count('id="n%d"' % i) == 1, (bi, i)
assert abs(beat - 16) < 1e-9
print('ok', ids, 'notes,', beat, 'beats')
