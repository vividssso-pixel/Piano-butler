#!/usr/bin/env python3
# p46 (her 24 Dec 23:35 "계속 추천대로": more to ask where a child who practises every day meets the same few questions; on top of 887e1cc).
# No new music is written: what is there is asked in more keys, and the Grade 2 pairs are filled in.
#   1. Grade 2 two notes: 7 pairs (white keys only) to 12: every major 3rd and perfect 5th from middle C whose two names the app spells
#      right (C-E, D-F♯, E♭-G, E-G♯, F-A, G-B; C-G, C♯-G♯, D-A, E♭-B♭, E-B, F-C). 14 questions to 24. The test only; the lesson keeps its white keys.
#   2. Two parts, Grades 6 to 8 (the choosing page): a passage on white keys is heard in A, B♭, C or D (moved -3, -2, 0 or +2 semitones;
#      these keys' sharps and flats are the ones the app names: F♯ C♯ G♯, B♭ E♭). Grade 8: 6 passages to 18 hearings; Grade 6: 12 to 42; Grade 7: 10 to 40.
#      A passage that has a sharp or a flat of its own stays where it is.
#   3. The home note (Grade 1): each phrase in four keys the same way (16 questions to 64).
# Not done: the Grade 7-8 memory phrases (8 to 10): they are read from notation, and new ones have to be written.
# Usage: python3 p46.py drills.src.html      (then tools/precompile.js)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
n0 = len(s)
def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count:
        raise SystemExit('p46: expected %d of %r, found %d' % (count, old[:90], c))
    s = s.replace(old, new)

# 1. Grade 2 two notes
rep("""const L2_G2 = [[0, 4], [5, 9], [7, 11], [0, 7], [2, 9], [4, 11], [5, 12]];   // a major 3rd or a perfect 5th, on white keys""",
    """const L2_G2 = [[0, 4], [5, 9], [7, 11], [0, 7], [2, 9], [4, 11], [5, 12]];   // a major 3rd or a perfect 5th, on white keys
const L2_G2X = [[0, 4], [2, 6], [3, 7], [4, 8], [5, 9], [7, 11], [0, 7], [1, 8], [2, 9], [3, 10], [4, 11], [5, 12]];   // p46, the test: every major 3rd and perfect 5th from middle C that lwLet spells right (C-E, D-F♯, E♭-G, E-G♯, F-A, G-B; C-G, C♯-G♯, D-A, E♭-B♭, E-B, F-C)""")
rep("""/* p43: no octave pair: its two notes have one name */ : L2_G2; let p, ask, g = 0;""", """/* p43: no octave pair: its two notes have one name */ : L2_G2X; let p, ask, g = 0;""")

# 2. two parts in four keys
rep("""[hp] = useState(() => hpTwo(ptsPart(P, 'lo', ptsLen(P)).map(o => [o.k, o.d]), ptsPart(P, 'hi', ptsLen(P)).map(o => [o.k, o.d]), x.ask));""",
    """[hp] = useState(() => { const tr = P.hi.concat(P.lo).every(y => [0, 2, 4, 5, 7, 9, 11].includes(((y[0] % 12) + 12) % 12)) ? pick([-3, -2, 0, 2]) : 0, PT = { hi: P.hi.map(y => [y[0] + tr, y[1]]), lo: P.lo.map(y => [y[0] + tr, y[1]]) };   // p46: a white-key passage is heard in A, B♭, C or D
    return { ...hpTwo(ptsPart(PT, 'lo', ptsLen(PT)).map(o => [o.k, o.d]), ptsPart(PT, 'hi', ptsLen(PT)).map(o => [o.k, o.d]), x.ask), PT, tr }; });""")
rep("""play={() => ptsPlay(P, ptsLen(P), bpm)} bpm={bpm} opts={hp.opts} oi={hp.oi} show={P.hi.concat(P.lo).map(p => p[0])}""",
    """play={() => ptsPlay(hp.PT, ptsLen(hp.PT), bpm)} bpm={bpm} opts={hp.opts} oi={hp.oi} show={hp.PT.hi.concat(hp.PT.lo).map(p => p[0])}""")

# 3. the home note in four keys
rep("""[hp] = useState(() => hpPick([tonic], hpMix([2, 4, 7, -5, -3]).slice(0, 2).map(d => [tonic + d])));""",
    """[tr] = useState(() => pick([-3, -2, 0, 2])), [hp] = useState(() => hpPick([tonic + tr], hpMix([2, 4, 7, -5, -3]).slice(0, 2).map(d => [tonic + tr + d])));   // p46: the phrase is heard in four keys""")
rep("""play={() => (lwPlay(keys.map((k, j, a) => [k, j === a.length - 1 ? 2 : 1]), 100) * 0.6 + 0.3) * 1000} opts={hp.opts} oi={hp.oi} show={[tonic]}""",
    """play={() => (lwPlay(keys.map((k, j, a) => [k + tr, j === a.length - 1 ? 2 : 1]), 100) * 0.6 + 0.3) * 1000} opts={hp.opts} oi={hp.oi} show={[tonic + tr]}""")

open(P, 'w', encoding='utf-8').write(s)
print('p46 ok: %d -> %d chars' % (n0, len(s)))
