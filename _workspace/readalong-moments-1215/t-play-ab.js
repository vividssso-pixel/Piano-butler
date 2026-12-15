// Real playback check (15 Dec, Director's note 10:47) at a given width: every clip of F8 (Read & listen, index-preview.html?embed=1#F8)
// and of Baroque 1 (learn/styles-baroque-1-preview.html) played through (rate 2, muted), sampled every 0.2 s. At each sample
// (time read in the same moment as the screen): the lit boxes are the ones the data asks for now (count; F8 also position),
// no two lit boxes overlap, the moment card is there exactly while the data's moment runs and names it, the card stays inside
// the page view and does not cover a lit box; no page errors, no sideways scroll. Samples within 0.12 s of a change are skipped.
//   node t-play-1215.js <base url> <width> [rate]
const { chromium } = require('playwright');
(async () => {
  const [base, W, RATE] = process.argv.slice(2); const rate = +(RATE || 2);
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); let bad = 0, n = 0; const out = [], kinds = {};
  for (const kind of (process.env.KINDS || 'F8,B1').split(',')) {
    const p = await b.newPage({ viewport: { width: +W, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(kind === 'F8' ? base + '/books/read/index-preview.html?embed=1#F8' : base + '/learn/styles-baroque-1-preview.html'); await p.waitForTimeout(1500); if (process.env.VER === 'A') { await p.click('.ab button[data-v=A]'); await p.waitForTimeout(300); }
    const clips = await p.evaluate(k => k === 'F8' ? CH.find(c => c.k === 'F8').clips : PB.clips, kind); const c0 = i => clips[i].f;
    for (let ci = 0; ci < clips.length; ci++) {
      if (kind === 'F8') await p.getByText(clips[ci].t, { exact: true }).last().click(); else await p.locator('#cl button').nth(ci).click();
      await p.waitForTimeout(500);
      for (let k = 0; k < 3; k++) { const okSrc = await p.evaluate(([k, f]) => decodeURIComponent((k === 'F8' ? audio : document.getElementById('au')).src).includes(f.split('?')[0].split('/').pop()), [kind, c0(ci)]); if (okSrc) break;
        if (kind === 'F8') await p.getByText(clips[ci].t, { exact: true }).last().click(); else await p.locator('#cl button').nth(ci).click(); await p.waitForTimeout(500); }
      await p.evaluate(([k, r]) => { const au = k === 'F8' ? audio : document.getElementById('au'); au.volume = 0; au.currentTime = 0; au.playbackRate = r; if (au.paused) au.play(); }, [kind, rate]);
      await p.evaluate(k => (k === 'F8' ? document.getElementById('stage') : document.getElementById('pgv')).scrollIntoView({ block: 'start' }), kind);
      const c = clips[ci]; let seen = new Set(), cards = new Set();
      for (let k = 0; k < 400; k++) {
        await p.waitForTimeout(200);
        const s = await p.evaluate(k => {
          const au = k === 'F8' ? audio : document.getElementById('au'), host = k === 'F8' ? document.getElementById('stage') : document.getElementById('pgv');
          const lit = [...host.querySelectorAll(k === 'F8' ? '#ov2 .mkhi, #ov2 .mkblk' : '.mkh, .mkb')].map(e => e.getBoundingClientRect()).filter(r => r.width > 0);
          const H = host.getBoundingClientRect(), card = (k === 'F8' ? document.getElementById('zoom') : host).querySelector('.mol'), cr = card && card.getBoundingClientRect();
          const pg = k === 'F8' ? CH.find(c => c.k === 'F8').pages[pi] : +(document.getElementById('pimg').getAttribute('src').match(/page-(\d)/)[1]);
          return { t: au.currentTime, ended: au.ended || (k === 'F8' ? playing < 0 : false), pg, lit: lit.map(r => [(r.left - H.left) / H.width, (r.top - H.top) / H.height, r.width / H.width, r.height / H.height, r.left, r.top, r.right, r.bottom]),
            card: card ? { h: card.querySelector('.mh').textContent, in: cr.left >= H.left - 1 && cr.right <= H.right + 1 && cr.top >= H.top - 1 && cr.bottom <= H.bottom + 1, r: [cr.left, cr.top, cr.right, cr.bottom] } : null,
            side: document.documentElement.scrollWidth - innerWidth }; }, kind);
        if (s.ended || s.t >= c.s - .8 * rate) break;
        const ln = c.l.filter(l => s.t >= l.t0 - .001).pop(); if (!ln || s.t >= ln.t1) continue;
        const near = [ln.t0, ln.t1, ...(ln.mk || []).flatMap(m => [m.t, m.e]), ...(ln.lens ? [ln.lens.a, ln.lens.b] : [])].some(v => Math.abs(v - s.t) < .12 * rate);
        if (near) continue; n++;
        const act = (ln.mk || []).filter(m => s.t >= m.t && s.t < m.e && m.p === s.pg), want = act.reduce((a, m) => a + m.r.length, 0);
        let ov = 0; for (let i = 0; i < s.lit.length; i++) for (let j = i + 1; j < s.lit.length; j++) { const a = s.lit[i], q = s.lit[j]; if (Math.min(a[6], q[6]) - Math.max(a[4], q[4]) > 2 && Math.min(a[7], q[7]) - Math.max(a[5], q[5]) > 2) ov++; }
        let pos = 0; if (kind === 'F8' && act.length && s.lit.length === want) { const exp = act.flatMap(m => m.r); exp.forEach(r => { if (!s.lit.some(q => Math.abs(q[0] - r[0]) < .02 && Math.abs(q[1] - r[1]) < .02)) pos++; }); }
        const mo = ln.lens && ln.lens.k.startsWith('mo-') && s.t >= ln.lens.a && s.t < ln.lens.b ? ln.lens : null;
        let cov = 0; if (s.card) s.lit.forEach(q => { if (Math.min(q[6], s.card.r[2]) - Math.max(q[4], s.card.r[0]) > 4 && Math.min(q[7], s.card.r[3]) - Math.max(q[5], s.card.r[1]) > 4) cov++; });
        const errs2 = [];
        if (s.lit.length !== want) errs2.push(`lit ${s.lit.length} want ${want}`);
        if (ov) errs2.push(`overlap ${ov}`); if (pos) errs2.push(`misplaced ${pos}`);
        if (!!mo !== !!s.card) errs2.push(`card ${!!s.card} want ${!!mo}`);
        if (mo && s.card && s.card.h.replace('♪ ', '') !== mo.h) errs2.push('card names ' + s.card.h);
        if (s.card && !s.card.in) errs2.push('card outside the page'); if (cov) errs2.push(`card covers ${cov} lit`);
        if (s.side > 0) errs2.push('sideways ' + s.side);
        act.forEach(m => seen.add(m.k + m.t)); if (mo) cards.add(mo.h);
        if (errs2.length) { bad++; errs2.forEach(e => { const kk = kind + ' clip ' + (ci + 1) + ': ' + e.replace(/[\d.]+/g, '#'); kinds[kk] = (kinds[kk] || 0) + 1; }); if (bad < 40) out.push(`BAD ${kind} clip ${ci + 1} t ${s.t.toFixed(2)}: ${errs2.join(', ')}`); }
      }
      const allMk = new Set(c.l.flatMap(l => (l.mk || []).map(m => m.k + m.t))), allMo = new Set(c.l.filter(l => l.lens).map(l => l.lens.h));
      const missedMo = [...allMo].filter(h => !cards.has(h));
      out.push(`${kind} clip ${ci + 1} "${c.t}": marks seen ${seen.size} of ${allMk.size}, moments seen ${cards.size} of ${allMo.size}${missedMo.length ? ' MISSED ' + missedMo.join('; ') : ''}`);
      if (missedMo.length) bad++;
      await p.evaluate(k => (k === 'F8' ? audio : document.getElementById('au')).pause(), kind); await p.waitForTimeout(300);
    }
    out.push(`${kind} page errors ${JSON.stringify(errs)}`); if (errs.length) bad++;
    await p.close();
  }
  console.log(out.join('\n')); console.log(Object.entries(kinds).map(([k, v]) => v + ' x ' + k).join('\n')); console.log(`samples ${n}`); console.log(bad ? bad + ' BAD' : 'ALL OK'); await b.close();
})();
