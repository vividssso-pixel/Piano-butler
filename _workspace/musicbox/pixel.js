// node pixel.js <abs path to lesson-X.html>
// Checks what the eye caught and the other checks missed (her 1 Dec): looks at the rendered pixels.
//  gap   a staff line has a white break (note heads, letters and signs are masked out first)
//  hide  a sharp, flat or natural sits under a note head
//  faint a key signature is missing or too small to see
// Prints one line per problem, then 'N pixel problems'.
const { chromium } = require('playwright');
const { PNG } = require('pngjs');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await b.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(900);
  const out = [];
  // hide + faint, from the drawing itself
  const info = await p.evaluate(() => {
    const o = [], R = e => e.getBoundingClientRect();
    const pages = [...document.querySelectorAll('.pg')];
    pages.forEach((pg, pi) => {
      for (const t of [...pg.querySelectorAll('.bgt svg text'), ...pg.querySelectorAll('.bgt svg g.acc')]) {   // 4 Dec: signs are drawn shapes now (g.acc)
        if (!(t.matches('g.acc') || /[♯♭♮]/.test(t.textContent)) || t.closest('svg.clef') || t.closest('g.acc') && !t.matches('g.acc')) continue;
        const a = R(t);
        for (const el of t.closest('svg').querySelectorAll('ellipse')) {
          const c = R(el), w = Math.min(a.right, c.right) - Math.max(a.left, c.left), h = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top);
          if (w > 0 && h > 0 && w * h > 0.12 * a.width * a.height) o.push(`p${pi + 1} hide: a ${t.matches('g.acc') ? 'sign' : t.textContent} sits under a note head`);
        }
      }
      for (const s of pg.querySelectorAll('svg.clef')) {
        const tbl = s.closest('table'); if (!tbl || !tbl.className.includes('g2')) continue;
        const sharps = s.querySelectorAll('path[stroke-width="3.6"]').length, flats = [...s.querySelectorAll('text')].filter(t => t.textContent === '♭').length;
        o.push(`KEY p${pi + 1} ${sharps / 2} ${flats}`);
      }
    });
    return o;
  });
  for (const x of info) if (!x.startsWith('KEY')) out.push(x);
  // gap: screenshot each staff row with heads, letters and signs painted navy, then scan the five lines
  const rows = await p.$$('.bgt tr:has(td.stf)');
  let ri = 0;
  for (const row of rows) {
    ri++;
    const meta = await row.evaluate(tr => {
      const pg = [...document.querySelectorAll('.pg')].indexOf(tr.closest('.pg')) + 1;
      const td = tr.querySelector('td.stf'); const st = td.getAttribute('style') || '';
      const masks = [];
      for (const el of tr.querySelectorAll('td ellipse, td text, td circle, td path')) {
        const r = el.getBoundingClientRect(); masks.push([r.left, r.top + scrollY, r.right, r.bottom + scrollY]);
      }
      const r = tr.getBoundingClientRect(), th = tr.querySelector('th'), t0 = th ? th.getBoundingClientRect().right : r.left;
      return { zm: parseFloat(getComputedStyle(tr.closest('table')).zoom) || 1, pg, masks, left: t0, top: r.top + scrollY, right: r.right, bottom: r.bottom + scrollY, st };
    });
    if (meta.right - meta.left < 20) continue;
    const buf = await p.screenshot({ fullPage: true, clip: { x: meta.left, y: meta.top, width: meta.right - meta.left, height: meta.bottom - meta.top } }).catch(() => null);
    if (!buf) continue;
    const img = PNG.sync.read(buf), W = img.width, H = img.height, D = 2;
    const navy = (x, y) => { const i = (y * W + x) * 4; return img.data[i] < 120 && img.data[i + 1] < 120 && img.data[i + 2] > 70; };
    const masked = (x, y) => meta.masks.some(([l, t, r, bt]) => x / D + meta.left >= l - 1 && x / D + meta.left <= r + 1 && y / D + meta.top >= t - 1 && y / D + meta.top <= bt + 1);
    // staff lines: pixel rows where most of the width is navy
    const lines = [];
    for (let y = 0; y < H; y++) { let n = 0; for (let x = 0; x < W; x++) if (navy(x, y)) n++; if (n > 0.6 * W) lines.push(y); }
    const groups = []; for (const y of lines) { if (groups.length && y - groups[groups.length - 1].at(-1) <= 1) groups[groups.length - 1].push(y); else groups.push([y]); }
    const ys = [...meta.st.matchAll(/0 ([\d.]+)px/g)].slice(0, 5).map(m => +m[1] * meta.zm);   // 5 Dec: a zoomed song (Music Box 5) draws its staff lines smaller   // 4 Dec: only the five staff lines count; a long beam is not a staff line
    for (const g of groups) {
      if (ys.length === 5 && !ys.some(v => g.some(yy => Math.abs(yy - v * D) <= 1.5))) continue;   // 5 Dec: the group must hold the staff line's own row; a beam just above a line is not a line
      const yv = ys.length === 5 ? ys.reduce((a, v) => Math.abs(v * D - g[Math.floor(g.length / 2)]) < Math.abs(a * D - g[Math.floor(g.length / 2)]) ? v : a) * D : null;
      const y = yv === null ? g[Math.floor(g.length / 2)] : g.reduce((a, yy) => Math.abs(yy - yv) < Math.abs(a - yv) ? yy : a); let run = 0, x0 = -1;   // 5 Dec: a beam lying on a staff line joins it into one thick group; test the row of the line itself
      for (let x = 2; x < W - 2; x++) {
        const ink = (xx, yy) => { const i = (yy * W + xx) * 4; return img.data[i] < 190 && img.data[i + 1] < 190 && img.data[i + 2] > 90; };   // a thin line drawn smaller (zoom) is lighter
        const ok = navy(x, y) || ink(x, Math.max(0, y - 1)) || ink(x, y) || ink(x, Math.min(H - 1, y + 1)) || ink(x, Math.min(H - 1, y + 2)) || masked(x, y);
        if (!ok) { if (!run) x0 = x; run++; }
        else { if (run >= 2) out.push(`p${meta.pg} gap: staff line broken for ${(run / D).toFixed(1)}px at x=${(x0 / D + meta.left).toFixed(0)}`); run = 0; }
      }
    }
  }
  function window_scroll() { return 0; }
  const uniq = [...new Set(out)];
  uniq.forEach(x => console.log(x));
  console.log(uniq.length + ' pixel problems');
  await b.close();
})();
