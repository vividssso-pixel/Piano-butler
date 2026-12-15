// Moments (Director's note 15 Dec 10:47; her 10:44 "하이라이트가 같이 읽어주는 느낌이면 더 좋을 것 같아 그때그때 필요한거 예제로 보여주는 것도 좋고"):
// at the moment a phrase names something that can be shown, a small card shows it, in time with the clip's own sound
// (audio.currentTime; nothing here makes a sound and nothing is added to the words). One idea per card; navy, coral, cream.
// Used by Read & listen (books/read/moments.js, loaded once by drawMo) and inlined in learn/styles-baroque-1-preview.html.
// Source: _workspace/readalong-moments-1215/moments.js
// 15 Dec 23:08: the ornament signs are the engraved (Feta) shapes; a card may show an engraved bar (L.sc). books/read/moments.js (F8) does not use either and is left as it was.
(function () {
  var N = '#26296b', C = '#e4572e', CR = '#fffaf2', PALE = '#c9c8d8', SOFT = '#5a5d8f', PEACH = '#f6c2ad';
  var F = 'font-family="Atkinson Hyperlegible,Inter,Arial,sans-serif"';
  var GCLEF = 'M441 -245c-23 -4 -48 -6 -76 -6c-59 0 -102 7 -130 20c-88 42 -150 93 -187 154c-26 44 -43 103 -48 176c0 6 -1 13 -1 19c0 54 15 111 45 170c29 57 65 106 110 148s96 85 153 127c-3 16 -8 46 -13 92c-4 43 -5 73 -5 89c0 117 16 172 69 257c34 54 64 82 89 82 c21 0 43 -30 69 -92s39 -115 41 -159v-15c0 -109 -21 -162 -67 -241c-13 -20 -63 -90 -98 -118c-13 -9 -25 -19 -37 -29l31 -181c8 1 18 2 28 2c58 0 102 -12 133 -35c59 -43 92 -104 98 -184c1 -7 1 -15 1 -22c0 -123 -87 -209 -181 -248c8 -57 17 -110 25 -162 c5 -31 6 -58 6 -80c0 -30 -5 -53 -14 -70c-35 -64 -88 -99 -158 -103c-5 0 -11 -1 -16 -1c-37 0 -72 10 -108 27c-50 24 -77 59 -80 105v11c0 29 7 55 20 76c18 28 45 42 79 44h6c49 0 93 -42 97 -87v-9c0 -51 -34 -86 -105 -106c17 -24 51 -36 102 -36c62 0 116 43 140 85 c9 16 13 41 13 74c0 20 -1 42 -5 67c-8 53 -18 106 -26 159zM461 939c-95 0 -135 -175 -135 -286c0 -24 2 -48 5 -71c50 39 92 82 127 128c40 53 60 100 60 140v8c-4 53 -22 81 -55 81h-2zM406 119l54 -326c73 25 110 78 110 161c0 7 0 15 -1 23c-7 95 -57 142 -151 142h-12 zM382 117c-72 -2 -128 -47 -128 -120v-7c2 -46 43 -99 75 -115c-3 -2 -7 -5 -10 -10c-70 33 -116 88 -123 172v11c0 68 44 126 88 159c23 17 49 29 78 36l-29 170c-21 -13 -52 -37 -92 -73c-50 -44 -86 -84 -109 -119c-45 -69 -67 -130 -67 -182v-13c5 -68 35 -127 93 -176 s125 -73 203 -73c25 0 50 3 75 9c-19 111 -36 221 -54 331z';
  var RM = false; try { RM = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
  function T(x, y, s, sz, w, fill, anc, it) { return '<text x="' + x + '" y="' + y + '" text-anchor="' + (anc || 'middle') + '" font-size="' + sz + '" font-weight="' + (w || 400) + '" fill="' + (fill || N) + '" ' + F + (it ? ' font-style="italic"' : '') + '>' + s + '</text>'; }
  function cl(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function ease(u) { u = cl(u, 0, 1); return u * u * (3 - 2 * u); }
  // a string seen from the side, shaking after a pluck / strike: amplitude a (px), from time t0, fading over d s
  function str(x0, x1, y, t, evs) {
    var a = 0; evs.forEach(function (e) { var u = t - e[0]; if (u >= 0 && u < e[2]) a = Math.max(a, e[1] * (1 - u / e[2])); });
    if (RM || a < .3) return '<line x1="' + x0 + '" y1="' + y + '" x2="' + x1 + '" y2="' + y + '" stroke="' + N + '" stroke-width="3" stroke-linecap="round"/>';
    var ph = t * 2 * Math.PI * 7, d = 'M' + x0 + ' ' + y, n = 24;
    for (var i = 1; i <= n; i++) { var u = i / n, x = x0 + (x1 - x0) * u; d += ' L' + x.toFixed(1) + ' ' + (y + a * Math.sin(Math.PI * u) * Math.sin(ph)).toFixed(1); }
    return '<path d="' + d + '" fill="none" stroke="' + N + '" stroke-width="3" stroke-linecap="round"/>';
  }
  function labs(L, t, x, y) { var s = ''; (L.lab || []).forEach(function (l) { if (t >= l[0] && t < l[1]) s = T(x, y, l[2], 17, 700, C); }); return s; }
  // pluck: the jack rises, its quill catches the string and plucks it (L.ev: [time]: the moment the quill passes the string)
  function pluck(L, t) {
    var y = 40, ev = L.ev.map(function (e) { return [e[0], 6, .9]; }), up = 0;
    L.ev.forEach(function (e) { var u = t - (e[0] - .22); if (u >= 0 && u < .6) up = Math.max(up, u < .22 ? ease(u / .22) : 1 - ease((u - .22) / .38)); });
    var dy = RM ? 0 : -up * 34, g = str(30, 340, y, t, ev);
    g += '<g transform="translate(0 ' + dy.toFixed(1) + ')"><rect x="191" y="62" width="18" height="62" rx="3" fill="#e9e9f5" stroke="' + N + '" stroke-width="2"/><polygon points="209,68 234,58 209,78" fill="' + C + '"/></g>';
    g += T(346, y + 5, 'string', 13, 400, SOFT, 'start') + T(240, 112, 'quill', 13, 400, SOFT, 'start') + labs(L, t, 100, 104);
    return g;
  }
  // tangent: while the key is held (L.hold: [down, up]) the brass tangent is pressed up against the string and stays
  function tangent(L, t) {
    var y = 40, up = 0, on = false;
    L.hold.forEach(function (h) { if (t >= h[0] - .25 && t < h[1] + .3) { up = t < h[0] ? ease((t - h[0] + .25) / .25) : t < h[1] ? 1 : 1 - ease((t - h[1]) / .3); on = t >= h[0] && t < h[1]; } });
    var ty = 72 - (RM ? (on ? 1 : 0) : up) * 30, g = str(30, 340, y, t, on && !RM ? [[t - .05, 1, .6]] : []);
    g += '<rect x="196" y="' + ty.toFixed(1) + '" width="8" height="56" fill="#d9b44a" stroke="' + N + '" stroke-width="1.6"/>';
    if (on) g += '<circle cx="200" cy="' + y + '" r="6" fill="none" stroke="' + C + '" stroke-width="2.5"/>';
    g += T(346, y + 5, 'string', 13, 400, SOFT, 'start') + T(214, 112, 'tangent', 13, 400, SOFT, 'start') + labs(L, t, 100, 104);
    return g;
  }
  // hammer: it flies up, strikes the string and falls straight back; the string shakes as hard as it was struck (L.ev: [time, 0..1])
  function hammer(L, t) {
    var y = 40, rest = 86, up = 0, ev = L.ev.map(function (e) { return [e[0], 2 + 8 * e[1], 1.3]; });
    L.ev.forEach(function (e) { var u = t - e[0]; if (u > -.2 && u < .35) up = Math.max(up, u < 0 ? ease((u + .2) / .2) : 1 - ease(u / .35)); });
    var hy = rest - (RM ? 0 : up) * (rest - (y + 14));
    var g = str(30, 340, y, t, ev);
    g += '<line x1="200" y1="' + (hy + 12).toFixed(1) + '" x2="200" y2="' + (hy + 38).toFixed(1) + '" stroke="' + N + '" stroke-width="4"/><rect x="184" y="' + (hy - 12).toFixed(1) + '" width="32" height="26" rx="12" fill="' + PEACH + '" stroke="' + N + '" stroke-width="2"/>';
    g += T(346, y + 5, 'string', 13, 400, SOFT, 'start') + T(226, 112, 'hammer', 13, 400, SOFT, 'start') + labs(L, t, 100, 104);
    return g;
  }
  // roll: notes as bars, low to high, left to right in time; the sounding note coral; a note that rings on (pedal) is drawn on
  // to where it stops; the pedal line under the row (L.rows[i].ped: [down, up], chg: the times the pedal is changed)
  function roll(L, t) {
    var rows = L.rows, n = rows.length, H = 150 / n, lo = 1e9, hi = -1e9, g = '';
    var span = Math.max.apply(null, rows.map(function (r) { return Math.max.apply(null, r.n.map(function (x) { return x[0] + x[1]; }).concat(r.ped ? [r.ped[1]] : [])) - r.n[0][0]; }));
    rows.forEach(function (r) { r.n.forEach(function (x) { lo = Math.min(lo, x[2]); hi = Math.max(hi, x[2]); }); });
    rows.forEach(function (r, i) {
      var y0 = 8 + i * H, t0 = r.n[0][0], t1 = Math.max.apply(null, r.n.map(function (x) { return x[0] + x[1]; }).concat(r.ped ? [r.ped[1]] : [])), sp = L.same ? span : t1 - t0, X = function (v) { return 112 + (v - t0) / sp * 276; };
      var act = t >= t0 - .05 && t < t1 + .4, bh = Math.min(12, (H - 30) / Math.max(1, hi - lo + 1) * 1.6), Y = function (m) { return y0 + 6 + (hi - m) / Math.max(1, hi - lo) * (H - (r.ped ? 34 : 22) - bh); };
      g += T(104, y0 + (H - 10) / 2, r.lab, 15, 700, act ? C : N, 'end');
      r.n.forEach(function (x) {
        var on = t >= x[0] && t < x[0] + x[1], past = t >= x[0] + x[1], fut = t < x[0];
        g += '<rect x="' + X(x[0]).toFixed(1) + '" y="' + Y(x[2]).toFixed(1) + '" width="' + Math.max(3, X(x[0] + x[1]) - X(x[0]) - .5).toFixed(1) + '" height="' + bh.toFixed(1) + '" rx="' + (bh / 2).toFixed(1) + '" fill="' + (on ? C : past ? N : '#fff') + '" stroke="' + (fut ? PALE : on ? C : N) + '" stroke-width="1.5"/>';
      });
      if (r.ped) { var py = y0 + H - 14, pon = t >= r.ped[0] && t < r.ped[1], pts = [r.ped[0]].concat(r.chg || []).concat([r.ped[1]]), d = '';
        for (var k = 0; k + 1 < pts.length; k++) d += 'M' + (X(pts[k]) + (k ? 3 : 0)).toFixed(1) + ' ' + (py - 6) + ' V' + py + ' H' + (X(pts[k + 1]) - 3).toFixed(1) + ' V' + (py - 6) + ' ';
        g += '<path d="' + d + '" fill="none" stroke="' + (t < r.ped[0] ? PALE : pon ? C : N) + '" stroke-width="2.2"/>' + T(X(r.ped[0]) - 6, py + 1, 'Ped.', 12, 700, t < r.ped[0] ? PALE : pon ? C : N, 'end', 1); }
    });
    return g;
  }
  // a keyboard of 88 keys, A0 to C8, with the ranges named above it; a key lit coral from its time on (L.lit: [time, midi])
  function kbd(L, t) {
    var g = '', ws = [], x = 10, W = 380 / 52, isB = function (m) { return [1, 3, 6, 8, 10].indexOf(m % 12) >= 0; }, pos = {};
    for (var m = 21; m <= 108; m++) if (!isB(m)) { pos[m] = x; ws.push(m); x += W; }
    for (m = 21; m <= 108; m++) if (isB(m)) pos[m] = pos[m - 1] + W * .68;
    var lit = {}; (L.lit || []).forEach(function (l) { if (t >= l[0]) lit[l[1]] = l[0]; });
    var last = -1; for (var k in lit) if (lit[k] >= last) last = lit[k];
    ws.forEach(function (m) { var c = lit[m] !== undefined ? (lit[m] === last ? C : PEACH) : '#fff'; g += '<rect x="' + pos[m].toFixed(1) + '" y="96" width="' + (W - .6).toFixed(2) + '" height="46" fill="' + c + '" stroke="' + N + '" stroke-width=".7"/>'; });
    for (m = 21; m <= 108; m++) if (isB(m)) { var c2 = lit[m] !== undefined ? (lit[m] === last ? C : PEACH) : N; g += '<rect x="' + pos[m].toFixed(1) + '" y="96" width="' + (W * .64).toFixed(2) + '" height="28" fill="' + c2 + '"/>'; }
    (L.br || []).forEach(function (b, i) { if (t < b[3]) return; var x0 = pos[b[0]], x1 = pos[b[1]] + W, y = 84 - i * 34, on = t >= b[4] && !(L.br[i + 1] && t >= L.br[i + 1][4]);
      g += '<path d="M' + x0.toFixed(1) + ' ' + (y + 6) + ' V' + y + ' H' + x1.toFixed(1) + ' V' + (y + 6) + '" fill="none" stroke="' + (on ? C : N) + '" stroke-width="2"/>' + T((x0 + x1) / 2, y - 6, b[2], 14, 700, on ? C : N); });
    g += T(10, 158, '◂ lower', 12, 400, SOFT, 'start') + T(390, 158, 'higher ▸', 12, 400, SOFT, 'end');
    return g;
  }
  // staff: the notes as they sound, on a treble staff with their letters, and the key on a small keyboard under it. A row may
  // first show the written note with its sign (as in Bach's table: sign, note, arrow, the notes played)
  var DI = { C: 0, D: 1, E: 2, F: 3, G: 4, A: 5, B: 6 }, SEMI = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
  function pn(s) { var m = /^([A-G])(#?)(\d)$/.exec(s); return { L: m[1], sh: !!m[2], d: +m[3] * 7 + DI[m[1]], midi: (+m[3] + 1) * 12 + SEMI[m[1]] + (m[2] ? 1 : 0) }; }
  // the three signs (15 Dec 23:08, her "트릴 더 뾰족하게"): the engraved music-font shapes (LilyPond's Feta scripts.prallprall,
  // scripts.mordent, scripts.turn; _workspace/period-styles/bars/feta-ornaments.json), pointed like the signs in Bach's table,
  // the same shapes as on the printed page and in the engraved bars
  var GL = {"tr":{"d":"M319 46c4 6 10 9 17 9c11 0 20 -9 20 -20c0 -4 -2 -8 -4 -11l-23 -35l-33 22zM129 1l-8 -12l-33 22l70 105c4 6 9 9 16 9c6 0 12 -2 16 -7l98 -119l8 12l33 -22l-70 -105c-4 -6 -9 -9 -16 -9c-6 0 -12 2 -16 7zM-80 1l-8 -12l-33 22l70 105c4 6 10 9 17 9 c6 0 11 -2 15 -7l99 -119l8 12l33 -22l-70 -105c-4 -6 -10 -9 -17 -9c-6 0 -11 2 -15 7zM-336 -55c-11 0 -20 9 -20 20c0 6 1 6 97 151c4 6 10 9 17 9c6 0 11 -2 15 -7l98 -119l8 12l33 -22l-70 -105c-4 -6 -9 -9 -16 -9c-6 0 -12 2 -16 7l-98 119c-37 -56 -37 -56 -48 -56z","w":625.0},"mord":{"d":"M20 -147c0 -11 -9 -20 -20 -20s-20 9 -20 20v81l-33 -50c-4 -6 -10 -9 -17 -9c-6 0 -11 2 -15 7l-99 119c-37 -56 -36 -56 -47 -56s-20 9 -20 20c0 6 0 6 96 151c4 6 10 9 17 9c6 0 11 -2 15 -7l98 -119l5 7v141c0 11 9 20 20 20s20 -9 20 -20v-81l33 50c4 6 10 9 17 9 c6 0 11 -2 15 -7l99 -119l8 12l33 -22l-70 -105c-4 -6 -10 -9 -17 -9c-6 0 -11 2 -15 7l-98 119l-5 -7v-141zM215 46c4 6 9 9 16 9c11 0 20 -9 20 -20c0 -4 -1 -8 -3 -11l-23 -35l-33 22z","w":416.7},"turn":{"d":"M137 -132c-133 0 -201 186 -319 186c-33 0 -61 -23 -61 -54s23 -53 50 -57c9 21 28 31 48 31c29 0 54 -22 54 -53c0 -32 -33 -53 -68 -53c-67 0 -114 62 -114 132c0 74 61 132 136 132c133 0 201 -186 319 -186c33 0 61 23 61 54s-23 53 -50 57c-9 -21 -28 -31 -48 -31 c-29 0 -54 22 -54 53c0 32 33 53 68 53c67 0 114 -62 114 -132c0 -74 -61 -132 -136 -132z","w":546.9}}, GW = { tr: 30, mord: 21, turn: 26 };
  function sign(kind, x, y) {
    var g = GL[kind] || GL.turn, k = (GW[kind] || 26) / g.w;
    return '<path transform="translate(' + x + ' ' + y + ') scale(' + k.toFixed(4) + ' ' + (-k).toFixed(4) + ')" d="' + g.d + '" fill="' + N + '"/>';
  }
  function staff(L, t) {
    var r = L.rows[0]; L.rows.forEach(function (q) { if (t >= q.n[0][0] - (q.pre || 0)) r = q; });
    var H = 7, top = 34, Y = function (d) { return top + (38 - d) * H; }, g = '', all = [];   // d 38 = F5 (top line), 30 = E4 (bottom line)
    L.rows.forEach(function (q) { q.n.forEach(function (x) { all.push(pn(x[1])); }); if (q.w) all.push(pn(q.w[0])); });
    for (var d = 30; d <= 38; d += 2) g += '<line x1="10" x2="390" y1="' + Y(d) + '" y2="' + Y(d) + '" stroke="' + N + '" stroke-width="1.4"/>';
    g += '<path d="' + GCLEF + '" transform="translate(14 ' + Y(32) + ') scale(' + (H * 2 / 250) + ' ' + (-H * 2 / 250) + ')" fill="' + N + '"/>';
    var x0 = 60, shown = r.n.filter(function (x) { return x[0] <= t; }), cur = shown.length - 1;
    if (r.w) { var wp = pn(r.w[0]); g += head(x0 + 10, Y(wp.d), wp, false, N) + sign(r.w[1], x0 + 10, Y(Math.max(40, wp.d + 4))) + T(x0 + 10, Y(25.5), wp.L, 13, 700, N);
      g += '<path d="M' + (x0 + 30) + ' ' + Y(34) + ' H' + (x0 + 52) + '" stroke="' + C + '" stroke-width="2.4"/><polygon points="' + (x0 + 52) + ',' + (Y(34) - 5) + ' ' + (x0 + 60) + ',' + Y(34) + ' ' + (x0 + 52) + ',' + (Y(34) + 5) + '" fill="' + C + '"/>'; x0 += 76; }
    var n = r.n.length, dx = Math.min(34, (380 - x0) / Math.max(1, n));
    r.n.forEach(function (x, i) { var p = pn(x[1]), X = x0 + 10 + i * dx;
      if (i > cur) return;
      var on = i === cur && t < x[0] + (x[2] || .4), col = on ? C : N;
      g += head(X, Y(p.d), p, on, col) + T(X, Y(25.5), p.L, on ? 14 : 12, on ? 700 : 400, col); });
    g += T(390, 18, r.lab, 14, 700, C, 'end');
    // the keyboard under the staff: white keys from the lowest to the highest note of the card
    var lo = Math.min.apply(null, all.map(function (p) { return p.d; })) - 1, hi = Math.max.apply(null, all.map(function (p) { return p.d; })) + 1, kw = Math.min(26, 300 / (hi - lo + 1)), kx = 200 - kw * (hi - lo + 1) / 2, ky = 136;
    var nowN = cur >= 0 && t < r.n[cur][0] + (r.n[cur][2] || .4) ? pn(r.n[cur][1]) : null;
    for (d = lo; d <= hi; d++) { var on2 = nowN && !nowN.sh && nowN.d === d; g += '<rect x="' + (kx + (d - lo) * kw).toFixed(1) + '" y="' + ky + '" width="' + (kw - 1).toFixed(1) + '" height="34" rx="2" fill="' + (on2 ? C : '#fff') + '" stroke="' + N + '" stroke-width="1"/>'; }
    for (d = lo; d < hi; d++) { var l = 'CDEFGAB'[(d % 7 + 7) % 7]; if (l === 'E' || l === 'B') continue; var on3 = nowN && nowN.sh && nowN.d === d; g += '<rect x="' + (kx + (d - lo + 1) * kw - kw * .3).toFixed(1) + '" y="' + ky + '" width="' + (kw * .6).toFixed(1) + '" height="20" rx="1.5" fill="' + (on3 ? C : N) + '"/>'; }
    return g;
  }
  function head(x, y, p, on, col) {
    var g = '', d = p.d; for (var k = 28; k >= d; k -= 2) g += '<line x1="' + (x - 13) + '" x2="' + (x + 13) + '" y1="' + (34 + (38 - k) * 7) + '" y2="' + (34 + (38 - k) * 7) + '" stroke="' + N + '" stroke-width="1.4"/>';
    if (p.sh) g += T(x - 15, y + 5, '♯', 15, 700, col);
    return g + '<ellipse cx="' + x + '" cy="' + y + '" rx="' + (on ? 7.6 : 6.6) + '" ry="' + (on ? 5.6 : 4.9) + '" transform="rotate(-20 ' + x + ' ' + y + ')" fill="' + col + '"/>';
  }
  var DRAW = { pluck: pluck, tangent: tangent, hammer: hammer, roll: roll, kbd: kbd, staff: staff };
  var VH = { pluck: 128, tangent: 128, hammer: 128, roll: 160, kbd: 166, staff: 176 };
  function svg(L, t) {
    var k = L.k.slice(3), f = DRAW[k]; if (!f || t < L.a || t >= L.b) return null;
    return { head: L.h, svg: '<svg viewBox="0 0 400 ' + VH[k] + '" role="img" aria-label="' + L.h + '" style="display:block;width:100%;height:auto">' + f(L, t) + '</svg>' };
  }
  var CSS = '#lens:has(>.mol){background:none!important;display:block!important}' +
    '.mol{position:absolute;left:50%;transform:translateX(-50%);width:min(92%,440px);background:' + CR + ';border:3px solid ' + C + ';border-radius:14px;box-shadow:0 8px 24px rgba(38,41,107,.22);padding:6px 10px 4px;pointer-events:none;animation:calmin .25s ease-out both}' +
    '.mol .mh{font:700 13px/1.3 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:' + N + ';margin:0 0 2px}.mol .mh b{color:' + C + '}';
  function css() { if (document.getElementById('molcss')) return; var s = document.createElement('style'); s.id = 'molcss'; s.textContent = CSS; document.head.appendChild(s); }
  // place the card, once, in the part of the page the moment's lit lines and its block are not in (L.av: their top and bottom
  // as fractions of the page, from the data); if it is taller than that space, it is made narrower to fit
  function place(card, box, L) {
    if (card.dataset.placed) return; var H = box.getBoundingClientRect().height; if (!H) return;
    var av = L.av || [1, 1], above = av[0] * H, below = (1 - av[1]) * H, room = Math.max(above, below) - 8;
    card.style.width = ''; var ch = card.offsetHeight, w = card.offsetWidth;
    if (ch > room && room > 60) { card.style.width = Math.max(220, w * (room - 8) / ch) + 'px'; card.style.maxWidth = 'none'; }
    if (above >= below) { card.style.top = '4px'; card.style.bottom = ''; } else { card.style.top = ''; card.style.bottom = '4px'; }
    card.dataset.placed = '1';
  }
  function card(host, key, L, t) {
    var o = svg(L, t); if (!o) return null; css();
    var el = host.querySelector(':scope > .mol');
    if (!el || el.dataset.k !== key) { host.innerHTML = '<div class="mol" data-k="' + key + '"><div class="mh"><b>♪</b> ' + o.head + '</div>' + (L.sc ? '<img class="msc" src="' + L.sc + '" alt="' + L.h + '" style="display:block;width:100%;height:auto;aspect-ratio:1/' + (L.sr || .3) + ';margin:2px 0 4px">' : '') + '<div class="mv"></div></div>'; el = host.firstChild; }
    el.querySelector('.mv').innerHTML = o.svg; return el;
  }
  // Read & listen: lensEl is #lens over the page; the lit marks are in #ov2
  function draw(lensEl, L, t) {
    var key = 'mo:' + L.k + ':' + L.a;
    if (t < L.a || t >= L.b) { if ((lensEl.dataset.k || '').indexOf('mo:') === 0) { lensEl.innerHTML = ''; lensEl.dataset.k = ''; lensEl.dataset.t = ''; } return; }
    var el = card(lensEl, key, L, t); if (!el) return; lensEl.dataset.k = key; lensEl.dataset.t = '';
    place(el, lensEl, L);
  }
  window.MO = { svg: svg, draw: draw, card: card, place: place };
})();
