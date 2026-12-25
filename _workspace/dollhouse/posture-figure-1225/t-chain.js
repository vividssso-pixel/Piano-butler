// chains for the comparison with shapely: writes out/chains.json = [{P, R, rho, poly}]
const C = require('./pf-core.js'); const fs = require('fs');
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const cases = [];
// the seated arm and hand, the leg, a finger, as the book builds them
cases.push({ name: 'arm', P: [[4.9, 109.7], [10.5, 79.3], [40.5, 79.1], [49.0, 81.2], [53.35, 79.63], [55.18, 77.01], [55.6, 74.65]], R: [5.6, 4.5, 3.0, 2.4, 1.75, 1.4, 1.15], rho: 1.4 });
cases.push({ name: 'leg', P: [[0, 63], [40.5, 55.2], [35, 8]], R: [7.9, 6.0, 3.9], rho: 5.0 });
cases.push({ name: 'finger', P: [[-15.6, 4.0], [-7.4, 6.6], [-3.2, 5.0], [-1.5, 2.6], [-1.2, 0.9]].map(p => p), R: [2.05, 1.5, 1.12, 1.0, 0.92], rho: 1.5 });
for (let i = 0; i < 60; i++) {
  const n = 2 + Math.floor(rnd() * 4), P = [[0, 0]], R = [1.5 + rnd() * 4]; let a = rnd() * 360;
  for (let k = 0; k < n; k++) { a += (rnd() - 0.5) * 150; const L = 6 + rnd() * 25; P.push(C.pbfPol(P[k], L, a)); R.push(Math.max(0.8, R[k] * (0.6 + rnd() * 0.6))); }
  cases.push({ name: 'r' + i, P, R, rho: rnd() < 0.3 ? 0 : 0.5 + rnd() * 3 });
}
cases.forEach(c => { c.poly = C.pbfChain(c.P, c.R, c.rho, 0.01); });
fs.writeFileSync('out/chains.json', JSON.stringify(cases)); console.log(cases.length, 'chains;', cases.map(c => c.poly.length).slice(0, 8).join(' '));
