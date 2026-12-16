# Build the corrected music body from Mutopia m.ly: every edit is asserted (line number + exact old text).
import re, sys
src = open('/home/claude/cdl/m.ly').read().split('\n')
L = lambda n: n-1
def rep(n, old, new, count=1):
    s = src[L(n)]
    assert s.count(old) >= 1, (n, old, s)
    src[L(n)] = s.replace(old, new, count)
# --- pitch / rhythm / tie corrections (Fromont 1905) ---
rep(22, '<gf bff>2.~<gf bff>4.', '<gf a>2.~<gf a>4.')                       # b2 LH: Fromont spells G-flat + A-natural
rep(49, 'r8 <f, af>4 \\stemNeutral\\tieNeutral <f\'\' af>4.', 's4. \\stemNeutral\\tieNeutral <f\' af>4.')  # b9: F3-Ab3 is the LH's (beamed in LH group); no RH duplicate
rep(66, '\\tuplet 2/3 {<af af,> <f f,>}', '\\tuplet 2/3 {<af af,> <f~ f,>}')   # b13-14 tie on F5 (Fromont, Schirmer)
rep(97, '<f bf f\'> <gf bf gf\'>-- <f bf f\'>--', '<f bf f\'> <gf bf gf\'> <f bf f\'>')   # b17 tenuto only on first chord
rep(98, '<ef bf\' ef>-- <f bf f\'>-- <ef bf\' ef>--', '<ef bf\' ef> <f bf f\'> <ef bf\' ef>')
rep(99, '\\cl\\stemUp bf2. s4.', '\\cl\\stemUp bf2.^\\markup\\italic"m.d." s4.')  # b17 Fromont prints m.d.
for n in (100, 101): src[L(n)] = src[L(n)].replace('--', '')               # b17 LH no tenuto
for n in (103, 104, 105, 107, 108): src[L(n)] = src[L(n)].replace('--', '')  # b18 no tenuto
rep(104, '<bf\' c> \\acciaccatura{\\slurUp ef}', '<c bf\' c> \\acciaccatura{\\slurUp ef\'}')  # b18: C5 in the chord
rep(122, '<bff, bff,>2.', '<a,, a,>2.')                                      # b20 bass: Fromont A-natural
for n in (143, 144, 146, 147): src[L(n)] = src[L(n)].replace('--', '')      # b24 no tenuto
rep(151, 'diminuendo molto', 'dim. molto')
rep(152, '<f af df f>2.--\\arpeggio', '<f af df f>2.--\\arpeggio(')          # b25-26 LH slur (Fromont)
rep(154, '<af, ef\' af>4.--\\arpeggio', '<af, ef\' af>4.\\arpeggio')        # b26 beat 3 no tenuto
rep(156, '<ef gf af df ef>2.--\\arpeggio <af, ef\' gf c>4.--\\arpeggio', '<ef gf af df ef>2.--\\arpeggio) <af, ef\' gf c>4.\\arpeggio')
rep(167, 'Un poco mosso', 'un poco mosso')
rep(214, '<af cf>4 af8', '<gs b>4 gs8')                                      # b36 beat 3 spelled in sharps (Fromont)
rep(217, 'cf,\\( ff af\\cu cf af\' ff\\)', 'b,,\\( e gs\\cu b gs\' e\\)')
rep(218, 'df,4. f af', 'df,4. f gs')
rep(241, 'e,\\( a cs e\\cu cs\' cs,\\)', 'e,\\( a cs e\\cu cs\'\' cs,\\)')   # b39 LH: C#7 (shared with RH) then C#6
rep(246, 'b,16\\( ds fs', 'b,,16\\( ds fs')
rep(302, 'gf2.~gf4.', 'gf2. gf4.')                                           # b50 LH: no tie in Fromont
# b51: Mutopia's hidden LH note (slur end point) is kept for the engraving; notes.json drops it (see check-notes.md)
rep(325, 's4. bf\'2._~', 's8*9')                                            # b53: no lower B-flat in Fromont
rep(329, 'bf8 s1', 's8*9')
rep(335, 's4. gf f ~', 's4. gf\' f ~')
rep(354, 'r8 <f, af>4 \\stemNeutral <f\'\' af>4.', 'r4\\pp r8 \\stemNeutral <f\' af>4.')  # b59: RH rests, pp (Fromont)
rep(358, 's4. cf\'2._>', '<< {<df, af\'>2. s4.} {s4. cf\'\'2._>} >>')    # b59 bass Db2-Ab2 held (hollow heads)
rep(378, 'ef2.*1/2 ef\'4.^( ef\')', '<< {ef2. s4.} {s4. ef\'4.^( ef\')} >>')  # b64 Eb2 dotted minim
rep(391, 'r4\\ppp^', 'r4\\pp^')                                             # b66 pp
# --- review 16 Dec (fresh reviewer, checked on the Fromont scans) ---
rep(113, 'peu à peu, cresc. et animé . . .', 'peu à peu cresc. et animé')       # b19: Fromont's words, no comma, no dots
rep(143, "r8 <bf gf' bf>", "r8 <bf gf' bf>(")                                  # b24: Fromont slurs the RH chords
rep(144, "<ef bf' ef> |", "<ef bf' ef>) |")
rep(146, "<bf df gf>_(", "<bf df gf>")                                         # ... and not the LH
rep(147, "<ef gf bf>) |", "<ef gf bf> |")
rep(254, '\\dimTextDim s2.\\>a,,4.\\!', 's2.^\\markup\\italic"dim." a,,4.')   # b42: plain "dim." (no dashed line)
rep(317, "f16_\\( af c f af c \\cu\\hideNotes af'4.\\) \\unHideNotes\\cl r4.", "f16( af c f af c) r4. r4.")   # b51 LH upper: rests on beats 2-3 (no hidden note)
# --- 16 Dec 21:00 (her 20:56 "이거 왼손 c였던거 같은데"): bar 22 bass is C2-C3 in Fromont AND Schirmer (Mutopia: A-flat) ---
rep(135, '\\stemDown <af, af,>2. s4. |', '\\stemDown <c, c,>2. s4. |')   # b22 LH octave C (relative to the B-flat3 before it)
# ottava: Fromont prints 8va only in 25-26 and 51-54
for n,old in [(228,'\\ottava #1'),(243,'\\ottava #0'),(248,'\\ottava #1'),(250,'\\ottava #0'),(294,'\\ottava #1'),(299,'\\ottava #0'),(405,'\\ottava #1')]:
    rep(n, old, '')
# b59: show the held bass as Fromont does (hollow heads): hide the LH quaver's heads, the dotted minim's heads show
i=[k for k,l in enumerate(src) if "<df, af'>8[ \\cu <f' af> \\cl \\clef treble <f' af>]~<f af>2. |" in l]
assert len(i)==1, i
src[i[0]]=src[i[0]].replace("<df, af'>8[", "\\once\\hide NoteHead \\once\\hide Dots <df, af'>8[")
# display fixes from the two read-throughs of 16 Dec 2026 (slurs, clef places, rests; no pitch changes)
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from proof_fixes_1216 import apply as _proof_fixes
open('/home/claude/cdl/score/work/body-raw.ly','w').write(_proof_fixes('\n'.join(src)))
print('ok')
