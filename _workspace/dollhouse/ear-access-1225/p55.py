#!/usr/bin/env python3
"""p55: no step asks what another step already asks (her 25 Dec 2026 21:20 "필요없는거면 없애도 돼. 간결하지만 꼭 필요한 것들
중복 없이"). On top of p54. 59 steps to 53; the 34 exam tests all stay. Compared by their questions, 400 drawn of each:
  listen-4:23 (a 2nd or a 3rd)      the same notes as the step before it
  listen-4:24 (add the 4th and 5th) the Grade 3 test's four answers
  listen-4:45 (any position)        the same 19 triads as the Grade 4 test
  listen-4:34 (the lower part)      joined to 33: one step, told first which part
  ear-prep:5  (which note was it?)  five notes only; the same act as singing the keynote back
  listen-write:3 (the tune's shape) the same act as "Which shape?"
Grade 4's tests take their steps from the skills, as every other grade does. The two last stay drills in their own chapters."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if "{ n: 45, t: 'mid'" not in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
def line(start):
    global s
    if s.count(start) != 1: sys.exit('expected 1, found %d: %r' % (s.count(start), start))
    i = s.index(start); s = s[:i] + s[s.index('\n', i) + 1:]
line("  { n: 23, t: 'iv', kind: 'iname'"); line("  { n: 24, t: 'iv', kind: 'iname'"); line("  { n: 34, t: 'two', kind: 'd2'"); line("  { n: 45, t: 'mid', kind: 'tq'")
rep("{ n: 33, t: 'two', kind: 'd2', ask: 'hi', en: 'Two intervals: sing the higher part', ko: '음정 두 개: 윗줄 부르기', time: 60 }", "{ n: 33, t: 'two', kind: 'd2', ask: 'any', en: 'Two intervals: sing the part you are told', ko: '음정 두 개: 알려 준 줄 부르기', time: 60 }")
rep("{ n: 25, t: 'iv', kind: 'iname', set: [2, 3, 4, 5, 6, 7, 8], en: 'Add the 6th, the 7th and the octave', ko: '6도, 7도, 옥타브 더하기', time: 60 }", "{ n: 25, t: 'iv', kind: 'iname', set: [2, 3, 4, 5, 6, 7, 8], en: 'Sing up and name it: to the octave', ko: '올라가며 부르고 이름: 옥타브까지', time: 60 }")
rep("  if (lv.kind === 'd2') { const { x, key } = fresh(() => pick(L4_TWO)); return { ...base, pr: x, ask: lv.ask, ...hpLines(x, lv.ask), answer: 'ok', choices: [], key }; }",
    "  if (lv.kind === 'd2') { const { x, key } = fresh(() => pick(L4_TWO)), ask = lv.ask === 'any' ? pick(['hi', 'lo']) : lv.ask; return { ...base, pr: x, ask, ...hpLines(x, ask), answer: 'ok', choices: [], key }; }")
for a in ("['listen-4', 23], ", "['listen-4', 24], ", "['listen-4', 34], ", "['listen-4', 45], "): rep(a, "")
rep(", ['ear-prep', 5, null, 'Grade 1']]", "]")
rep("['listen-sing', 14, 'Prelim'], ['listen-write', 3], ", "['listen-sing', 14, 'Prelim'], ")
rep("Low or high, up or down, and which note it was.", "Low or high, up or down.")
rep("위인지 아래인지, 그리고 어느 음이었는지.", "위인지 아래인지.")
i = s.index("    if (lt) path = L4_STEPS.filter("); j = s.index("    else for (const sk of EAR_SKILLS) {", i)
s = s[:i] + "    if (lt) { d = 'listen-4'; n = L4_STEPS.find(q => q.t === lt && q.exam).n; }   // Grade 4's test is the last of its own steps\n" + s[j:].replace("    else for (const sk of EAR_SKILLS) {", "    for (const sk of EAR_SKILLS) {", 1)
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p55 applied to', F)
