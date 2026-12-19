#!/usr/bin/env python3
"""Engraves every small music example on the one-page reference sheets with LilyPond (Emmentaler, SIL OFL).
  python3 engrave.py            -> engraved.json {name: {svg, w, h}} (w, h in staff spaces; ids made unique)
Needs: pip install lilypond (2.25.12). Every example is our own; nothing is copied from an edition."""
import json, os, re, subprocess, sys, tempfile
import lilypond
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
LY = str(lilypond.executable())
GS = 40                                  # staff size in pt: one staff space = 10 pt, so the outlines are precise
PRE = r'''\version "2.25.12"
#(set-global-staff-size 40)
\paper { indent = 0 ragged-right = ##t oddFooterMarkup = ##f oddHeaderMarkup = ##f paper-width = 60\cm paper-height = 30\cm }
navy = #(rgb-color 0.149 0.161 0.420)
coral = #(rgb-color 0.894 0.341 0.180)
soft = #(rgb-color 0.62 0.63 0.78)
\layout { \context { \Score \omit BarNumber \override SpacingSpanner.base-shortest-duration = #(ly:make-moment 1/8)
   \override NonMusicalPaperColumn.page-break-permission = ##f }
  \context { \Staff \override StaffSymbol.color = \soft \override StaffSymbol.thickness = #0.9 } 
  \context { \RhythmicStaff \override StaffSymbol.color = \soft \omit Clef } }
on = { \override Score.Script.color = \coral \override Score.TrillSpanner.color = \coral \override Score.Arpeggio.color = \coral
  \override Score.StemTremolo.color = \coral }
grc = { \override NoteHead.color = \coral \override Stem.color = \coral \override Flag.color = \coral \override Slur.color = \coral \override Beam.color = \coral }
grn = { \revert NoteHead.color \revert Stem.color \revert Flag.color \revert Slur.color \revert Beam.color }
'''
def staff(m, time='2/2', show=False):
    return (r'\score { \new Staff { \clef treble \time %s %s \on %s \bar "" } }' % (time, '' if show else r'\omit Staff.TimeSignature', m))
def rh(m, time='4/4', show=True):
    # the count of the bar is printed as the time signature; one line, stems up
    return (r'\score { \new RhythmicStaff { \numericTimeSignature \time %s %s %s } }' % (time, '' if show else r'\omit Staff.TimeSignature', m))
G = r'\once \override Staff.Clef.break-visibility = ##(#f #f #f)'
EX = {}
# ---------------------------------------------------------------- Ornaments: the sign over C, and how it is played
EX['trill-s'] = staff(r"c''2\startTrillSpan s4 s8\stopTrillSpan")
EX['trill-p'] = staff(r"c''16[ d'' c'' d''] c''[ d'' c''8]")
EX['trillb-p'] = staff(r"d''16[ c'' d'' c''] d''[ c'' d'' c'']")
EX['umord-s'] = staff(r"c''2\prall")
EX['umord-p'] = staff(r"c''16[ d'' c''8]~ c''4")
EX['lmord-s'] = staff(r"c''2\mordent")
EX['lmord-p'] = staff(r"c''16[ b' c''8]~ c''4")
EX['turn-s'] = staff(r"c''2\turn")
EX['turn-p'] = staff(r"d''16[ c'' b' c'']~ c''4")
EX['iturn-s'] = staff(r"c''2\reverseturn")
EX['iturn-p'] = staff(r"b'16[ c'' d'' c'']~ c''4")
EX['app-s'] = staff(r"\grace { \grc d''4( \grn } c''2)")
EX['app-p'] = staff(r"d''4( c'')")
EX['acc-s'] = staff(r"\slashedGrace { \grc d''8( \grn } c''2)")
EX['acc-p'] = staff(r"\partial 4 r8 r16. d''32( c''2)")
EX['slide-s'] = staff(r"\grace { \grc a'16([ b'] \grn } c''2)")
EX['slide-p'] = staff(r"a'16[ b' c''8]~ c''4")
EX['arp-s'] = staff(r"<c'' e'' g''>2\arpeggio")
EX['arp-p'] = staff(r"\stemDown \set tieWaitForNote = ##t c''16[~ <c'' e''>~ <c'' e'' g''>8]~ <c'' e'' g''>4")
EX['trem-s'] = staff(r"c''2:16")
EX['trem-p'] = staff(r"c''16[ c'' c'' c''] c''[ c'' c'' c'']")
EX['trem2-s'] = staff(r"\override Beam.color = \coral \repeat tremolo 4 { c''16 e'' }")
EX['trem2-p'] = staff(r"c''16[ e'' c'' e''] c''[ e'' c'' e'']")
# ---------------------------------------------------------------- Rhythm
EX['r-tie'] = rh(r'c2 c2~ c2 c4 c4 \bar "|."')
EX['r-triplet'] = rh(r'c4 \tuplet 3/2 { c8 c c } c4 c4 \bar "|."')
EX['r-duplet'] = rh(r'c8[ c c] \tuplet 2/3 { c8[ c] } \bar "|."', '6/8')
EX['r-groups'] = rh(r'\tuplet 5/4 { c16[ c c c c] } \tuplet 6/4 { c16[ c c c c c] } \bar "|."', '2/4')
EX['r-anacrusis'] = rh(r'\partial 4 c4 c2 c4 c2 \bar "|."', '3/4')
EX['r-syncopation'] = rh(r'c8[ c] c8 c4 c8 c4 \bar "|."'.replace('c8[ c] c8 c4 c8 c4', r"c8 \once \override NoteHead.color = \coral \once \override Stem.color = \coral c4 c8 c4 c4"))
C = r'\once \override NoteHead.color = \coral \once \override Stem.color = \coral '
EX['r-hemiola'] = rh(C + 'c2 ' + C + 'c4~ c4 ' + C + r'c2 \bar "|."', '3/4')
EX['r-group44'] = rh(r'c8[ c] c8[ c] c8[ c] c8[ c] \bar "|."')
EX['r-group68'] = rh(r'c8[ c c] c8[ c c] \bar "|."', '6/8')
EX['r-swing-w'] = rh(r'c8[ c] \bar ""', '1/4', False)
EX['r-swing-p'] = rh(r'\tuplet 3/2 { c4 c8 } \bar ""', '1/4', False)
EX['r-poly'] = (r'\score { \new Staff \with { \remove Staff_symbol_engraver \remove Clef_engraver } { \omit Staff.TimeSignature \omit Staff.BarLine \time 2/4 '
  r"<< { \tuplet 3/2 { d''4 d'' d'' } } \\ { \once \override Stem.details.beamed-lengths = #'(3) g'4 g' } >> } }")
EX['r-wholebar'] = (r'\score { \new Staff { \omit Staff.Clef \numericTimeSignature \time 3/4 ' r"b'4 b' b' R2. " r'\bar "|." } }')
EX['r-rubato'] = rh(r'c4^\markup { \override #' + "'(font-name . \"Liberation Serif Italic\")" + r' "rubato" } c8[ c] c4 c \bar "|."', '4/4', True)
# ---------------------------------------------------------------- the ornament signs alone (for the Signs sheet)
if 0:
    pass
#EX['sg-trill'] = staff(r"\hideNotes c''2\startTrillSpan s4\stopTrillSpan").replace(r'\new Staff {', r'\new Staff \with { \remove Staff_symbol_engraver \remove Clef_engraver } { \omit Staff.BarLine')

def run(item):
    name, src = item
    with tempfile.TemporaryDirectory() as d:
        open(d + '/x.ly', 'w').write(PRE + src)
        r = subprocess.run([LY, '-s', '-dbackend=cairo', '--svg', '-dcrop', '-o', d + '/x', d + '/x.ly'], capture_output=True, text=True)
        f = d + '/x.cropped.svg'
        if r.returncode or not os.path.exists(f): sys.exit(name + '\n' + r.stderr)
        if r.stderr.strip(): print(name, r.stderr.strip()[:300])
        s = open(f).read()
    s = s[s.index('<svg'):]
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups())
    s = re.sub(r'id="', f'id="{name}_', s); s = re.sub(r'href="#', f'href="#{name}_', s); s = re.sub(r'url\(#', f'url(#{name}_', s)
    s = s.replace('rgb(0%, 0%, 0%)', '#26296b').replace('rgb(0%,0%,0%)', '#26296b')
    s = re.sub(r'<svg[^>]*>', f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" class="ly" data-ex="{name}" viewBox="0 0 {w:g} {h:g}">', s, count=1)
    s = re.sub(r'(<symbol[^>]*>\s*<path) style="stroke:none;"', r'\1 style="stroke:none"', s)
    return name, dict(svg=s, w=w / (GS / 4), h=h / (GS / 4))
if __name__ == '__main__':
    with ThreadPoolExecutor(6) as ex: out = dict(ex.map(run, EX.items()))
    json.dump(out, open(os.path.join(HERE, 'engraved.json'), 'w'))
    print(len(out), 'examples')
