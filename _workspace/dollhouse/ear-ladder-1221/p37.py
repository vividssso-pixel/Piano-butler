# p37 (her 23 Dec 19:38: the whole of ear training, usable, useful, competitive). Part 1 of the audit's fixes:
# (1) More music. Every clap-back test had six hand-written passages (soon known by heart). New passages are built only from
#     the bars of the hand-written ones of the same test and metre, under the same counts; the Prelim echo, the tunes to sing
#     back (Prelim, Grade 1, Grades 2-3) get more too. Lists are made once from a fixed seed; the first entries are the old ones.
# (2) The real Prelim and Grade 1 tasks are steps of the ladders (they were stood in for by "same or different" twice and
#     "which shape"): tap every beat and keep going, echo two bars, sing three notes / five or six notes, sing a tune with its rhythm.
# (3) Small: the interval naming steps use any of the six keynotes (was C only); the first triad steps eight roots (was four);
#     "Which rhythm" and "Which shape" never ask the same one twice running.
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
def once(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('count %d (want %d) for %r' % (c, n, a[:100]))
    s = s.replace(a, b)
if 'const LW_CLAP_X' in s: sys.exit('already applied')

# ---------- (1) pools ----------
POOLS = r"""
// ─── More music for the ear tests (23 Dec audit: every clap-back test had six passages, soon known by heart) ───
// A new passage is made only of bars from the hand-written passages of the same test and metre, in a new order, and keeps
// their counts (how many quaver pairs, dotted bars, triplets ...). The lists are made once, from a fixed seed, so passage 37
// is the same on every device. The first entries of each list are the hand-written ones (the books and the teacher's copy
// still print only those).
const earRng = (seed) => () => { seed = (seed + 0x6D2B79F5) | 0; let x = Math.imul(seed ^ (seed >>> 15), 1 | seed); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296; };
const earShuffle = (a, rnd) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const clapBarsOf = (items) => { const out = [[]]; items.forEach(it => { if (it[0] === 'ts') return; if (it[0] === '|' || it[0] === '||') out.push([]); else out[out.length - 1].push(it); }); return out.filter(b => b.length); };
const clapBarKey = (b) => b.map(it => it[0]).join(' ');
const clapCount = (bars, kind) => bars.reduce((a, b) => a + b.filter(it => it[0] === kind).length, 0);
const clapVaried = (bars) => new Set(bars.slice(0, -1).map(clapBarKey)).size > 1;
function clapMore(list, want, seed, ok) {
  const rnd = earRng(seed), by = {};
  list.forEach(items => { const m = items[0][1], bars = clapBarsOf(items), B = by[m] || (by[m] = { free: [], last: [], seen: {}, n: bars.length });
    bars.forEach((b, j) => { const to = j === bars.length - 1 ? B.last : B.free, k = clapBarKey(b); if (!to.some(x => clapBarKey(x) === k)) to.push(b); }); B.seen[bars.map(clapBarKey).join('|')] = 1; });
  const pools = Object.keys(by).map(m => { const B = by[m]; let seqs = [[]]; for (let j = 0; j < B.n - 1; j++) seqs = seqs.flatMap(sq => B.free.map(b => sq.concat([b])));
    seqs = seqs.flatMap(sq => B.last.map(l => sq.concat([l]))).filter(bars => !B.seen[bars.map(clapBarKey).join('|')] && ok(bars, +m));
    return earShuffle(seqs, rnd).map(bars => [['ts', +m]].concat(bars.flatMap((b, j) => b.map(it => it.slice()).concat([[j === bars.length - 1 ? '||' : '|']])))); });
  const out = []; for (let i = 0; out.length < want && pools.some(p => p.length > i); i++) pools.forEach(p => { if (p[i] && out.length < want) out.push(p[i]); });
  return out;
}
const CLAP_MORE = 120;
const clapOneLong = (bars) => clapCount(bars.slice(0, -1), 'h') <= 1;
const LW_CLAP_X = LW_CLAP.concat(clapMore(LW_CLAP, CLAP_MORE, 11, (bars) => { const p = clapCount(bars, 'p'); return p >= 1 && p <= 3 && clapOneLong(bars) && clapVaried(bars); }));
const L2_CLAP_X = L2_CLAP.concat(clapMore(L2_CLAP, CLAP_MORE, 23, (bars) => clapCount(bars, 'qd') === 1 && clapCount(bars, 'p') <= 3 && clapOneLong(bars)));
const L4_CLAP_X = L4_CLAP.concat(clapMore(L4_CLAP.map(P => P.items), CLAP_MORE, 41, (bars) => { const h = clapCount(bars, 'ds') + clapCount(bars, 'er') + clapCount(bars, 'qd');
  return h >= 3 && h <= 4 && clapCount(bars, 'er') <= 1 && clapCount(bars, 'qd') <= 1 && clapCount(bars, 'ds') >= 1 && clapOneLong(bars) && clapVaried(bars); }).map(items => ({ m: items[0][1], items })));
const CLAP_SYNC = { 'e q e': 1, 'e q e q': 1, 'e q q e': 1 };
const L5_CLAP_X = L5_CLAP.concat(clapMore(L5_CLAP.map(P => P.items), CLAP_MORE, 53, (bars) => { const t3 = clapCount(bars, 't3');
  return bars.filter(b => CLAP_SYNC[clapBarKey(b)]).length === 1 && t3 >= 1 && t3 <= 2 && clapCount(bars, 's4') <= 1 && clapCount(bars, 'er') <= 1 && clapCount(bars, 'qd') <= 1 && clapOneLong(bars) && clapVaried(bars); }).map(items => ({ m: items[0][1], items })));
const CLAP_X = new Map([[L4_CLAP, L4_CLAP_X], [L5_CLAP, L5_CLAP_X]]);
// the Prelim echo: a first bar from the hand-written bars (the echoes' and the "same or different" bars), a second bar that ends on a held note
const LS_ECHO_X = (() => { const first = [], second = [], seen = {}, add = (to, k) => { if (!to.includes(k)) to.push(k); };
  LS_ECHO.forEach(c => { const h = c.length / 2, a = c.slice(0, h).join(' '), b = c.slice(h).join(' '); add(first, a); add(second, b); seen[a + '|' + b] = 1; });
  LS_R1.forEach(c => { const k = c.join(' '); add(first, k); if (c[c.length - 1] === '-') add(second, k); });
  const more = []; first.forEach(a => second.forEach(b => { if (!seen[a + '|' + b]) more.push((a + ' ' + b).split(' ')); }));
  return LS_ECHO.concat(earShuffle(more, earRng(7))); })();
// Prelim tunes to sing back (finger numbers, C position): three and five notes move by step; six notes may skip a 3rd twice.
// Five and six notes begin on 1, 3 or 5; five end on 1, 3 or 5, six on 1, 2 or 3 (as the hand-written ones do)
const EAR_SING = (() => { const walk = (len, skips, starts, ends, kinds) => { const out = []; const go = (f, sk) => { if (f.length === len) { if (ends.includes(f[len - 1]) && new Set(f).size >= kinds) out.push(f.join(' ')); return; }
      [-2, -1, 1, 2].forEach(d => { const x = f[f.length - 1] + d, big = Math.abs(d) === 2; if (x < 1 || x > 5 || (big && sk >= skips)) return; go(f.concat([x]), sk + (big ? 1 : 0)); }); };
    starts.forEach(st => go([st], 0)); return out; };
  const all = (len, more) => LS_SING[len].concat(more.filter(x => !LS_SING[len].includes(x)));
  return { 3: all(3, walk(3, 0, [1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 2)), 5: all(5, walk(5, 0, [1, 3, 5], [1, 3, 5], 3)), 6: all(6, walk(6, 2, [1, 3, 5], [1, 2, 3], 4)) }; })();
// Grade 1 tunes to sing back with their rhythm: C to G, two to four walks with at most one run-ning pair (a step apart),
// then a held note; they begin and end on C, E or G (as the hand-written ones do)
const LW_PH_X = (() => { const rnd = earRng(101), out = LW_PH.slice(), seen = {}, TRI = [28, 30, 32]; LW_PH.forEach(p => { seen[JSON.stringify(p)] = 1; }); let guard = 0;
  while (out.length < LW_PH.length + 60 && guard++ < 40000) { const k = 2 + Math.floor(rnd() * 3), pair = rnd() < 0.5 ? Math.floor(rnd() * k) : -1, durs = [];
    for (let b = 0; b < k; b++) { if (b === pair) durs.push(0.5, 0.5); else durs.push(1); } durs.push(2);
    const second = pair >= 0 ? durs.indexOf(0.5) + 1 : -1, ps = [TRI[Math.floor(rnd() * 3)]]; let zero = 0, ok = true;
    for (let j = 1; j < durs.length && ok; j++) { const r = rnd(), m = j === second ? 1 : r < 0.58 ? 1 : r < 0.92 ? 2 : 0; if (m === 0 && ++zero > 1) { ok = false; break; }
      const up = rnd() < 0.5 ? 1 : -1; let x = ps[j - 1] + up * m; if (x < 28 || x > 32) x = ps[j - 1] - up * m; if (x < 28 || x > 32) { ok = false; break; } ps.push(x); }
    if (!ok || !TRI.includes(ps[ps.length - 1]) || new Set(ps).size < (ps.length >= 4 ? 3 : 2)) continue;
    const ph = ps.map((p, j) => [p, durs[j]]), key = JSON.stringify(ph); if (seen[key]) continue; seen[key] = 1; out.push(ph); }
  return out; })();
// Grades 2 and 3 tunes: eight beats on the white keys within the octave from middle C: six beats of walks with at most one
// run-ning pair, then a note held for two; steps and 3rds; the only larger leap is G to the C above or back, once; B is
// reached and left by step; a note is repeated only into the last, held note; they end on C or G. All as the hand-written
// ones. Made once by _workspace/dollhouse/ear-ladder-1221/l2ph.js (seed 202) and kept here as a list.
const L2_PH_MORE = [[[12, 1], [9, 1], [5, 1], [4, 1], [0, 1], [2, 1], [0, 2]],
  [[12, 1], [11, 0.5], [12, 0.5], [9, 1], [7, 1], [9, 1], [12, 1], [7, 2]],
  [[0, 1], [2, 1], [5, 1], [4, 1], [5, 0.5], [4, 0.5], [7, 1], [7, 2]],
  [[12, 1], [7, 1], [4, 1], [5, 1], [7, 1], [9, 0.5], [11, 0.5], [12, 2]],
  [[12, 1], [9, 1], [11, 1], [12, 0.5], [11, 0.5], [9, 1], [5, 1], [7, 2]],
  [[12, 1], [11, 1], [12, 1], [7, 1], [9, 0.5], [7, 0.5], [4, 1], [0, 2]],
  [[0, 1], [4, 1], [7, 1], [4, 0.5], [2, 0.5], [4, 1], [5, 1], [7, 2]],
  [[12, 1], [11, 0.5], [12, 0.5], [7, 1], [9, 1], [5, 1], [2, 1], [0, 2]],
  [[0, 1], [4, 0.5], [2, 0.5], [0, 1], [4, 1], [5, 1], [4, 1], [0, 2]],
  [[7, 1], [12, 1], [11, 1], [9, 1], [7, 1], [5, 1], [7, 2]],
  [[4, 1], [5, 1], [7, 1], [4, 1], [7, 1], [9, 1], [7, 2]],
  [[7, 1], [9, 0.5], [11, 0.5], [9, 1], [12, 1], [11, 1], [12, 1], [7, 2]],
  [[4, 1], [5, 1], [4, 1], [0, 0.5], [2, 0.5], [5, 1], [9, 1], [12, 2]],
  [[4, 0.5], [5, 0.5], [4, 1], [7, 1], [9, 1], [11, 1], [12, 1], [7, 2]],
  [[7, 1], [5, 1], [9, 1], [5, 1], [2, 1], [4, 1], [0, 2]],
  [[12, 0.5], [11, 0.5], [12, 1], [9, 1], [7, 1], [12, 1], [9, 1], [7, 2]],
  [[12, 1], [11, 0.5], [9, 0.5], [5, 1], [2, 1], [0, 1], [2, 1], [0, 2]],
  [[4, 1], [2, 1], [0, 1], [4, 1], [5, 1], [7, 1], [12, 2]],
  [[7, 1], [9, 1], [5, 1], [4, 0.5], [2, 0.5], [0, 1], [4, 1], [0, 2]],
  [[4, 1], [0, 1], [2, 1], [5, 1], [7, 0.5], [5, 0.5], [7, 1], [12, 2]],
  [[0, 1], [2, 1], [5, 0.5], [4, 0.5], [2, 1], [5, 1], [4, 1], [7, 2]],
  [[4, 0.5], [5, 0.5], [7, 1], [12, 1], [9, 1], [7, 1], [4, 1], [7, 2]],
  [[4, 1], [5, 1], [2, 1], [4, 1], [5, 1], [9, 1], [7, 2]],
  [[12, 1], [11, 1], [9, 1], [5, 1], [7, 0.5], [9, 0.5], [7, 1], [12, 2]],
  [[12, 1], [9, 1], [11, 0.5], [9, 0.5], [11, 1], [12, 1], [9, 1], [7, 2]],
  [[12, 1], [9, 1], [12, 1], [7, 1], [5, 1], [4, 1], [0, 2]],
  [[0, 1], [4, 1], [0, 1], [4, 1], [2, 1], [5, 1], [7, 2]],
  [[0, 1], [2, 1], [5, 1], [7, 1], [12, 0.5], [11, 0.5], [9, 1], [7, 2]],
  [[4, 0.5], [2, 0.5], [5, 1], [2, 1], [0, 1], [4, 1], [2, 1], [0, 2]],
  [[4, 1], [2, 1], [0, 1], [4, 1], [7, 0.5], [5, 0.5], [7, 1], [12, 2]],
  [[7, 0.5], [9, 0.5], [7, 1], [5, 1], [4, 1], [5, 1], [2, 1], [0, 2]],
  [[12, 1], [11, 1], [12, 1], [7, 1], [5, 1], [9, 1], [12, 2]],
  [[0, 1], [4, 0.5], [5, 0.5], [2, 1], [4, 1], [5, 1], [2, 1], [0, 2]],
  [[4, 1], [2, 1], [4, 0.5], [5, 0.5], [9, 1], [11, 1], [12, 1], [7, 2]],
  [[0, 1], [4, 1], [2, 1], [5, 1], [7, 1], [5, 1], [7, 2]],
  [[4, 1], [7, 1], [12, 1], [11, 1], [9, 0.5], [11, 0.5], [9, 1], [7, 2]],
  [[4, 1], [2, 0.5], [0, 0.5], [2, 1], [0, 1], [4, 1], [5, 1], [7, 2]],
  [[12, 1], [9, 1], [7, 1], [12, 0.5], [11, 0.5], [9, 1], [7, 1], [7, 2]],
  [[0, 0.5], [2, 0.5], [5, 1], [7, 1], [9, 1], [12, 1], [11, 1], [12, 2]],
  [[4, 1], [2, 1], [5, 1], [4, 1], [5, 1], [7, 1], [12, 2]],
  [[12, 1], [11, 0.5], [9, 0.5], [11, 1], [12, 1], [9, 1], [5, 1], [7, 2]],
  [[12, 1], [7, 1], [9, 0.5], [7, 0.5], [4, 1], [5, 1], [4, 1], [0, 2]],
  [[4, 1], [0, 0.5], [2, 0.5], [0, 1], [2, 1], [5, 1], [4, 1], [0, 2]],
  [[12, 1], [7, 1], [5, 1], [7, 1], [4, 1], [5, 1], [7, 2]],
  [[7, 1], [5, 0.5], [7, 0.5], [5, 1], [9, 1], [7, 1], [4, 1], [0, 2]],
  [[12, 1], [7, 1], [9, 0.5], [7, 0.5], [9, 1], [5, 1], [4, 1], [7, 2]],
  [[4, 0.5], [2, 0.5], [0, 1], [2, 1], [5, 1], [9, 1], [11, 1], [12, 2]],
  [[7, 1], [12, 1], [11, 1], [9, 1], [5, 1], [2, 0.5], [4, 0.5], [7, 2]],
  [[12, 1], [9, 1], [11, 1], [9, 1], [5, 1], [9, 1], [12, 2]],
  [[7, 1], [5, 1], [9, 1], [5, 1], [9, 1], [12, 1], [7, 2]],
  [[0, 0.5], [2, 0.5], [0, 1], [4, 1], [5, 1], [2, 1], [5, 1], [7, 2]],
  [[12, 1], [7, 1], [4, 1], [0, 1], [4, 0.5], [2, 0.5], [5, 1], [7, 2]],
  [[12, 1], [11, 1], [9, 1], [7, 0.5], [9, 0.5], [11, 1], [9, 1], [7, 2]],
  [[12, 1], [7, 1], [9, 1], [7, 1], [4, 1], [5, 0.5], [4, 0.5], [0, 2]],
  [[7, 1], [9, 0.5], [7, 0.5], [9, 1], [11, 1], [12, 1], [9, 1], [7, 2]],
  [[7, 1], [9, 1], [11, 1], [12, 1], [11, 1], [12, 1], [7, 2]],
  [[7, 1], [9, 1], [12, 1], [9, 1], [11, 1], [9, 1], [12, 2]],
  [[12, 1], [7, 0.5], [9, 0.5], [12, 1], [11, 1], [12, 1], [9, 1], [7, 2]],
  [[4, 1], [0, 1], [2, 1], [0, 0.5], [2, 0.5], [4, 1], [7, 1], [7, 2]],
  [[7, 1], [5, 1], [7, 1], [9, 0.5], [11, 0.5], [9, 1], [12, 1], [7, 2]],
  [[4, 1], [0, 1], [4, 1], [0, 1], [2, 1], [5, 1], [7, 2]],
  [[12, 1], [7, 0.5], [5, 0.5], [2, 1], [0, 1], [4, 1], [5, 1], [7, 2]],
  [[0, 1], [2, 1], [5, 1], [4, 1], [2, 1], [4, 1], [7, 2]],
  [[12, 0.5], [11, 0.5], [9, 1], [12, 1], [7, 1], [4, 1], [5, 1], [7, 2]],
  [[4, 1], [0, 1], [4, 0.5], [2, 0.5], [0, 1], [2, 1], [4, 1], [7, 2]],
  [[4, 1], [7, 1], [9, 1], [11, 1], [12, 1], [7, 0.5], [9, 0.5], [7, 2]],
  [[7, 1], [5, 1], [2, 1], [4, 1], [5, 1], [7, 1], [7, 2]],
  [[7, 1], [9, 1], [7, 1], [4, 1], [5, 1], [7, 1], [12, 2]],
  [[12, 1], [11, 1], [9, 1], [12, 0.5], [11, 0.5], [9, 1], [5, 1], [7, 2]],
  [[0, 0.5], [2, 0.5], [4, 1], [7, 1], [5, 1], [9, 1], [12, 1], [7, 2]],
  [[0, 0.5], [2, 0.5], [0, 1], [2, 1], [4, 1], [7, 1], [9, 1], [12, 2]],
  [[0, 1], [2, 0.5], [4, 0.5], [7, 1], [5, 1], [9, 1], [12, 1], [7, 2]],
  [[0, 0.5], [2, 0.5], [5, 1], [4, 1], [5, 1], [9, 1], [11, 1], [12, 2]],
  [[4, 0.5], [2, 0.5], [4, 1], [2, 1], [5, 1], [4, 1], [7, 1], [12, 2]],
  [[7, 1], [4, 1], [0, 1], [2, 1], [5, 0.5], [7, 0.5], [9, 1], [12, 2]],
  [[12, 1], [7, 1], [4, 1], [5, 1], [9, 1], [11, 1], [12, 2]],
  [[12, 1], [9, 1], [12, 0.5], [11, 0.5], [9, 1], [5, 1], [9, 1], [12, 2]],
  [[12, 1], [11, 0.5], [9, 0.5], [11, 1], [12, 1], [7, 1], [5, 1], [7, 2]],
  [[4, 1], [0, 1], [4, 1], [2, 1], [4, 0.5], [5, 0.5], [2, 1], [0, 2]],
  [[7, 1], [4, 0.5], [5, 0.5], [4, 1], [7, 1], [9, 1], [12, 1], [7, 2]],
  [[4, 1], [5, 1], [2, 1], [5, 1], [7, 0.5], [5, 0.5], [4, 1], [0, 2]],
  [[7, 1], [4, 1], [2, 1], [5, 0.5], [4, 0.5], [5, 1], [4, 1], [7, 2]],
  [[0, 1], [2, 1], [4, 1], [5, 1], [7, 1], [9, 1], [7, 2]],
  [[4, 1], [0, 0.5], [2, 0.5], [5, 1], [2, 1], [5, 1], [4, 1], [7, 2]],
  [[0, 1], [2, 1], [5, 1], [4, 1], [5, 0.5], [7, 0.5], [9, 1], [7, 2]],
  [[4, 1], [0, 1], [2, 0.5], [4, 0.5], [2, 1], [5, 1], [2, 1], [0, 2]],
  [[0, 1], [4, 0.5], [2, 0.5], [5, 1], [2, 1], [0, 1], [4, 1], [0, 2]],
  [[4, 1], [2, 1], [5, 1], [4, 1], [7, 1], [5, 1], [7, 2]],
  [[7, 1], [5, 1], [2, 1], [4, 0.5], [2, 0.5], [4, 1], [0, 1], [0, 2]],
  [[0, 1], [2, 0.5], [0, 0.5], [4, 1], [0, 1], [2, 1], [5, 1], [7, 2]],
  [[4, 1], [7, 1], [4, 1], [2, 1], [5, 0.5], [7, 0.5], [9, 1], [12, 2]],
  [[0, 1], [4, 1], [5, 1], [2, 1], [4, 1], [5, 0.5], [4, 0.5], [0, 2]],
  [[0, 1], [2, 1], [0, 1], [4, 1], [5, 0.5], [7, 0.5], [9, 1], [12, 2]],
  [[7, 1], [4, 0.5], [2, 0.5], [4, 1], [7, 1], [9, 1], [11, 1], [12, 2]]];
const L2_PH_X = L2_PH.concat(L2_PH_MORE);
// the same test in two grades: Grade 2 sings the tunes that move by step and by 3rd; Grade 3 the ones with the leap between
// G and the C above (our reading of "adjusted to the standard of the grade": flagged to Sohyun)
const l2PhLeap = (ph) => ph.some((x, j) => j && Math.abs(L2_DIA[x[0]] - L2_DIA[ph[j - 1][0]]) > 2);
const L2_PH_G2 = L2_PH_X.map((ph, i) => i).filter(i => !l2PhLeap(L2_PH_X[i]));
const L2_PH_G3 = L2_PH_X.map((ph, i) => i).filter(i => l2PhLeap(L2_PH_X[i]));
"""
once("const L5_CLAP_BPM = 76;\n", "const L5_CLAP_BPM = 76;\n" + POOLS)

# Grade 1: the pad, the questions, the mock
once("useEcho(LW_CLAP[i], fixed == null)", "useEcho(LW_CLAP_X[i], fixed == null)")
once("""  if (kind === 'which') { const pool = shuffle(LW_CLAP.map((_, j) => j)).slice(0, 3), a = pick(pool); return { kind, pool, answer: a, choices: pool, key: 'w' + a, uid }; }""",
     """  if (kind === 'which') { let a, g = 0; do { a = Math.floor(Math.random() * LW_CLAP_X.length); } while (prev && prev.kind === kind && prev.answer === a && g++ < 10);
    const pool = shuffle([a].concat(shuffle(LW_CLAP_X.map((_, j) => j).filter(j => j !== a)).slice(0, 2))); return { kind, pool, answer: a, choices: pool, key: 'w' + a, uid }; }""")
once("""  if (kind === 'shape') { const pool = shuffle(LW_SHAPES.map((_, j) => j)).slice(0, 3), a = pick(pool); return { kind, pool, answer: a, choices: pool, key: 's' + a, uid }; }""",
     """  if (kind === 'shape') { let a, g = 0; do { a = Math.floor(Math.random() * LW_SHAPES.length); } while (prev && prev.kind === kind && prev.answer === a && g++ < 10);
    const pool = shuffle([a].concat(shuffle(LW_SHAPES.map((_, j) => j).filter(j => j !== a)).slice(0, 2))); return { kind, pool, answer: a, choices: pool, key: 's' + a, uid }; }""")
once("""  if (kind === 'clap') { let i, g = 0; do { i = Math.floor(Math.random() * LW_CLAP.length); } while (prev && prev.i === i && g++ < 10); return { kind, i, answer: 'ok', choices: [], key: 'c' + i, uid }; }""",
     """  if (kind === 'clap') { let i, g = 0; do { i = Math.floor(Math.random() * LW_CLAP_X.length); } while (prev && prev.i === i && g++ < 10); return { kind, i, answer: 'ok', choices: [], key: 'c' + i, uid }; }""")
once("rqRunS(LW_CLAP[q.answer], { bpm: LW_CLAP_BPM })", "rqRunS(LW_CLAP_X[q.answer], { bpm: LW_CLAP_BPM })")
once("{rqStaffEl(LW_CLAP[c], { counts: false, hearts: false })}", "{rqStaffEl(LW_CLAP_X[c], { counts: false, hearts: false })}")
once("(cb, x) => <LwClapPad fixed={x} onResult={cb}/>, () => rnd(LW_CLAP.length)],", "(cb, x) => <LwClapPad fixed={x} onResult={cb}/>, () => rnd(LW_CLAP_X.length)],")
once("(cb, x) => <LwPhrasePad fixed={x} onResult={cb}/>, () => 1 + rnd(LW_PH.length - 1)],", "(cb, x) => <LwPhrasePad fixed={x} onResult={cb}/>, () => 1 + rnd(LW_PH_X.length - 1)],")
once("(cb, x) => <LsBeatPad fixed meter={x.m} speed={x.sp} onResult={cb}/>,", "(cb, x) => <EarBeatKeep m={x.m} sp={x.sp} onResult={cb}/>,")
once("(cb, x) => <LsEchoPad fixed={x} onResult={cb}/>, () => LS_ECHO[rnd(LS_ECHO.length)]],", "(cb, x) => <LsEchoPad fixed={x} onResult={cb}/>, () => LS_ECHO_X[rnd(LS_ECHO_X.length)]],")
once("() => { const L = Math.random() < 0.5 ? 5 : 6; return LS_SING[L][rnd(LS_SING[L].length)]; }],", "() => { const L = Math.random() < 0.5 ? 5 : 6; return EAR_SING[L][rnd(EAR_SING[L].length)]; }],")
once("const ph = LW_PH[i], ds = ph.map(([d]) => d)", "const ph = LW_PH_X[i], ds = ph.map(([d]) => d)")
# Grades 2-3
once("useEcho(L2_CLAP[i], fixed == null)", "useEcho(L2_CLAP_X[i], fixed == null)")
once("""  if (kind === 'metre') { let i, g = 0; do { i = Math.floor(Math.random() * L2_CLAP.length); } while (prev && prev.i === i && g++ < 10); return { kind, i, answer: srhTop(L2_CLAP[i]), choices: [2, 3], key: 'm' + i, uid }; }
  if (kind === 'clap' || kind === 'clap2') { let i, g = 0; do { i = Math.floor(Math.random() * L2_CLAP.length); } while (prev && prev.i === i && g++ < 10); return { kind, i, answer: 'ok', choices: [], key: 'c' + i, uid }; }
  let i, g = 0; do { i = Math.floor(Math.random() * L2_PH.length); } while (prev && prev.i === i && g++ < 10); return { kind: 'sing', i, answer: 'ok', choices: [], key: 's' + i, uid };""",
     """  if (kind === 'metre') { let i, g = 0; do { i = Math.floor(Math.random() * L2_CLAP_X.length); } while (prev && prev.i === i && g++ < 10); return { kind, i, answer: srhTop(L2_CLAP_X[i]), choices: [2, 3], key: 'm' + i, uid }; }
  if (kind === 'clap' || kind === 'clap2') { let i, g = 0; do { i = Math.floor(Math.random() * L2_CLAP_X.length); } while (prev && prev.i === i && g++ < 10); return { kind, i, answer: 'ok', choices: [], key: 'c' + i, uid }; }
  const pool = L2_LEVELS.includes(lv) ? L2_PH_G2 : L2_PH_G3; let i, g = 0; do { i = pick(pool); } while (prev && prev.i === i && g++ < 10); return { kind: 'sing', i, answer: 'ok', choices: [], key: 's' + i, uid };""")
once("else if (q.kind === 'metre') rqRunS(L2_CLAP[q.i], { bpm: L2_CLAP_BPM })", "else if (q.kind === 'metre') rqRunS(L2_CLAP_X[q.i], { bpm: L2_CLAP_BPM })")
once("const PH = L2_PH[i], cut = l2Half(PH)", "const PH = L2_PH_X[i], cut = l2Half(PH)")
# Grades 4-5
once("const P = set[i], E = useEcho(P.items, fixed == null)", "const P = ((fixed != null && CLAP_X.get(set)) || set)[i], E = useEcho(P.items, fixed == null)")
once("let i, g = 0; do { i = Math.floor(Math.random() * L4_CLAP.length); }", "let i, g = 0; do { i = Math.floor(Math.random() * L4_CLAP_X.length); }")
once("let i, g = 0; do { i = Math.floor(Math.random() * L5_CLAP.length); }", "let i, g = 0; do { i = Math.floor(Math.random() * L5_CLAP_X.length); }")
once("const onBeat = L4_CLAP.map((P, j) => j).filter(j => { const f = L4_CLAP[j].items.find(", "const onBeat = L4_CLAP_X.map((P, j) => j).filter(j => { const f = L4_CLAP_X[j].items.find(")
once("fresh(() => rnd(L4_CLAP.length)); return { ...base, i: x, answer: 'ok', choices: [], key }; }", "fresh(() => rnd(L4_CLAP_X.length)); return { ...base, i: x, answer: 'ok', choices: [], key }; }")
once("return { ...base, i: x, answer: L4_CLAP[x].m, choices: [2, 3], key }; }", "return { ...base, i: x, answer: L4_CLAP_X[x].m, choices: [2, 3], key }; }")
once("const it = L4_CLAP[q.i].items, d = l4Dur(it)", "const it = L4_CLAP_X[q.i].items, d = l4Dur(it)")
once("rqRunS(L4_CLAP[q.i].items, { bpm: L4_CLAP_BPM, accent: true })", "rqRunS(L4_CLAP_X[q.i].items, { bpm: L4_CLAP_BPM, accent: true })")
once("const P = L4_CLAP[q.i]; title = null;", "const P = L4_CLAP_X[q.i]; title = null;")
once("const P = L4_CLAP[i], items = l4Bars(P.items, 2)", "const P = L4_CLAP_X[i], items = l4Bars(P.items, 2)")

# ---------- (3) small ----------
once("""  if (lv.kind === 'iname') { const { x, key } = fresh(() => pick(lv.set)); return { ...base, k: 0, n: x, answer: x, choices: lv.set, key }; }""",
     """  if (lv.kind === 'iname') { const { x, key } = fresh(() => ({ k: pick(L4_KEYS), n: pick(lv.set) })); return { ...base, k: x.k, n: x.n, answer: x.n, choices: lv.set, key }; }""")
once("t('The keynote (C), then a note of its scale. Sing up to it, then name the interval.', '으뜸음(C), 그다음", "t('The keynote, then a note of its scale. Sing up to it, then name the interval.', '으뜸음, 그다음")
once("fresh(() => [pick([0, 2, 5, 7]), 'maj', 0])", "fresh(() => [pick([0, 2, 4, 5, 7, 9, 3, -2]), 'maj', 0])")

# ---------- (2) the real Prelim and Grade 1 tasks as steps ----------
once("/^(clap|clap2|cbeat|cstrong|cshort|tapstrong)$/.test(q.kind || '')", "/^(clap|clap2|cbeat|cstrong|cshort|tapstrong|xbeat|xecho)$/.test(q.kind || '')")
once("""  const C = dd.concept, lv = (C.levels || []).find(l => l.n === n) || (d === 'listen-4' ? L4_STEPS.find(s => s.n === n) : null);""",
     """  const C = dd.concept, lv = (C.levels || []).find(l => l.n === n) || (d === 'listen-4' ? L4_STEPS.find(s => s.n === n) : null) || (EAR_XSTEPS[d] || []).find(s => s.n === n) || null;""")
XS = r"""// ─── The real Prelim and Grade 1 tasks as ladder steps (23 Dec audit: the ladders stood in "same or different" and "which
// shape" for them). Levels outside the drills' own lists, as the Grade 4 ladder's (records listen-sing|n|lesson, listen-write|n|lesson).
const EAR_XSTEPS = {
  'listen-sing': [
    { n: 11, x: 'pbeat', kind: 'xbeat', en: 'Tap every beat, and keep going when the music stops', ko: '모든 박을 치고, 음악이 멈춰도 계속 쳐요', time: 60 },
    { n: 12, x: 'pecho', kind: 'xecho', en: 'Echo a two-bar rhythm', ko: '두 마디 리듬 따라 치기', time: 60 },
    { n: 13, x: 'psing3', kind: 'xsing', en: 'Sing three notes back, then find them', ko: '세 음을 따라 부르고 찾기', time: 60 },
    { n: 14, x: 'psing', kind: 'xsing', en: 'Sing five or six notes back, then find them', ko: '다섯~여섯 음을 따라 부르고 찾기', time: 60 },
  ],
  'listen-write': [{ n: 11, x: 'phrase', kind: 'xsing', en: 'Sing a tune back with its rhythm, then play it', ko: '리듬까지 따라 부르고 치기', time: 60 }],
};
function genEarX(lv, prev) {
  const uid = Math.random(), mine = prev && prev.x === lv.x ? prev : null, base = { x: lv.x, kind: lv.kind, answer: 'ok', choices: [], uid };
  const fresh = (f) => { let v, k, g = 0; do { v = f(); k = JSON.stringify(v); } while (mine && mine.key === k && g++ < 12); return { fx: v, key: k }; };
  if (lv.x === 'pbeat') return { ...base, ...fresh(() => ({ m: pick([2, 3]), sp: pick(['slow', 'moderate', 'quick']) })) };
  if (lv.x === 'pecho') return { ...base, ...fresh(() => pick(LS_ECHO_X)) };
  if (lv.x === 'psing3') return { ...base, ...fresh(() => pick(EAR_SING[3])) };
  if (lv.x === 'psing') return { ...base, ...fresh(() => pick(EAR_SING[pick([5, 6])])) };
  return { ...base, ...fresh(() => 1 + Math.floor(Math.random() * (LW_PH_X.length - 1))) };
}
// Tap every beat, and keep going when the music stops: two bars of music, two quiet bars, two bars of music again (the
// Prelim room's chords and speeds). The big pad, a two-bar count-in, ✓ / ✗ under each beat at the tap, as the other beat steps.
const EBK_PLAN = ['C', 'G', null, null, 'G', 'C'];
function EarBeatKeep({ m = 2, sp = 'moderate', onResult }) {
  const T = usePlTimers(), live = useLiveTap(), n = EBK_PLAN.length * m, lead = 2 * m, nQuiet = 2 * m;
  const [phase, setPhase] = useState('ready'), [res, setRes] = useState(null), [beat, setBeat] = useState(-1), [left, setLeft] = useState(0);
  const run = useRef(null), taps = useRef([]), sent = useRef(false);
  const quiet = (i) => !EBK_PLAN[Math.floor(i / m)];
  const music = (clicks) => plRun(lead + n, { lead, top: m, bpm: LS_SPEEDS[sp], silentFrom: clicks ? null : lead, noVoice: true, vol: 0.22, extra: (ctx, tm, i, spb) => { if (i < lead) return; const b = i - lead, ch = EBK_PLAN[Math.floor(b / m)];
    if (ch) LS_CHORD[ch].forEach(d => lsNote(ctx, tm, d, spb * 0.6, b % m === 0 ? 0.1 : 0.06)); } });
  const listen = () => { T.clear(); stopClicks(); live.clear(); setRes(null); setBeat(-1); const r = music(true); if (!r) return;
    setPhase('lcount'); setLeft(r.lead); cueCount(T, r, setLeft); const g = r.at[r.lead]; T.at(r, g - 0.15, () => setPhase('listen')); clapBeats(T, r, n, setBeat); T.at(r, g + n * r.spb + 0.2, () => setPhase('ready')); };
  const go = () => { T.clear(); stopClicks(); setRes(null); setBeat(-1); taps.current = []; const r = music(false); if (!r) return; run.current = r;
    setPhase('count'); setLeft(r.lead); cueCount(T, r, setLeft);
    const g = r.at[r.lead], tol = Math.min(PL_TOL, r.spb * 0.25), ws = Array.from({ length: n }, (_, k) => [g + k * r.spb, k]); r.want = ws.map(x => x[0]); r.tol = tol; live.arm(T, r, ws, tol);
    T.at(r, g - 0.15, () => setPhase('play')); clapBeats(T, r, n, setBeat);
    T.at(r, g + n * r.spb + 0.3, () => { const mt = live.result(taps.current.filter(x => x > g - tol).length), qh = Array.from({ length: n }, (_, k) => k).filter(k => quiet(k) && mt.marks[k] === '✓').length;
      const ok = mt.hits >= n - (n > 12 ? 2 : 1) && qh >= nQuiet - 1 && mt.extra <= 1;
      setRes({ ...mt, ok, quiet: qh }); setPhase('done'); run.current = null; if (!sent.current && onResult) { sent.current = true; onResult({ ok, hits: mt.hits, total: n, quiet: qh, extra: mt.extra }); } }); };
  const tap = React.useCallback(() => { const r = run.current; if (r && phase === 'play') { const tp = r.now(); taps.current.push(tp); const ctx = getAudio(); if (ctx) blip(ctx, ctx.currentTime, 196, 0.32, 0.24, 'triangle'); live.hit(tp); } }, [phase]);
  const busy = phase === 'lcount' || phase === 'listen' || phase === 'count' || phase === 'play', inQ = phase === 'play' && beat >= 0 && quiet(beat);
  const pad = phase === 'lcount' ? { big: String(left || ''), small: t('Listen in…', '곧 들어요…') }
    : phase === 'listen' ? { big: '♪', small: t('Listen: the music stops, the beat goes on', '들어요: 음악이 멈춰도 박은 계속돼요') }
    : phase === 'count' ? { big: String(left || ''), small: t('Your turn in…', '곧 내 차례…') }
    : phase === 'play' ? { big: inQ ? '…' : '♪', small: inQ ? t('Keep going!', '계속 쳐요!') : t('Tap every beat', '모든 박을 쳐요'), live: true }
    : res ? { big: res.hits + ' / ' + n + (res.ok ? ' ✓' : ''), small: res.extra > 1 ? t(res.extra + ' extra', '더 친 것 ' + res.extra) : res.ok ? t('With the beat, all the way', '끝까지 박에 맞았어요') : t('✗ marks the beats missed', '✗가 놓친 박이에요'), tone: res.ok ? 'ok' : 'no' }
    : { big: '👏', small: t('Tap here on every beat', '박마다 여기를 쳐요') };
  const marks = res ? res.marks : live.nm;
  return <div className="try-box" style={actBox} data-ebk={m + ':' + sp} data-ebk-phase={phase}>
    <div style={{...actTitle,textAlign:'center'}}>{t('Tap every beat. Keep going when the music stops.', '모든 박을 쳐요. 음악이 멈춰도 계속 쳐요.')}</div>
    <div style={{textAlign:'center',fontSize:13,fontWeight:800,color:'var(--muted)',margin:'2px 0 8px'}}>{t('In ' + (m === 2 ? 'two' : 'three'), m === 2 ? '두 박' : '세 박')} · {t(LS_SPEED_NAME[sp][0], LS_SPEED_NAME[sp][1])}</div>
    <div data-ebk-beats data-lit={beat}>{[0, 1, 2].map(row => { const a = row * 2 * m, q = row === 1;
      return <div key={row} style={{margin:'0 0 2px'}}>
        <div style={{textAlign:'center',fontSize:11.5,fontWeight:900,letterSpacing:'0.08em',textTransform:'uppercase',color:q ? 'var(--coral)' : 'var(--muted)'}}>{q ? t('No music: keep going', '음악 없음: 계속 쳐요') : row === 0 ? t('Music', '음악') : t('Music again', '다시 음악')}</div>
        <PlCircles n={2 * m} group={m} r={13} gap={34} lit={beat >= a && beat < a + 2 * m ? beat - a : -1} kind={(i) => (q ? 'silent' : i % m === 0 ? 'play' : 'beat')} label={(i) => String(i % m + 1)} mark={(i) => (marks && marks[a + i]) || null}/>
      </div>; })}</div>
    <PbBigPad {...pad} onTap={tap} onRelease={() => {}} flash={phase === 'play' ? live.fb : null}/>
    <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:10,marginTop:12}}>
      <button type="button" data-beat-listen className="ghost-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={listen}>{t('▶ Listen', '▶ 들어 보기')}</button>
      <button type="button" data-beat-go className="primary-btn" style={{...lwBtn,width:'100%',minHeight:50}} disabled={busy} onClick={go}>{res ? t('👏 Again', '👏 다시 치기') : t('👏 My turn', '👏 내가 치기')}</button>
    </div>
  </div>;
}
function EarXQ({ q, given, locked, onAnswer }) {
  const res = (r) => { if (locked || given) return; onAnswer(r && r.ok ? 'ok' : 'no'); };
  return q.x === 'pbeat' ? <EarBeatKeep key={q.uid} m={q.fx.m} sp={q.fx.sp} onResult={res}/> : q.x === 'pecho' ? <LsEchoPad key={q.uid} fixed={q.fx} onResult={res}/>
    : q.x === 'phrase' ? <LwPhrasePad key={q.uid} fixed={q.fx} onResult={res}/> : <LsSingPad key={q.uid} fixed={q.fx} onResult={res}/>;
}
[LISTEN_DRILL, LISTEN_WRITE_DRILL].forEach(C => { const gen0 = C.generate, Q0 = C.Question, lab0 = C.answerLabel;
  Object.assign(C, { generate: (lv, prev) => (lv && lv.x ? genEarX(lv, prev) : gen0(lv, prev)), answerLabel: (q) => (q && q.x ? t('done', '완료') : lab0(q)), Question: (p) => (p.q && p.q.x ? <EarXQ {...p}/> : <Q0 {...p}/>) }); });
Object.assign(LEVEL_KO, Object.fromEntries(Object.values(EAR_XSTEPS).flat().map(x => [x.en, x.ko])));
"""
once("const EAR_SKILLS = [\n", XS + "const EAR_SKILLS = [\n")
once("""    steps: [['time-signatures', 3, 'Prelim'], ['listen-4', 11], ['listen-4', 12], ['listen-3', 3], ['listen-4', 13], ['listen-4', 51]] },""",
     """    steps: [['listen-sing', 11, 'Prelim'], ['time-signatures', 3], ['listen-4', 11], ['listen-4', 12], ['listen-3', 3], ['listen-4', 13], ['listen-4', 51]] },""")
once("""    steps: [['ear-prep', 2], ['listen-sing', 2, 'Prelim'], ['listen-write', 2], ['listen-write', 4, 'Grade 1'],""",
     """    steps: [['ear-prep', 2], ['listen-sing', 12, 'Prelim'], ['listen-write', 2], ['listen-write', 4, 'Grade 1'],""")
once("""    steps: [['ear-prep', 3], ['listen-sing', 3, 'Prelim'], ['listen-write', 3, 'Grade 1'], ['listen-23', 3, 'Grade 2'],""",
     """    steps: [['ear-prep', 3], ['listen-sing', 13], ['listen-sing', 14, 'Prelim'], ['listen-write', 3], ['listen-write', 11, 'Grade 1'], ['listen-23', 3, 'Grade 2'],""")
open(P, 'w', encoding='utf-8').write(s)
print('p37 applied', len(s))
