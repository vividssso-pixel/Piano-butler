# Display fixes from the two read-throughs of 16 Dec 2026 (proof-A.md, proof-B.md in
# _workspace/clair-de-lune-fixes-1216/): every one agreed by both readers on the Fromont 1905 scan.
# No pitch or length changes. Each old text must occur exactly once in the file.
FIXES = [
 # b6: Fromont keeps b6 in treble; the bass clef comes at the end of b6
 ("ef2. ef4. |\n\\clef bass df2. c4. |\n\\clef bass bf2. a4. |\nf8\\( f gf f bf f ef f ef ~ |\ndf2.~df4. |\nbf2.^~bf4. |\naf2. gf4. |",
  "ef2. ef4. |\ndf2. c4. |\nbf2. a4. |\nf8\\( f gf f bf f ef f ef ~ |\ndf2.~df4. |\n\\clef bass bf2.^~bf4. |\n\\clef bass af2. gf4. |"),
 # b9: LH slur from the D-flat2/A-flat2 to the dotted minim
 ("<df, af'>8 \\cu <f' af> \\cl \\clef treble <f' af>~<f af>2. |",
  "<df, af'>8_( \\cu <f' af> \\cl \\clef treble <f' af>~<f af>2.) |"),
 # b11: LH slur over the chords
 ("r8 <f af>4 <df' f>4. <af df> |", "r8 <f af>4( <df' f>4. <af df>) |"),
 # b15-16: one LH slur under the chords
 ("\\tuplet 2/3 {r8\\pp \\clef treble <f gf bf>--~}", "\\tuplet 2/3 {r8\\pp \\clef treble <f gf bf>--_(~}"),
 ("\\tuplet 2/3 {<c gf' bf>-- <df gf bf>--} <bf df gf>4.--|", "\\tuplet 2/3 {<c gf' bf>-- <df gf bf>--} <bf df gf>4.--)|"),
 # b19 and b21: LH slur under the group
 ("\\tuplet 6/9 {gf8[ af c bf gf] }", "\\tuplet 6/9 {gf8[_( af c bf gf]) }"),
 ("\\tuplet 6/9 {gf8[ af df bf gf] }", "\\tuplet 6/9 {gf8[_( af df bf gf]) }"),
 # b20: RH slur; LH no tenutos (the dashes in Fromont are ledger lines), slur above
 ("r8 <gf c ef gf>-- <gf c ef gf>--\n<gf c ef gf>-- <gf c ef gf>-- <af c ef af>-- <gf c ef gf>4.-- |",
  "r8 <gf c ef gf>--( <gf c ef gf>--\n<gf c ef gf>-- <gf c ef gf>-- <af c ef af>-- <gf c ef gf>4.--) |"),
 ("\\stemUp r8 \\stemNeutral <gf c ef>--_( <gf c ef>--\n<gf c ef>-- <gf c ef>-- <af c ef>-- <gf c ef>4.--) |",
  "\\stemUp r8 \\stemNeutral <gf c ef>^( <gf c ef>\n<gf c ef> <gf c ef> <af c ef> <gf c ef>4.) |"),
 # b22: RH slur; LH slur above (tenutos kept: Fromont has them here)
 ("r8 <gf bf ef gf>-- <gf bf ef gf>--\n<gf bf ef gf>-- <gf bf ef gf>-- <af c f af>-- <gf bf ef gf>4.-- |",
  "r8 <gf bf ef gf>--( <gf bf ef gf>--\n<gf bf ef gf>-- <gf bf ef gf>-- <af c f af>-- <gf bf ef gf>4.--) |"),
 ("\\stemUp r8 \\stemNeutral <gf bf ef>--_( <gf bf ef>--", "\\stemUp r8 \\stemNeutral <gf bf ef>--^( <gf bf ef>--"),
 # b24: bass clef for chords 1-6, treble before chord 7
 ("\\stemUp r8 \\clef treble <bf df gf> <bf df gf> <bf df gf> <bf df gf>\n<c ef af> <bf df gf> <df gf bf> <ef gf bf> |",
  "\\stemUp r8 <bf df gf> <bf df gf> <bf df gf> <bf df gf>\n<c ef af> <bf df gf> \\clef treble <df gf bf> <ef gf bf> |"),
 # b33: LH slur over G-flat4 F4 D4 E-flat4
 ("\\stemUp ef4. \\stemDown gf''8*3/2[ f d ef] |", "\\stemUp ef4. \\stemDown gf''8*3/2[( f d ef]) |"),
 # b35-36: Fromont slurs the first LH group only (simile after)
 ("af,\\( c f af\\cu c f\\)\\cl cf,\\( ff af\\cu cf ff af\\)\\cl |", "af, c f af\\cu c f\\cl cf, ff af\\cu cf ff af\\cl |"),
 ("df,,,16\\( af' df f\\cu af df\\)\\cl\naf,\\( c f af\\cu c f\\)\\cl b,,\\( e gs\\cu b gs' e\\)\\cl |",
  "df,,,16 af' df f\\cu af df\\cl\naf, c f af\\cu c f\\cl b,, e gs\\cu b gs' e\\cl |"),
 # b55-57: slur over each LH semiquaver group
 ("df,16 ef gf bf df ef r4.", "df,16( ef gf bf df ef) r4."),
 ("c,16 gf' bf c ef gf bf4.", "c,16( gf' bf c ef gf) bf4."),
 ("af16 bf df f af bf r4.", "af16( bf df f af bf) r4."),
 # b58: bass clef from the start of the bar
 ("f16( af bf df f af) r4. \\clef bass <gf, c>4. |", "\\clef bass f16( af bf df f af) r4. <gf, c>4. |"),
 # b66: no rests in the RH; b67: crotchet rest + quaver rest; b68: no rests; b69: no rest
 ("r4\\pp^\\markup\\italic\"morendo jusqu'à la fin\" s8 r4 s8 r4 s8 |", "s4^\\pp^\\markup\\italic\"morendo jusqu'à la fin\" s8 s4 s8 s4 s8 |"),
 ("r4 s8 cf4.( df) |", "r4 r8 cf4.( df) |"),
 ("r4 s8 r4 s8 r4 s8 |", "s8*9 |"),
 ("r4 s8  cf'4.( df) |", "s4.  cf'4.( df) |"),
]
def apply(text):
    for old, new in FIXES:
        assert text.count(old) == 1, ('not exactly once', old, text.count(old))
        text = text.replace(old, new)
    return text
if __name__ == '__main__':
    import sys
    for f in sys.argv[1:]:
        t = open(f).read(); open(f, 'w').write(apply(t)); print('fixed', f, len(FIXES))
