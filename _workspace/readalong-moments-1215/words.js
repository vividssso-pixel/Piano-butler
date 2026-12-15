// F8 (15 Dec, Director's note 01:01): the words of every id'd block on pages 148-152 with their boxes, grouped into line
// fragments (one per text block and line), so Read & listen can light only the lines a phrase says. Also re-measures the
// old 'lines' to prove the pages are the same as f8-boxes.json.   node words.js f8.html f8-words.json
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  await p.goto('file://' + require('path').resolve(src)); await p.waitForFunction(() => document.body.dataset.fit === '1', null, { timeout: 60000 });
  const info = await p.evaluate(() => [...document.querySelectorAll('section.pg')].map(sec => {
    const R = sec.getBoundingClientRect(); const fr = r => [(r.left - R.left) / R.width, (r.top - R.top) / R.height, r.width / R.width, r.height / R.height].map(v => +v.toFixed(4));
    const blockOf = (n) => { let e = n.parentElement; while (e && e !== sec) { const d = getComputedStyle(e).display; if (!/^inline/.test(d)) return e; e = e.parentElement; } return sec; };
    const frag = {}, lines = {};
    sec.querySelectorAll('[id]').forEach(el => {
      const rg = document.createRange(); rg.selectNodeContents(el); const rs = [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 6);
      const merged = []; rs.forEach(r => { const m = merged.find(q => Math.abs(q.top - r.top) < 4 && Math.abs(q.bottom - r.bottom) < 6); if (m) { m.left = Math.min(m.left, r.left); m.right = Math.max(m.right, r.right); } else merged.push({ left: r.left, right: r.right, top: r.top, bottom: r.bottom }); });
      lines[el.id] = merged.map(q => fr({ left: q.left, top: q.top, width: q.right - q.left, height: q.bottom - q.top }));
      const blocks = []; const fs = [];
      const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n;
      while ((n = tw.nextNode())) {
        const bl = blockOf(n); let bi = blocks.indexOf(bl); if (bi < 0) { blocks.push(bl); bi = blocks.length - 1; }
        const re = /\S+/g; let m;
        while ((m = re.exec(n.data))) { const r2 = document.createRange(); r2.setStart(n, m.index); r2.setEnd(n, m.index + m[0].length);
          const cr = [...r2.getClientRects()].filter(r => r.width > 0.5 && r.height > 4)[0]; if (!cr) continue;
          let f = fs.find(q => q.bi === bi && Math.abs(q.top - cr.top) < 3);
          if (!f) { f = { bi, top: cr.top, bottom: cr.bottom, left: cr.left, right: cr.right, w: [] }; fs.push(f); }
          f.left = Math.min(f.left, cr.left); f.right = Math.max(f.right, cr.right); f.top = Math.min(f.top, cr.top); f.bottom = Math.max(f.bottom, cr.bottom); f.w.push(m[0]); }
      }
      frag[el.id] = fs.sort((a, c) => a.top - c.top || a.left - c.left).map(f => ({ t: f.w.join(' '), r: fr({ left: f.left, top: f.top, width: f.right - f.left, height: f.bottom - f.top }) }));
    });
    return { foot: sec.querySelector('.foot span').textContent, lines, frag }; }));
  require('fs').writeFileSync(out, JSON.stringify(info, null, 1)); console.log('pages', info.length); await b.close();
})();
