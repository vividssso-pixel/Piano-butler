// Real playback probe of the S1 steps pop-up: serve books/read with range requests, play S1 clip 0, seek to points
// in each line, and read what the lens shows. node probe.js <books/read dir>
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const ROOT = process.argv[2];
const srv = http.createServer((q, r) => {
  const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0].split('#')[0]));
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  const st = fs.statSync(f), ty = { '.html': 'text/html', '.js': 'text/javascript', '.webp': 'image/webp', '.mp3': 'audio/mpeg' }[path.extname(f)] || 'application/octet-stream';
  const m = /bytes=(\d*)-(\d*)/.exec(q.headers.range || '');
  if (m) { const a = +m[1] || 0, b = m[2] ? +m[2] : st.size - 1; r.writeHead(206, { 'Content-Type': ty, 'Accept-Ranges': 'bytes', 'Content-Range': `bytes ${a}-${b}/${st.size}`, 'Content-Length': b - a + 1 }); fs.createReadStream(f, { start: a, end: b }).pipe(r); }
  else { r.writeHead(200, { 'Content-Type': ty, 'Accept-Ranges': 'bytes', 'Content-Length': st.size }); fs.createReadStream(f).pipe(r); }
}).listen(8765);
const PROBES = [[8, null, 'line 0 (scale defined)'], [18, null, 'line 2 (Clara)'], [21, 'S1-steps', 'line 3 start'], [26, 'S1-steps', 'line 3 end'],
  [30, 'S1-steps', 'line 4 start'], [35.6, 'S1-steps', 'line 4 end'], [39, null, 'line 5 staircase'], [47, null, 'line 7 table']];
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); let bad = 0;
  for (const [url, w, h] of [['index-preview.html?embed=1#S1', 390, 900], ['index.html#S1', 1280, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } }); const errs = [];
    p.on('pageerror', e => errs.push(e.message)); p.on('response', x => x.status() >= 400 && errs.push(x.status() + ' ' + x.url())); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
    await p.goto('http://localhost:8765/' + url); await p.waitForTimeout(1500);
    await p.evaluate(() => { const i = CH.findIndex(c => c.k === 'S1'); if (ci !== i) go(i); });
    await p.waitForTimeout(500); await p.evaluate(() => play(0));
    await p.waitForFunction(() => audio.readyState >= 2, null, { timeout: 15000 });
    for (const [t, want, what] of PROBES) {
      await p.evaluate(t => { audio.currentTime = t; if (audio.paused) audio.play(); }, t); await p.waitForTimeout(900);
      const r = await p.evaluate(() => { const im = document.querySelector('#lens .popl img'); const pl = document.querySelector('.play');
        if (!im) return { src: null }; const a = im.getBoundingClientRect(), c = pl && pl.getBoundingClientRect();
        return { src: im.getAttribute('src'), ok: im.complete && im.naturalWidth > 0, w: Math.round(a.width), h: Math.round(a.height), inView: a.left >= 0 && a.right <= innerWidth + 1,
          coversPlay: !!(c && c.bottom > a.top && c.top < a.bottom && c.right > a.left && c.left < a.right), t: audio.currentTime.toFixed(1) }; });
      const got = r.src && r.src.includes('S1-steps') ? 'S1-steps' : (r.src ? 'other:' + r.src : null);
      const pass = got === want && (!want || (r.ok && r.inView && !r.coversPlay)); if (!pass) bad++;
      console.log(w, what, 't=' + (r.t || t), 'lens=' + got, want ? `img ${r.w}x${r.h} loaded=${r.ok} inView=${r.inView} coversPlay=${r.coversPlay}` : '', pass ? 'OK' : 'MISS');
      if (t === 26 || t === 30) await p.screenshot({ path: `/home/claude/pop/probe-${w}-${t}.png` });
    }
    const sx = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
    console.log(w, 'errors:', errs.length ? errs : 'none', 'sideways scroll:', sx); if (errs.length || sx) bad++;
    await p.close();
  }
  await b.close(); srv.close(); console.log(bad ? `PROBLEMS: ${bad}` : 'ALL OK');
})();
