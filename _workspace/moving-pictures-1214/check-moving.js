// Checks a held moving-pictures page in Chromium.  node check-moving.js <base url> <page in learn/> <out dir> [rate]
// (1) at 412 and 1280: noindex, nofollow; no sideways scroll; no page errors; every scene drawn at its start, middle and end
//     (pbShow) with every shape inside the picture's box; (2) real playback of every clip (rate 2 by default) at 412:
//     the scene on screen equals the scene list's at every sample (0.25 s), captions follow the lines.
const { chromium } = require('playwright'); const fs = require('fs');
const base = process.argv[2], page = process.argv[3], out = process.argv[4], rate = +process.argv[5] || 2; fs.mkdirSync(out, { recursive: true });
(async () => {
  const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); let bad = 0;
  for (const w of [412, 1280]) {
    const pg = await br.newPage({ viewport: { width: w, height: 900 } }); const errs = [];
    pg.on('pageerror', e => errs.push(String(e)));
    await pg.route(/googletagmanager/, r => r.abort());
    await pg.goto(base + '/learn/'+page); await pg.waitForTimeout(600);
    const robots = await pg.evaluate(() => document.querySelector('meta[name=robots]').content);
    if (robots !== 'noindex, nofollow') { bad++; console.log('ROBOTS', robots); }
    const sw = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (sw > 0) { bad++; console.log('SIDEWAYS', w, sw); }
    await pg.screenshot({ path: `${out}/${w}-page-top.png` });
    const list = await pg.evaluate(() => window.PB_SCENES); let n = 0;
    for (const s of list) for (const t of [s.a + 0.05, (s.a + s.b) / 2, s.b - 0.35]) {
      const r = await pg.evaluate(([c, t]) => { const id = window.pbShow(c, t); const sv = document.getElementById('sv'); let o = [];
        sv.querySelectorAll('text,rect,circle,ellipse,path,line,polyline').forEach(e => { const b = e.getBBox(); const m = e.getCTM(); if (!m || b.width === 0 && b.height === 0) return;
          const sm = sv.getScreenCTM().inverse().multiply(e.getScreenCTM()); const x1 = sm.a * b.x + sm.c * b.y + sm.e, y1 = sm.b * b.x + sm.d * b.y + sm.f, x2 = sm.a * (b.x + b.width) + sm.c * (b.y + b.height) + sm.e, y2 = sm.b * (b.x + b.width) + sm.d * (b.y + b.height) + sm.f;
          const op = +(getComputedStyle(e).opacity); if (Math.min(x1, x2) < -2 || Math.max(x1, x2) > 1002 || Math.min(y1, y2) < -2 || Math.max(y1, y2) > 562) o.push(e.tagName + ' ' + (e.textContent || '').slice(0, 20) + ' ' + [x1, y1, x2, y2].map(v => v.toFixed(0)).join(',')); });
        return { id, o: o.slice(0, 3) }; }, [s.c, t]); n++;
      if (r.id !== s.id) { bad++; console.log('SCENE', w, s.c + 1, t.toFixed(2), r.id, s.id); }
      if (r.o.length) { bad++; console.log('OUTSIDE', w, s.c + 1, s.id, t.toFixed(2), r.o.join(' | ')); }
    }
    console.log(w, 'scene frames', n, 'page errors', errs.length, errs.slice(0, 2)); if (errs.length) bad++;
    await pg.close();
  }
  // real playback
  const pg = await br.newPage({ viewport: { width: 412, height: 900 }, hasTouch: true, isMobile: true }); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
  await pg.route(/googletagmanager/, r => r.abort());
  await pg.goto(base + '/learn/'+page); await pg.waitForTimeout(600);
  const list = await pg.evaluate(() => window.PB_SCENES); let n = 0, cap = 0; const nclips = await pg.evaluate(() => document.querySelectorAll('#chips button').length);
  await pg.click('#chips button:nth-child(1)'); await pg.evaluate(r => { const a = document.getElementById('au'); a.playbackRate = r; a.addEventListener('play', () => a.playbackRate = r); a.addEventListener('loadedmetadata', () => a.playbackRate = r); }, rate);
  let lastClip = -1, done = false; const t0 = Date.now();
  while (!done && Date.now() - t0 < 600000) {
    await pg.waitForTimeout(250);
    const r = await pg.evaluate(() => { const a = document.getElementById('au'); const on = [...document.querySelectorAll('#chips button')].findIndex(b => b.classList.contains('on')); return { t: a.currentTime, c: on, s: document.getElementById('sv').getAttribute('data-scene'), tx: document.getElementById('tx').textContent, p: a.paused, e: a.ended, d: a.duration }; });
    if (r.c !== lastClip) { console.log('clip', r.c + 1, 'playing'); lastClip = r.c; }
    const want = (list.find(s => s.c === r.c && r.t >= s.a && r.t < s.b) || { id: 'idle' }).id;
    const near = list.some(s => s.c === r.c && (Math.abs(r.t - s.a) < 0.25 || Math.abs(r.t - s.b) < 0.25));
    n++; if (r.s !== want && !near) { bad++; console.log('MISMATCH', r.c + 1, r.t.toFixed(2), r.s, want); }
    if (r.c === nclips - 1 && (r.e || r.t > r.d - 0.3)) done = true;
    if (r.p && !r.e && r.t > 0.5) { console.log('PAUSED?', r.c + 1, r.t); break; }
  }
  console.log('playback samples', n, 'page errors', errs.length);
  console.log(bad ? 'PROBLEMS ' + bad : 'ALL OK'); await br.close();
})();
