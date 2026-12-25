// ─── The book's person, drawn live (her 25 Dec 2026 10:20 "1,2,3,4 추천대로"; the Library's board request) ───
// The Handbook's posture and finger-number pictures were drawn again as line drawings of one person
// (_workspace/level-books/pbfig.py: lengths in centimetres, a rounded shape round each bone, the shapes joined and
// their hollows rounded). This is the same recipe in JS, so that a picture that moves on screen is the book's
// picture: the same person, the same line, the same hatching. No wobble: these lines are drawn clean.
//   pbfChain(pts, radii, rho)   the outline of a row of bones (each a rounded, tapering shape), hollows rounded by rho
//   PF.sit / PF.hand / ...     whole drawings, returned as pen shapes ({ k: 'raw', svg }) for penSvg
// Units inside: centimetres, y up (as pbfig.py). A view { s, ox, oy } maps them to the drawing's own units.
const pbfPol = (p, len, deg) => { const a = deg * Math.PI / 180; return [p[0] + len * Math.cos(a), p[1] + len * Math.sin(a)]; };
const pbfAng = (p, q) => Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI;
const pbfDist = (p, q) => Math.hypot(q[0] - p[0], q[1] - p[1]);
const pbfMid = (p, q, t = 0.5) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
// the joint between a bone of length l1 (from a) and one of length l2 (to b); side +1: left of the way from a to b
function pbfTwoLink(a, b, l1, l2, side = 1) {
  const d0 = pbfDist(a, b) || 1e-9, d = Math.max(Math.min(d0, l1 + l2 - 1e-6), Math.abs(l1 - l2) + 1e-6);
  const x = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(l1 * l1 - x * x, 0));
  const ux = (b[0] - a[0]) / d0, uy = (b[1] - a[1]) / d0;
  return [a[0] + ux * x - uy * h * side, a[1] + uy * x + ux * h * side];
}
const pbfArcStep = (r, tol) => Math.min(0.42, 2 * Math.acos(Math.max(0, 1 - tol / Math.max(r, tol * 1.01))));
// points on a circle from angle a0, turning by `sweep` radians (+ = anticlockwise); the two ends are left out
function pbfArc(c, r, a0, sweep, tol) {
  const n = Math.max(1, Math.ceil(Math.abs(sweep) / pbfArcStep(r, tol))), out = [];
  for (let i = 1; i < n; i++) { const a = a0 + sweep * i / n; out.push([c[0] + r * Math.cos(a), c[1] + r * Math.sin(a)]); }
  return out;
}
function pbfDisc(c, r, tol = 0.03) { const out = pbfArc(c, r, 0, -2 * Math.PI, tol); out.unshift([c[0] + r, c[1]]); return out; }
function pbfEllipse(c, rx, ry, rot = 0, tol = 0.03) {
  const n = Math.max(16, Math.ceil(2 * Math.PI / pbfArcStep(Math.max(rx, ry), tol))), cs = Math.cos(rot * Math.PI / 180), sn = Math.sin(rot * Math.PI / 180), out = [];
  for (let i = 0; i < n; i++) { const a = -2 * Math.PI * i / n, x = rx * Math.cos(a), y = ry * Math.sin(a); out.push([c[0] + x * cs - y * sn, c[1] + x * sn + y * cs]); }
  return out;
}
const pbfLineX = (a, b, c, d) => {   // where the line a-b meets the line c-d: [point, how far along a-b, how far along c-d]
  const r = [b[0] - a[0], b[1] - a[1]], q = [d[0] - c[0], d[1] - c[1]], den = r[0] * q[1] - r[1] * q[0];
  if (Math.abs(den) < 1e-12) return null;
  const s = ((c[0] - a[0]) * q[1] - (c[1] - a[1]) * q[0]) / den, t = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / den;
  return [[a[0] + r[0] * s, a[1] + r[1] * s], s, t];
};
// The outline of a row of bones: round each bone (the hull of the two circles at its ends), join them, and round
// every hollow between two bones with a circle of radius rho (a number, or one for each joint). Walked there and
// back with the body on the right, so the outline comes out clockwise (y up).
function pbfChain(P, R, rho = 0, tol = 0.03) {
  const n = P.length - 1;
  if (n < 1) return pbfDisc(P[0], R[0], tol);
  const B = [], mk = (i, j) => {
    const A = P[i], Z = P[j], ra = R[i], rb = R[j], dx = Z[0] - A[0], dy = Z[1] - A[1], L = Math.hypot(dx, dy) || 1e-9, d = [dx / L, dy / L];
    const sn = Math.max(-0.999, Math.min(0.999, (ra - rb) / L)), cs = Math.sqrt(1 - sn * sn), u = [d[0] * sn - d[1] * cs, d[1] * sn + d[0] * cs];
    const a = [A[0] + ra * u[0], A[1] + ra * u[1]], b = [Z[0] + rb * u[0], Z[1] + rb * u[1]], l = pbfDist(a, b) || 1e-9;
    return { v: j, a, b, e: [(b[0] - a[0]) / l, (b[1] - a[1]) / l], l, ua: Math.atan2(u[1], u[0]) };
  };
  for (let i = 0; i < n; i++) B.push(mk(i, i + 1));
  for (let i = n; i > 0; i--) B.push(mk(i, i - 1));
  const m = B.length, wrap = (a) => { a = (a + Math.PI) % (2 * Math.PI); if (a < 0) a += 2 * Math.PI; return a - Math.PI; };
  const rhoAt = (v) => Array.isArray(rho) ? (rho[v] || 0) : rho;
  // each junction: a cap (the turn at either end), a bulge (the joint's own circle), or a hollow (the lines cross)
  const J = B.map((b0, k) => {
    const b1 = B[(k + 1) % m], cap = k === n - 1 || k === m - 1, d = wrap(b1.ua - b0.ua);
    if (cap) { let sw = b0.ua - b1.ua; while (sw <= 0) sw += 2 * Math.PI; return { t: 'arc', sweep: -sw }; }
    if (d < -1e-3) return { t: 'arc', sweep: d };
    if (d < 1e-3) return { t: 'flat' };
    const x = pbfLineX(b0.a, b0.b, b1.a, b1.b);
    if (!x || x[1] <= 0.02 || x[2] >= 0.98) return { t: 'flat' };   // a bone swallowed by its neighbour: join straight across
    return { t: 'in', X: x[0], g: Math.atan2(b0.e[0] * b1.e[1] - b0.e[1] * b1.e[0], b0.e[0] * b1.e[0] + b0.e[1] * b1.e[1]) };
  });
  // where each bone's side starts and ends (cut back to the crossing at a hollow)
  const S = B.map((b, k) => J[(k + m - 1) % m].t === 'in' ? J[(k + m - 1) % m].X : b.a), E = B.map((b, k) => J[k].t === 'in' ? J[k].X : b.b);
  const len = B.map((b, k) => (E[k][0] - S[k][0]) * b.e[0] + (E[k][1] - S[k][1]) * b.e[1]);
  J.forEach((j, k) => {
    if (j.t !== 'in') return;
    const k1 = (k + 1) % m, r0 = rhoAt(B[k].v), tn = Math.tan(j.g / 2);
    const room0 = Math.max(0, len[k]) * (J[(k + m - 1) % m].t === 'in' ? 0.5 : 0.96), room1 = Math.max(0, len[k1]) * (J[k1].t === 'in' ? 0.5 : 0.96);
    j.tf = Math.min(r0 * tn, room0, room1); j.r = tn > 1e-6 ? j.tf / tn : 0;
  });
  const out = [], push = (p) => { const q = out[out.length - 1]; if (!q || Math.abs(q[0] - p[0]) + Math.abs(q[1] - p[1]) > 1e-4) out.push(p); };
  B.forEach((b, k) => {
    const j0 = J[(k + m - 1) % m], j = J[k], tf0 = j0.t === 'in' ? j0.tf : 0, tf1 = j.t === 'in' ? j.tf : 0;
    if (len[k] - tf0 - tf1 > -1e-6) { push([S[k][0] + b.e[0] * tf0, S[k][1] + b.e[1] * tf0]); push([E[k][0] - b.e[0] * tf1, E[k][1] - b.e[1] * tf1]); }
    else push(pbfMid(S[k], E[k]));
    if (j.t === 'arc') pbfArc(P[b.v], R[b.v], b.ua, j.sweep, tol).forEach(push);
    else if (j.t === 'in' && j.r > 1e-3) {
      const p1 = [j.X[0] - b.e[0] * j.tf, j.X[1] - b.e[1] * j.tf], c = [p1[0] - b.e[1] * j.r, p1[1] + b.e[0] * j.r];
      pbfArc(c, j.r, Math.atan2(p1[1] - c[1], p1[0] - c[0]), j.g, tol).forEach(push);
    }
  });
  return out;
}
// where two outlines cross, the hollow between them is rounded with radius rho, as the book's closing of the two
// shapes together does. A and B are the true outlines (closed); hw is half the line's width. Returns, for each
// crossing, the white patch that covers the corner and the curve that is its new edge.
function pbfHollows(A, B, rho, hw, tol = 0.03) {
  const area = (P) => { let t = 0; for (let i = 0; i < P.length; i++) { const p = P[i], q = P[(i + 1) % P.length]; t += p[0] * q[1] - q[0] * p[1]; } return t; };
  const sA = area(A) > 0 ? 1 : -1, sB = area(B) > 0 ? 1 : -1, out = [];
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; B.forEach(p => { if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; });
  // along outline P from X on its segment i, the way dir (1: on to the next point, -1: back): the points passed, each
  // with the way it was heading, up to length t; and how far the way runs before it has turned more than 50 degrees
  const walk = (P, i, X, dir, t) => { const n = P.length, path = []; let at = X, k = dir > 0 ? (i + 1) % n : i, left = t, run = 0, f0 = null, turned = false;
    for (let c = 0; c < n; c++) { const q = P[k], dx = q[0] - at[0], dy = q[1] - at[1], L = Math.hypot(dx, dy);
      if (L > 1e-9) { const f = [dx / L, dy / L]; if (!f0) f0 = f; if (!turned && f[0] * f0[0] + f[1] * f0[1] < 0.643) turned = true; if (!turned) run += L;
        if (L >= left) { path.push({ p: [at[0] + f[0] * left, at[1] + f[1] * left], f }); return { path, run: turned ? run : run + 9, end: true }; }
        path.push({ p: q, f }); left -= L; }
      at = q; k = (k + dir + n) % n; }
    return { path, run, end: false }; };
  const hi = hw * 2.4, inn = (pt, f, dir, sgn) => [pt[0] - f[1] * dir * sgn * hi, pt[1] + f[0] * dir * sgn * hi];   // the same point just inside the shape's own white (no seam on the line's inner edge)
  for (let i = 0; i < A.length; i++) { const a0 = A[i], a1 = A[(i + 1) % A.length];
    if (Math.max(a0[0], a1[0]) < x0 || Math.min(a0[0], a1[0]) > x1 || Math.max(a0[1], a1[1]) < y0 || Math.min(a0[1], a1[1]) > y1) continue;
    for (let k = 0; k < B.length; k++) { const b0 = B[k], b1 = B[(k + 1) % B.length], x = pbfLineX(a0, a1, b0, b1);
      if (!x || x[1] < 0 || x[1] >= 1 || x[2] < 0 || x[2] >= 1) continue;
      const X = x[0], la = Math.hypot(a1[0] - a0[0], a1[1] - a0[1]), lb = Math.hypot(b1[0] - b0[0], b1[1] - b0[1]); if (la < 1e-9 || lb < 1e-9) continue;
      const dA = [(a1[0] - a0[0]) / la, (a1[1] - a0[1]) / la], dB = [(b1[0] - b0[0]) / lb, (b1[1] - b0[1]) / lb], cr = dA[0] * dB[1] - dA[1] * dB[0];
      const da = -cr * sB > 0 ? -1 : 1, db = cr * sA > 0 ? -1 : 1, a = [dA[0] * da, dA[1] * da], b = [dB[0] * db, dB[1] * db];   // each outline's way out of the other shape
      const g = Math.acos(Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1]))); if (g < 0.1 || g > 2.75) continue;
      const tf = rho / Math.tan(g / 2), ra = walk(A, i, X, da, 1e9).run, rb = walk(B, k, X, db, 1e9).run, t = Math.min(tf, ra * 0.6, rb * 0.6); if (t < hw * 0.8) continue;
      const wa = walk(A, i, X, da, t), wb = walk(B, k, X, db, t); if (!wa.end || !wb.end) continue;
      const e1 = wa.path[wa.path.length - 1], e2 = wb.path[wb.path.length - 1];
      let Q = X; { const q = pbfLineX(e1.p, [e1.p[0] - e1.f[0], e1.p[1] - e1.f[1]], e2.p, [e2.p[0] - e2.f[0], e2.p[1] - e2.f[1]]); if (q && q[1] > 0 && q[2] > 0 && Math.hypot(q[0][0] - X[0], q[0][1] - X[1]) < t) Q = q[0]; }
      const u1 = [e1.p[0] - Q[0], e1.p[1] - Q[1]], u2 = [e2.p[0] - Q[0], e2.p[1] - Q[1]], l1 = Math.hypot(u1[0], u1[1]), l2 = Math.hypot(u2[0], u2[1]); if (l1 < 1e-6 || l2 < 1e-6) continue;
      const gq = Math.acos(Math.max(-1, Math.min(1, (u1[0] * u2[0] + u1[1] * u2[1]) / l1 / l2))), wq = Math.sin(gq / 2);
      const n = Math.max(4, Math.ceil((Math.PI - gq) * Math.min(l1, l2) * Math.tan(gq / 2) / Math.sqrt(8 * tol * Math.max(0.05, Math.min(l1, l2) * Math.tan(gq / 2))))), arc = [];
      for (let m = 0; m <= n; m++) { const v = m / n, c0 = (1 - v) * (1 - v), c1 = 2 * wq * v * (1 - v), c2 = v * v, d = c0 + c1 + c2; arc.push([(c0 * e1.p[0] + c1 * Q[0] + c2 * e2.p[0]) / d, (c0 * e1.p[1] + c1 * Q[1] + c2 * e2.p[1]) / d]); }
      const m = [a[0] + b[0], a[1] + b[1]], ml = Math.hypot(m[0], m[1]), bk = Math.min(hi / Math.sin(g / 2), 1.5) / ml, C = [X[0] - m[0] * bk, X[1] - m[1] * bk];
      const patch = [C].concat(wa.path.map(q => inn(q.p, q.f, da, sA)), arc, wb.path.slice().reverse().map(q => inn(q.p, q.f, db, sB)));
      out.push({ arc, patch, at: X, g });
    } }
  return out;
}
// a polygon with its points rounded (radius r); hollows stay sharp. pts in either direction.
function pbfRound(pts, r, tol = 0.03) {
  const n = pts.length; let area = 0;
  for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n]; area += a[0] * b[1] - b[0] * a[1]; }
  const cw = area < 0, out = [];
  for (let i = 0; i < n; i++) {
    const p0 = pts[(i + n - 1) % n], p = pts[i], p1 = pts[(i + 1) % n];
    const l0 = pbfDist(p0, p), l1 = pbfDist(p, p1), e0 = [(p[0] - p0[0]) / l0, (p[1] - p0[1]) / l0], e1 = [(p1[0] - p[0]) / l1, (p1[1] - p[1]) / l1];
    const cr = e0[0] * e1[1] - e0[1] * e1[0], g = Math.atan2(cr, e0[0] * e1[0] + e0[1] * e1[1]);
    if (r <= 0 || (cw ? g >= -1e-3 : g <= 1e-3)) { out.push(p); continue; }   // straight on, or a hollow
    const tn = Math.tan(Math.abs(g) / 2), tf = Math.min(r * tn, l0 * 0.5, l1 * 0.5), rr = tf / tn;
    const a = [p[0] - e0[0] * tf, p[1] - e0[1] * tf], sg = g > 0 ? 1 : -1, c = [a[0] - sg * e0[1] * rr, a[1] + sg * e0[0] * rr];
    out.push(a); pbfArc(c, rr, Math.atan2(a[1] - c[1], a[0] - c[0]), g, tol).forEach(q => out.push(q)); out.push([p[0] + e1[0] * tf, p[1] + e1[1] * tf]);
  }
  return out;
}
const pbfBox = (x0, y0, x1, y1) => [[x0, y0], [x0, y1], [x1, y1], [x1, y0]];
const pbfRRect = (x0, y0, x1, y1, r, tol) => pbfRound(pbfBox(x0, y0, x1, y1), Math.min(r, (x1 - x0) / 2, (y1 - y0) / 2), tol);
// a baked shape (pbfig's own outline, as numbers), scaled, turned by `deg` and moved to `at`; mirror: x flipped first
function pbfPut(flat, at = [0, 0], deg = 0, k = 1, mirror = false) {
  const cs = Math.cos(deg * Math.PI / 180) * k, sn = Math.sin(deg * Math.PI / 180) * k, out = [];
  for (let i = 0; i < flat.length; i += 2) { const x = mirror ? -flat[i] : flat[i], y = flat[i + 1]; out.push([at[0] + x * cs - y * sn, at[1] + x * sn + y * cs]); }
  return mirror ? out.reverse() : out;
}
// ---- drawing: a view { s, ox, oy, w } maps centimetres to the drawing's units; w is the line's width there ----
const pbfN = (v) => { const s = (Math.round(v * 10) / 10).toFixed(1); return s === '-0.0' ? '0' : s.endsWith('.0') ? s.slice(0, -2) : s; };
const pbfXY = (V, p) => pbfN(V.ox + V.s * p[0]) + ' ' + pbfN(V.oy - V.s * p[1]);
const pbfD = (V, poly, open) => 'M' + poly.map(p => pbfXY(V, p)).join('L') + (open ? '' : 'Z');
const PBF_NAVY = '#26296b', PBF_CORAL = '#e4572e', PBF_WHITE = '#ffffff';
// one outline or several joined into one (their inner lines hidden). o: fill, stroke (null for none), k (line width
// as a share of the view's), hatch ('a' = cloth and wood, 'b' = a sleeve, hatched the other way), dash, op, clip
function pbfShape(V, polys, o = {}) {
  if (!polys.length) return '';
  if (typeof polys[0][0] === 'number') polys = [polys];
  const fill = o.fill === undefined ? PBF_WHITE : o.fill, stroke = o.stroke === undefined ? PBF_NAVY : o.stroke, w = V.w * (o.k || 1);
  const d = polys.map(p => pbfD(V, p)).join(''), tail = (o.clip ? ' clip-path="url(#' + o.clip + ')"' : '') + (o.op != null ? ' opacity="' + o.op + '"' : '') + '/>';
  const line = stroke ? ' stroke="' + stroke + '" stroke-linejoin="round"' + (o.dash ? ' stroke-dasharray="' + o.dash + '"' : '') : '';
  let out = '';
  if (polys.length > 1 && stroke && fill) out += '<path d="' + d + '" fill="none"' + line + ' stroke-width="' + pbfN(w * 2) + '"' + tail + '<path d="' + d + '" fill="' + fill + '"' + tail;
  else out += '<path d="' + d + '" fill="' + (fill || 'none') + '"' + (stroke ? line + ' stroke-width="' + pbfN(w) + '"' : '') + tail;
  if (o.hatch) out += '<path d="' + d + '" fill="url(#PBFH' + o.hatch + ')"' + tail;
  if (o.hatch && polys.length === 1 && stroke) out += '<path d="' + d + '" fill="none"' + line + ' stroke-width="' + pbfN(w) + '"' + tail;
  return out;
}
const pbfLine = (V, pts, o = {}) => '<path d="' + pbfD(V, pts, true) + '" fill="none" stroke="' + (o.stroke || PBF_NAVY) + '" stroke-width="' + pbfN(V.w * (o.k || 1)) + '" stroke-linecap="' + (o.cap || 'round') + '" stroke-linejoin="round"'
  + (o.dash ? ' stroke-dasharray="' + o.dash + '"' : '') + (o.op != null ? ' opacity="' + o.op + '"' : '') + (o.clip ? ' clip-path="url(#' + o.clip + ')"' : '') + '/>';
let PBF_UID = 0;
// keep what lies on one side of a straight cut: a clip path for the half plane behind `at`, looking along `deg`
function pbfCut(V, at, deg) {
  const id = 'pbfc' + (++PBF_UID), a = pbfPol(at, 400, deg + 90), b = pbfPol(at, 400, deg - 90);
  return { id, def: '<clipPath id="' + id + '"><path d="' + pbfD(V, [a, b, pbfPol(b, 400, deg + 180), pbfPol(a, 400, deg + 180)]) + '"/></clipPath>' };
}
// the two hatchings of one drawing (ids PBFHa and PBFHb are renamed for each drawing by penSvg)
const pbfHatchDefs = (id, w) => ['a', 'b'].map(h => '<pattern id="' + id + h + '" width="' + pbfN(w * 2.1) + '" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(' + (h === 'a' ? 45 : -45) + ')"><line x1="' + pbfN(w * 1.05) + '" y1="-1" x2="' + pbfN(w * 1.05) + '" y2="9" stroke="' + PBF_NAVY + '" stroke-width="' + (w * 0.42).toFixed(2) + '" stroke-opacity="0.66"/></pattern>').join('');
if (typeof module !== 'undefined' && module.exports) module.exports = { pbfPol, pbfAng, pbfDist, pbfMid, pbfTwoLink, pbfArc, pbfDisc, pbfEllipse, pbfLineX, pbfChain, pbfHollows, pbfRound, pbfBox, pbfRRect, pbfPut, pbfN, pbfXY, pbfD, pbfShape, pbfLine, pbfCut, pbfHatchDefs, PBF_NAVY, PBF_CORAL, PBF_WHITE };
