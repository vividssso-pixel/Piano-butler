#!/usr/bin/env python3
"""Warm-up 1 "Rag doll" in the app and in Read & listen, as Handbook p. 19 draws it since 25 Dec (8ecff49):
the player sits tall, back and head upright, and the arm swings forward and back from the shoulder (her 25 Dec 16:36
"허리랑 고개 숙이지 않고 ㅎㅎ 팔의 회전축만 느끼도록", 16:37 forward and back, not a full circle; 17:01 no shoulder
pads, no hatching on the body). The board's Dollhouse request of 25 Dec ("THE PAGE IS FINAL ... YOURS NOW").

  python3 _workspace/night-0102/dollhouse/p-armswing.py          (dry run: says what it would change)
  python3 _workspace/night-0102/dollhouse/p-armswing.py --go     then: node tools/precompile.js
                                                                 then: python3 _workspace/dollhouse/posture-figure-1225/make_read.py

drills.src.html: new pbfArmSwing (pbfig.py armswing_seated in JS, in the pen block, so pen.js gets it); wuRagdoll
draws it (the moving warm-up card and Read & listen's warm.js); the Lesson Book's "Watch it move" (ExRagDoll) and the
still picture PB_ART.ragdoll (its old baked string goes) follow; the words, English and Korean: ARM_EXERCISES, the
posture checklist's "Sit tall" line, the warm-up cards. make_read.py: its cut marker and warm.js's head line.
Refuses unless drills.src.html is the file of f0904fa9 (md5 c1f6b97c...), and refuses a second run."""
import io, sys, hashlib, os
GO = '--go' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
SRC, MR = 'drills.src.html', '_workspace/dollhouse/posture-figure-1225/make_read.py'
s = io.open(SRC, encoding='utf-8', newline='').read()
if 'function pbfArmSwing(' in s: sys.exit('already done: drills.src.html has pbfArmSwing')
md5 = hashlib.md5(s.encode('utf-8')).hexdigest()
if md5 != 'c1f6b97c9bfaa3ca212b561bba33906b': sys.exit('drills.src.html is not the file this was tested on (md5 %s); stop' % md5)
arm = io.open(os.path.join(HERE, 'armswing.js'), encoding='utf-8').read()
wu = io.open(os.path.join(HERE, 'wu.js'), encoding='utf-8').read()
lines = s.split('\n')
def one(pre):
    hits = [i for i, l in enumerate(lines) if l.startswith(pre)]
    if len(hits) != 1: sys.exit('%d lines start with %r' % (len(hits), pre))
    return hits[0]
# 1. the drawing, right after pbfRagdoll (kept, unused), before warm-up 3
i = one('// warm-up 3, from above: the whole arm skates')
lines[i:i] = arm.rstrip('\n').split('\n')
# 2. wuRagdoll: the old jointed doll (WU_RAG, WU_RAG_UP) out
a, b = one('// 1. rag doll: flop and shake'), one('// 2. elbow wings, on the stool')
lines[a:b] = wu.rstrip('\n').split('\n')
# 3. the Lesson Book's "Watch it move": the same moving picture
a = one('function ExRagDoll({ u }) {'); b = one('function ExBridge({ u }) {')
lines[a:b] = ["function ExRagDoll({ u }) {",
  "  // sitting tall, the arm swings forward and back from the shoulder (Handbook p. 19; the same drawing as the warm-up card)",
  "  return <PenArt shapes={wuRagdoll(u, penWho('girl'))} vb={[0, 0, 150, 172]} style={{maxWidth:220,margin:'0 auto'}}/>;",
  "}"]
# 4. the still picture: drawn live, its old baked string out
a = one('"ragdoll": "<svg viewBox=\\"0 0 150 172\\">'); del lines[a]
s = '\n'.join(lines)
R = [
 ("  // warm-ups 2 to 6 as they stand still (1, the rag doll, keeps its first drawing until its page is final; the moving ones are WARM_UPS' own functions)\n  wings:",
  "  // the six warm-ups as they stand still (the moving ones are WARM_UPS' own functions)\n  ragdoll: () => penSvg(wuRagdoll(null, penWho('girl')), { vb: [0, 0, 150, 172] }),\n  wings:"),
 ("    how: ['Flop forward and let both arms hang heavy.', 'Shake them loose from the shoulders.', 'Float the hands up and set them gently on the keys.'],\n    howKo: ['앞으로 축 늘어지며 두 팔을 무겁게 늘어뜨려요.', '어깨부터 털어서 힘을 빼요.', '손을 둥실 올려서 건반 위에 살포시 내려놓아요.'],\n    watch: 'Shoulders stay down when the arms come up.', watchKo: '팔이 올라올 때도 어깨는 내려가 있어요.' },",
  "    how: ['Sit tall on the stool, back and head upright. Let both arms hang heavy.', 'Swing the arms forward and back from the shoulders: feel where they turn.', 'Float the hands up and set them gently on the keys.'],\n    howKo: ['의자에 곧게 앉아 허리와 고개를 세워요. 두 팔은 무겁게 늘어뜨려요.', '어깨를 축으로 팔을 앞뒤로 흔들어요: 팔이 어디서 도는지 느껴 봐요.', '손을 둥실 올려서 건반 위에 살포시 내려놓아요.'],\n    watch: 'The back and head stay still: only the arms swing. Shoulders stay down.', watchKo: '허리와 고개는 가만히, 팔만 흔들어요. 어깨는 내려가 있어요.' },"),
 ("'Rag doll: hang, shake, then sit tall and float up'],", "'Rag doll: sit tall, swing the arms from the shoulders, then float up'],"),
 ("'헝겊 인형: 늘어뜨리고, 털고, 곧게 앉아 둥실 올려요'],", "'헝겊 인형: 곧게 앉아 어깨에서 팔을 흔들고, 둥실 올려요'],"),
 ("t('Flop forward, arms hanging heavy. Shake them loose. Float the hands up onto the keys.', '앞으로 털썩 숙여 팔을 무겁게 늘어뜨려요. 흔들어 힘을 빼요. 손을 둥실 올려 건반 위에 내려놓아요.')",
  "t('Sit tall, arms hanging heavy. Swing them from the shoulders. Float the hands up onto the keys.', '곧게 앉아 팔을 무겁게 늘어뜨려요. 어깨에서부터 팔을 앞뒤로 흔들어요. 손을 둥실 올려 건반 위에 내려놓아요.')"),
]
for old, new in R:
    if s.count(old) != 1: sys.exit('expected once, found %d: %r' % (s.count(old), old[:70]))
    s = s.replace(old, new)
for w in ('Flop forward', 'flop and shake', 'WU_RAG'):
    if w in s.split('function pbfRagdoll(')[0] + s.split('// warm-up 3, from above')[1]: sys.exit('left over: ' + w)
m = io.open(MR, encoding='utf-8', newline='').read()
M = [("w1, w2 = f('// 1. rag doll: flop and shake')", "w1, w2 = f('// 1. rag doll: sitting tall on the stool')"),
     ("// 25 Dec 2026: the book's new person (number 1, the rag doll, still its first drawing: its page is being changed). These",
      "// 25 Dec 2026: the book's new person (2 Jan 2027: number 1, the rag doll, sits tall and swings the arm, as Handbook p. 19). These")]
for old, new in M:
    if m.count(old) != 1: sys.exit('make_read.py: expected once: %r' % old[:60])
    m = m.replace(old, new)
print('drills.src.html: %d -> %d bytes; make_read.py: 2 lines' % (len(io.open(SRC, encoding='utf-8', newline='').read().encode()), len(s.encode())))
if GO:
    io.open(SRC, 'w', encoding='utf-8', newline='').write(s); io.open(MR, 'w', encoding='utf-8', newline='').write(m)
    print('written. Next: node tools/precompile.js && python3 ' + MR)
else: print('dry run: nothing written (--go writes)')
