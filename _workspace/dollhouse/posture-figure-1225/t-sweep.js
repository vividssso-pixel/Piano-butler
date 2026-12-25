// every slider position of the stool toy: no NaN in the drawing, no jump between neighbours, the checks as numbers
const fs = require('fs'), vm = require('vm');
const src = ['pf-core.js', 'pf-baked.js', 'pf-sit.js', 'pf-hand.js', 'pf-more.js'].map(f => fs.readFileSync(f, 'utf8').replace(/if \(typeof module[^\n]*\n?/g, '')).join('\n');
const app = fs.readFileSync('pf-app-sit.js', 'utf8');
const ctx = { t: (a) => a, PEN_C: '#e4572e', PEN_G: '#2e8a6e', penWho: (d) => d, penText: (x, y, text, o) => ({ k: 'tx', x, y, text }) }; vm.createContext(ctx);
vm.runInContext(src + '\n' + app + '\nthis.API = { sitPose376, sitChecks376, penSitShapes, pbfHand, pbfFront, pbfRagdoll, pbfWings, pbfGlide };', ctx);
const A = ctx.API; let bad = 0, n = 0, maxJump = 0, where = '';
const grid = {};
for (const up of [false, true]) for (let y = 100; y <= 130; y++) for (let x = 88; x <= 132; x++) {
  const p = A.sitPose376(y, x, up), ck = A.sitChecks376(p), svg = A.penSitShapes(y, x, up, ck)[0].svg; n++;
  if (/NaN|undefined|Infinity/.test(svg)) { bad++; if (bad < 5) console.log('NaN at', y, x, up); }
  grid[[y, x, up]] = p;
  for (const q of [grid[[y - 1, x, up]], grid[[y, x - 1, up]]]) if (q) { const j = Math.max(Math.hypot(p.E[0] - q.E[0], p.E[1] - q.E[1]), Math.hypot(p.K[0] - q.K[0], p.K[1] - q.K[1]), Math.abs(p.lean - q.lean), Math.hypot(p.A[0] - q.A[0], p.A[1] - q.A[1]), Math.abs(p.bx - q.bx)); if (j > maxJump) { maxJump = j; where = [y, x, up].join(','); } }
}
console.log(n, 'stool positions;', bad, 'with a broken number; largest step between neighbours', maxJump.toFixed(2), 'cm at', where);
const show = (y, x, up) => { const p = A.sitPose376(y, x, up), c = A.sitChecks376(p); return `y${y} x${x}${up ? ' box' : ''}: seat ${p.seat} hx ${p.hx.toFixed(1)} lean ${p.lean.toFixed(1)} down ${p.down.toFixed(1)} ahead ${p.ahead.toFixed(1)} feet ${p.feet} → ${c.map(k => k.id + (k.ok ? '✓' : '✗')).join(' ')}`; };
[[114, 100], [127, 100], [104, 100], [114, 124], [114, 90], [100, 100], [100, 88], [130, 132], [130, 88], [100, 132], [100, 100, true], [110, 100], [118, 100], [112, 104], [116, 96]].forEach(a => console.log(show(a[0], a[1], !!a[2])));
// where is "all three right"?
let okc = 0, ys = new Set(), xs = new Set(); for (let y = 100; y <= 130; y++) for (let x = 88; x <= 132; x++) { const c = A.sitChecks376(A.sitPose376(y, x, false)); if (c.every(k => k.ok)) { okc++; ys.add(y); xs.add(x); } }
console.log('all three right at', okc, 'of 1395 positions: height', Math.min(...ys), 'to', Math.max(...ys), ', distance', Math.min(...xs), 'to', Math.max(...xs));
// the other drawings over their whole range
let b2 = 0; const V = { s: 1, ox: 75, oy: 162, w: 1.05 };
for (let i = 0; i <= 100; i++) { for (const s of [A.pbfFront(V, i / 100, { mark: '#000' }), A.pbfWings(V, i / 100, { arrows: true, gap: true }), A.pbfRagdoll(V, i / 100, { swing: 7 * Math.sin(i), ticks: true, keys: 1 }), A.pbfGlide(V, i / 100).svg]) if (/NaN|undefined|Infinity/.test(s)) b2++; }
const poses = [[82, 56, 20, -17, -2], [9, 7, 5, 10, -5], [72, 55, -37, 15, -2], [20, 80, 22, -16, -2], [80, 55, 22, -40, -18], [82, 60, 36, 26, 14], [84, 62, 30, 28, 18]]; let b3 = 0;
for (const P of poses) for (const Q of poses) for (let i = 0; i <= 10; i++) { const a = P.map((v, k) => v + (Q[k] - v) * i / 10); for (const o of [{}, { ball: 1 }, { lift: 6 }, { press: 0.4 }]) if (/NaN|undefined|Infinity/.test(A.pbfHand({ s: 5.2, ox: 222, oy: 118, w: 1.3 }, a, o).svg)) b3++; }
console.log('front, wings, rag doll, glide over their range: broken', b2, '; the hand between every two shapes: broken', b3);
{ const p = A.sitPose376(112, 112, false), q = A.sitPose376(112, 111, false), r = A.sitPose376(113, 112, false); const d = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]).toFixed(2);
  console.log('at 112,112 against x 111: E', d(p.E, q.E), 'K', d(p.K, q.K), 'A', d(p.A, q.A), 'bx', (p.bx - q.bx).toFixed(2), '| against y 113: E', d(p.E, r.E), 'K', d(p.K, r.K), 'bx', (p.bx - r.bx).toFixed(2), 'bx now', p.bx.toFixed(2), r.bx.toFixed(2)); }
