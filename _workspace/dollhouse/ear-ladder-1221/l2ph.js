// offline: the Grades 2-3 tunes (rules in the patch's comment); prints a JS literal
const earRng = (seed) => () => { seed = (seed + 0x6D2B79F5) | 0; let x = Math.imul(seed ^ (seed >>> 15), 1 | seed); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296; };
const L2_PH = [
  [[0, 1], [4, 1], [7, 1], [4, 1], [5, 1], [2, 1], [0, 2]],
  [[7, 1], [9, 0.5], [11, 0.5], [12, 1], [7, 1], [9, 1], [5, 1], [7, 2]],
  [[4, 1], [7, 1], [12, 2], [11, 1], [9, 0.5], [7, 0.5], [7, 2]],
  [[12, 1], [11, 0.5], [9, 0.5], [7, 1], [4, 1], [5, 1], [2, 1], [0, 2]],
  [[2, 1], [5, 1], [9, 1], [5, 1], [4, 0.5], [2, 0.5], [4, 1], [0, 2]],
  [[7, 1], [4, 1], [0, 1], [4, 1], [7, 0.5], [9, 0.5], [7, 1], [12, 2]],
];
const rnd = earRng(202), SC = [0, 2, 4, 5, 7, 9, 11, 12], seen = {}; L2_PH.forEach(p => { seen[JSON.stringify(p)] = 1; });
const plain = [], leapy = []; let guard = 0;
while ((plain.length < 54 || leapy.length < 40) && guard++ < 5e6) { const pair = rnd() < 0.75 ? Math.floor(rnd() * 6) : -1, durs = [];
  for (let b = 0; b < 6; b++) { if (b === pair) durs.push(0.5, 0.5); else durs.push(1); } durs.push(2);
  const second = pair >= 0 ? durs.indexOf(0.5) + 1 : -1, ps = [[0, 2, 4, 7][Math.floor(rnd() * 4)]]; let leap = 0, ok = true;
  for (let j = 1; j < durs.length && ok; j++) { const r = rnd(), last = j === durs.length - 1, m = j === second ? 1 : r < 0.5 ? 1 : r < 0.86 ? 2 : r < 0.96 ? 3 : 0, a = ps[j - 1];
    if (m === 0) { if (!last) { ok = false; break; } ps.push(a); continue; }
    const up = rnd() < 0.5 ? 1 : -1; let x = a + up * m; if (x < 0 || x > 7) x = a - up * m; if (x < 0 || x > 7) { ok = false; break; }
    if (m === 3 && (++leap > 1 || !((a === 4 && x === 7) || (a === 7 && x === 4)))) { ok = false; break; } ps.push(x); }
  if (!ok || ![0, 4, 7].includes(ps[ps.length - 1]) || Math.max(...ps) - Math.min(...ps) < 3) continue;
  if (!ps.every((v, j) => v !== 6 || ((j === 0 || Math.abs(ps[j - 1] - 6) === 1) && (j === ps.length - 1 || Math.abs(ps[j + 1] - 6) === 1)))) continue;
  // no more than three moves running in one direction by 3rds (a run of 3rds is an arpeggio over an octave: fine once) ; no zig-zag of the same two notes three times
  let zig = 0; for (let j = 2; j < ps.length; j++) if (ps[j] === ps[j - 2]) zig++; if (zig > 2) continue;
  const ph = ps.map((v, j) => [SC[v], durs[j]]), key = JSON.stringify(ph); if (seen[key]) continue;
  const to = leap ? leapy : plain; if (to.length >= (leap ? 40 : 54)) continue; seen[key] = 1; to.push(ph); }
const all = []; for (let i = 0; i < Math.max(plain.length, leapy.length); i++) { if (plain[i]) all.push(plain[i]); if (leapy[i]) all.push(leapy[i]); }
const N = 'C D E F G A B C\''.split(' '), D = { 0: 0, 2: 1, 4: 2, 5: 3, 7: 4, 9: 5, 11: 6, 12: 7 };
console.error('iterations', guard, 'plain', plain.length, 'leapy', leapy.length);
all.slice(0, 24).forEach(ph => console.error(ph.map(x => N[D[x[0]]] + (x[1] === 1 ? '' : x[1] === 2 ? '–' : '♪')).join(' ')));
console.log('[' + all.map(ph => '[' + ph.map(x => '[' + x[0] + ', ' + x[1] + ']').join(', ') + ']').join(',\n  ') + ']');
