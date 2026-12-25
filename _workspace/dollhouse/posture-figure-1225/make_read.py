#!/usr/bin/env python3
"""Read & listen's moving posture drawings, made from the app's own code (her 12 Nov: "taken from drills.src.html
so they never drift"; 25 Dec 2026: the book's new person).

  python3 _workspace/dollhouse/posture-figure-1225/make_read.py [drills.src.html] [books/read]

Writes two files into the reader's folder:
  pen.js   the pen block of drills.src.html (with the pbf* drawing code), the stool's two functions, HAND_POSES,
           then read_penui.js (the lens's own code: chips, sliders, the finger numbers). The same cut as
           _workspace/book-v3/readpage.py's _penlib(), without the baked finger frames (they are drawn live now).
  warm.js  the six warm-ups: the app's own six functions, drawn when a frame is asked for (no frames kept)."""
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'books/read'
s = io.open(SRC, encoding='utf-8').read().split('\n')
def f(pre):
    hits = [i for i, l in enumerate(s) if l.startswith(pre)]
    if len(hits) != 1: sys.exit('%d lines start with %r' % (len(hits), pre))
    return hits[0]
if not any(l.startswith('function pbfChain(') for l in s): sys.exit('this drills.src.html has no pbf drawing code (run p49.py first)')
a, b = f("const PEN_N = '#26296b'"), f("if (typeof module !== 'undefined' && module.exports) module.exports = { penPlace")
c, d, h1, h2 = f('const penWho ='), f('const penLimbPair ='), f('const HAND_POSES = {'), f('const HAND_LENS =')
pe = s[f('const pEase =')]
ui = io.open(os.path.join(HERE, 'read_penui.js'), encoding='utf-8').read()
pen = "const t = (en) => en; const LANG = 'en';\n" + pe + '\n' + '\n'.join(s[a:b] + s[c:d + 1] + s[h1:h2]) + '\n' + ui
io.open(os.path.join(OUT, 'pen.js'), 'w', encoding='utf-8', newline='').write(pen)

L0 = f('function pLerpJ('); L1 = next(i for i in range(L0, L0 + 40) if s[i] == '}' or (i == L0 and s[i].endswith('}')))
w1, w2 = f('// 1. rag doll: flop and shake'), f("// Phase 450 (her 2026-10-12 19:17, on the tipped-boat thumb")
body = '\n'.join('    ' + l for l in [s[f(p)] for p in ('const RH_GOOD =', 'const pLerp =', 'const penPoly =', 'const penCurve =')] + s[L0:L1 + 1] + s[w1:w2])
warm = """// Read & listen: the six warm-ups, moving while the Butler explains them (her 11 Nov 2026).
// 25 Dec 2026: the book's new person (number 1, the rag doll, still its first drawing: its page is being changed). These are the app's own six functions (cut from drills.src.html by
// _workspace/dollhouse/posture-figure-1225/make_read.py), drawn with pen.js's code when a frame is asked for; no
// frames are kept in this file. window.WARM[id] = { ms, f: [[t, svg], ...] }, as the reader expects.
(function () {
  function init() {
%s
    const LIST = { ragdoll: [wuRagdoll, 'girl', [0, 0, 150, 172], 4200], wings: [wuWings, 'girl', [0, 0, 150, 172], 3600], glide: [wuGlide, 'girl', [0, 0, 220, 160], 4400],
      dive: [wuDive, 'girl', [0, 0, 220, 172], 2400], bridge: [wuBridge, '', [34, 26, 258, 126], 3000], balloon: [wuBalloon, 'girl', [0, 0, 220, 172], 3200] };
    const STEP = 70, W = {};
    Object.keys(LIST).forEach(id => { const [fn, who, vb, ms] = LIST[id], n = Math.ceil(ms / STEP), memo = [];
      W[id] = { ms, f: Array.from({ length: n }, (_, i) => ({ 0: i * STEP, get 1() { return memo[i] || (memo[i] = penSvg(fn(i * STEP / ms, who), { vb })); } })) }; });
    window.WARM = W;
  }
  // the drawing code lives in pen.js: use it if it is there, wait for it if it is on its way, fetch it if not
  const ready = () => typeof penSvg === 'function' && typeof pbfChain === 'function';
  let tries = 0; const wait = () => ready() ? init() : ++tries < 300 ? setTimeout(wait, 80) : null;   // an older pen.js still in the browser's cache has no such code: then no warm-up is drawn until the page is opened again
  if (ready()) init();
  else if (window.__penLoading) wait();
  else { window.__penLoading = 1; const sc = document.createElement('script'); sc.src = 'pen.js'; sc.onload = wait; document.head.appendChild(sc); }
})();
""" % body
io.open(os.path.join(OUT, 'warm.js'), 'w', encoding='utf-8', newline='').write(warm)
print('pen.js %d bytes, warm.js %d bytes' % (len(pen.encode('utf-8')), len(warm.encode('utf-8'))))
