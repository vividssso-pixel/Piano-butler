// Checks for analysis/hot-cross-buns.html. node t-hcb.js <base url> <shots dir>
const { chromium } = require('playwright');
const base = process.argv[2], shots = process.argv[3];
const fails = []; const ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'ok   ' : 'FAIL ') + m); };
(async () => {
  const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  for (const [w, h, touch] of [[390, 844, true], [320, 700, true], [1280, 900, false]]) {
    const ctx = await br.newContext({ viewport: { width: w, height: h }, hasTouch: touch, isMobile: touch, deviceScaleFactor: 1 });
    await ctx.addInitScript(() => { window.ST = []; for (const C of [AudioBufferSourceNode, OscillatorNode]) { const s = C.prototype.start; C.prototype.start = function (t, o) { window.ST.push(t); return o === undefined ? s.call(this, t) : s.call(this, t, o) } } });
    const p = await ctx.newPage(); const errs = [], bad = [];
    p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error' && !/TUNNEL/.test(m.text())) errs.push(m.text()) });
    p.on('requestfailed', r => { if (!/googletagmanager|google-analytics/.test(r.url())) bad.push(r.url()) });
    p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url()) });
    await p.goto(base + '/analysis/hot-cross-buns.html'); await p.waitForTimeout(400);
    const tag = '@' + w;
    ok(await p.$eval('meta[name=robots]', e => e.content) === 'noindex, nofollow', tag + ' noindex, nofollow');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), tag + ' no sideways scroll');
    // every svg drawn with its noteheads
    const nh = await p.$$eval('#wholeTop .nh', es => es.map(e => +e.dataset.n));
    ok(nh.length === 17 && nh.every((n, i) => nh.indexOf(i) >= 0), tag + ' whole score has 17 noteheads n0-n16');
    ok(await p.$$eval('.piece .score svg', es => es.length) === 4, tag + ' four line scores');
    ok(await p.$$eval('.stairs rect.st', es => es.length) === 17, tag + ' stairs: 17 blocks');
    // Listen first: noteheads light in order
    const seq = await p.evaluate(() => new Promise(res => {
      const seen = []; const obs = setInterval(() => { const l = document.querySelector('#wholeTop .nh.lit'); if (l) { const n = +l.dataset.n; if (seen[seen.length - 1] !== n) seen.push(n) } }, 15);
      const t0 = performance.now(); document.getElementById('listenFirst').click();
      const done = setInterval(() => { if (!document.getElementById('listenFirst').classList.contains('on') && performance.now() - t0 > 1500) { clearInterval(obs); clearInterval(done); res({ seen, ms: performance.now() - t0 }) } }, 50);
    }));
    ok(JSON.stringify(seq.seen) === JSON.stringify([...Array(17).keys()]), tag + ' Listen first lights n0..n16 in order: ' + seq.seen.join(','));
    ok(seq.ms > 9500 && seq.ms < 12500, tag + ' whole song ~10.4 s at 92: ' + Math.round(seq.ms) + ' ms');
    // map box lights while playing line 3
    const mapLit = await p.evaluate(() => new Promise(res => { document.querySelector('.piece[data-line="2"] .play').click(); setTimeout(() => { res([...document.querySelectorAll('.map.top .box.lit')].map(b => b.dataset.line)); window.pbStop() }, 900) }));
    ok(mapLit.length === 1 && mapLit[0] === '2', tag + ' line 3 lights map box 3 only');
    // Slow is slower
    const slowMs = await p.evaluate(() => new Promise(res => { const b = document.querySelector('.piece[data-line="0"] .slow'), t0 = performance.now(); b.click();
      const i = setInterval(() => { if (!b.classList.contains('on') && performance.now() - t0 > 500) { clearInterval(i); res(performance.now() - t0) } }, 30) }));
    ok(slowMs > 4000 && slowMs < 5500, tag + ' line 1 Slow ~4.3 s: ' + Math.round(slowMs));
    // Stop works
    const stopped = await p.evaluate(() => new Promise(res => { const b = document.getElementById('playWhole'); b.click(); setTimeout(() => { b.click(); setTimeout(() => res(!b.classList.contains('on') && !document.querySelector('.lit')), 100) }, 700) }));
    ok(stopped, tag + ' Stop clears the lights');
    // counts light during clap along (rhythm section)
    const ct = await p.evaluate(() => new Promise(res => { document.getElementById('clapAll').click(); setTimeout(() => { const l = [...document.querySelectorAll('#rhythm ~ .counts .ct.lit')].length; window.pbStop(); res(l) }, 5300) }));
    ok(ct >= 1, tag + ' clap along lights the count under the notes');
    // the map box stays lit for its whole line; the glow of "find the fingers" rests while the music plays
    const steady = await p.evaluate(() => new Promise(res => { document.querySelector('.piece[data-line="2"] .play').click(); let n = 0, on = 0, glow = 0; const i = setInterval(() => { const l = [...document.querySelectorAll('.box.lit')]; if (!l.length && !n) return; n++; if (l.length === 1 && l[0].dataset.line === '2') on++; const k = document.querySelector('.wk.next:not(.lit)'); if (k && getComputedStyle(k).boxShadow !== 'none') glow++ }, 10); setTimeout(() => { clearInterval(i); pbStop(); res({ n, on, glow }) }, 2500) }));
    ok(steady.n > 100 && steady.on === steady.n && steady.glow === 0, tag + ' map box steady, no glow while playing ' + JSON.stringify(steady));
    // the count boxes change colour while they are lit
    const ctc = await p.evaluate(() => new Promise(res => { document.querySelector('.piece[data-line="2"] .play').click(); setTimeout(() => { const l = document.querySelector('#line3 .ct.lit'), r = l && getComputedStyle(l).backgroundColor !== getComputedStyle(document.querySelector('#line3 .ct:not(.lit)')).backgroundColor; pbStop(); res(r) }, 900) }));
    ok(ctc, tag + ' the lit count box changes colour');
    // practice: follow the glow on line 3
    await p.click('.ptab[data-p="2"]');
    ok(await p.$eval('#pscore', e => e.querySelectorAll('.nh').length) === 8, tag + ' practice line 3 score has 8 notes');
    const seqM = [60, 60, 60, 60, 62, 62, 62, 62];
    ok(await p.$eval('.kb .wk.next', e => +e.dataset.m) === 60, tag + ' first glowing key C');
    await p.click('.kb .wk[data-m="64"]'); ok((await p.textContent('#kbmsg')).includes('Not that one'), tag + ' wrong key says so');
    for (const m of seqM) await p.click('.kb .wk[data-m="' + m + '"]');
    ok((await p.textContent('#kbmsg')).includes('Well done'), tag + ' fingers done');
    // three in a row -> star, kept after reload
    const dots = await p.$$('#dots .dot'); for (const d of dots) await d.click();
    ok((await p.textContent('#starmsg')).includes('star earned'), tag + ' star after three');
    ok((await p.textContent('.ptab[data-p="2"]')).includes('★'), tag + ' tab shows the star');
    await p.reload(); await p.waitForTimeout(300); ok((await p.textContent('.ptab[data-p="2"]')).includes('★'), tag + ' star kept after reload');
    // term card
    await p.click('#line1 .w[data-t="step"]'); await p.waitForTimeout(200);
    ok(await p.evaluate(() => { const S = document.querySelector('#sheet'), r = S.getBoundingClientRect(), o = !S.hidden && S.querySelector('h4').textContent === 'Step' && r.bottom <= innerHeight && r.right <= innerWidth; document.querySelector('#sheetX').click(); return o && S.hidden }), tag + ' a word opens its card on the spot and closes');
    // the beat square: on time with the sound, every Listen, the claps, practice; the switches
    const beat = async (sel, host, ms) => p.evaluate(([sel, host, ms]) => new Promise(res => { PBBeat.log.length = 0; ST.length = 0; document.querySelector(sel).click(); let on = 0, n = 0; const i = setInterval(() => { n++; if ([...document.querySelectorAll('' + host + ' .bbx')].length === 1) on++ }, 20); setTimeout(() => { clearInterval(i); const L = PBBeat.log.slice(); pbStop(); let late = 0, gap = 0; L.forEach(x => { late = Math.max(late, x[2]); const g = Math.min(...ST.map(t => Math.abs(t - x[3]))); if (g < .03) gap = Math.max(gap, g) }); res({ on: on / n, late: Math.round(late * 1000), gap: +(gap * 1000).toFixed(2), seq: L.map(x => x[0] + '.' + x[1]).slice(0, 10).join(' '), n: L.length, nb: !document.querySelector('#nowbar').hidden }) }, ms) }), [sel, host, ms]);
    for (const [sel, host, ms] of [['#listenFirst', '#wholeTop', 4000], ['.piece[data-line="2"] .play', '#line3', 2200], ['#clap3', '.rhy', 6000], ['#pSlow', '#pscore', 6000]]) { const b = await beat(sel, host, ms); ok(b.on > .85 && b.late < 70 && b.gap < 1, tag + ' square ' + sel + ': ' + b.n + ' cells, late ≤ ' + b.late + ' ms, off the sound ≤ ' + b.gap + ' ms, ' + b.seq) }
    const far = await p.evaluate(() => new Promise(res => { const b = document.querySelector('#playWhole'); b.scrollIntoView({ block: 'center' }); b.click(); setTimeout(() => { const r = !document.querySelector('#nowbar').hidden; pbStop(); res(r && document.querySelector('#nowbar').hidden) }, 1200) })); ok(far, tag + ' the small bar shows when the map is out of sight');
    ok(await p.evaluate(() => document.querySelectorAll('.map').length === 1), tag + ' one map');
    await p.click('[data-tg="beat"]'); await p.click('[data-tg="words"]'); ok(await p.$eval('#pscore', e => e.classList.contains('nobeat') && !e.classList.contains('words-on')), tag + ' Beat and Count off: no box, no words'); await p.click('[data-tg="beat"]');
    ok(await p.evaluate(() => [...document.querySelectorAll('.w[data-t],.chip[data-t]')].every(e => document.getElementById('t-' + e.dataset.t))), tag + ' every term link has a card');
    ok(await p.evaluate(() => !/\b(exam|grade|AMEB|ABRSM|Trinity)\b/i.test(document.body.innerText)), tag + ' no exam word');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), tag + ' no sideways scroll after use');
    if (shots) { await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(300);
      await p.screenshot({ path: `${shots}/full-${w}.png`, fullPage: true });
      await p.evaluate(() => document.querySelector('.piece[data-line="0"] .play').click()); await p.waitForTimeout(1500);
      await (await p.$('#line1')).screenshot({ path: `${shots}/line1-playing-${w}.png` }); await p.evaluate(() => window.pbStop()); }
    ok(errs.length === 0, tag + ' no page errors ' + errs.join(' | '));
    ok(bad.length === 0, tag + ' no failed requests ' + bad.join(' | '));
    await ctx.close();
  }
  await br.close(); console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); process.exit(fails.length ? 1 : 0);
})();
