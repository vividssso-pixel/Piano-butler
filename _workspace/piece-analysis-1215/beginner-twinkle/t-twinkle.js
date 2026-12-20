// Checks for analysis/twinkle-twinkle-little-star.html. node t-mary.js <base url> <shots dir>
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
    await p.goto(base + '/analysis/twinkle-twinkle-little-star.html'); await p.waitForTimeout(400);
    const tag = '@' + w;
    ok(await p.$eval('meta[name=robots]', e => e.content) === 'noindex, nofollow', tag + ' noindex, nofollow');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), tag + ' no sideways scroll');
    // every svg drawn with its noteheads
    const nh = await p.$$eval('#wholeTop .nh', es => es.map(e => +e.dataset.n));
    ok(nh.length === 42 && nh.every((n, i) => nh.indexOf(i) >= 0), tag + ' whole score has 42 noteheads n0-n41');
    ok(await p.$$eval('.piece .score svg', es => es.length) === 4, tag + ' four line scores in three sections');
    ok(await p.$$eval('.stairs rect.st', es => es.length) === 21, tag + ' stairs: 21 blocks');
    // Listen first: noteheads light in order
    const seq = await p.evaluate(() => new Promise(res => {
      const seen = []; const obs = setInterval(() => { const l = document.querySelector('#wholeTop .nh.lit'); if (l) { const n = +l.dataset.n; if (seen[seen.length - 1] !== n) seen.push(n) } }, 15);
      const t0 = performance.now(); document.getElementById('listenFirst').click();
      const done = setInterval(() => { if (!document.getElementById('listenFirst').classList.contains('on') && performance.now() - t0 > 1500) { clearInterval(obs); clearInterval(done); res({ seen, ms: performance.now() - t0 }) } }, 50);
    }));
    ok(JSON.stringify(seq.seen) === JSON.stringify([...Array(42).keys()]), tag + ' Listen first lights n0..n41 in order: ' + seq.seen.join(','));
    ok(seq.ms > 32000 && seq.ms < 35000, tag + ' whole song ~33 s at 88: ' + Math.round(seq.ms) + ' ms');
    // map box lights while playing line 3
    const mapLit = await p.evaluate(() => new Promise(res => { document.querySelector('.piece[data-line="2"] .play').click(); setTimeout(() => { res([...document.querySelectorAll('.map.top .box.lit')].map(b => b.dataset.line)); window.pbStop() }, 900) }));
    ok(mapLit.length === 1 && mapLit[0] === '2', tag + ' line 3 lights map box 3 only');
    // a tap on map box 5: on a phone only line 5 stands under the map while it plays, the box in sight; a second tap stops and all six lines are back
    const tap = await p.evaluate(() => new Promise(res => { const m = document.querySelector('.map.top'); m.scrollIntoView({ block: 'start' }); const b = m.querySelector('[data-line="4"]'), vis = () => [...document.querySelectorAll('#wholeTop .wl')].filter(x => x.offsetHeight).length; b.click(); setTimeout(() => { const x = document.querySelector('#wholeTop .bbx').getBoundingClientRect(), r = { vis: vis(), inside: x.top > 0 && x.bottom < innerHeight, line: document.querySelector('#wholeTop .bbx').parentNode.dataset.l }; b.click(); setTimeout(() => { r.after = vis(); r.lit = document.querySelectorAll('.lit').length; res(r) }, 100) }, 900) }));
    ok(tap.vis === (w < 641 ? 1 : 6) && (w > 640 || tap.inside) && tap.line === '4' && tap.after === 6 && !tap.lit, tag + ' map box 5: ' + JSON.stringify(tap));
    // Slow is slower
    const slowMs = await p.evaluate(() => new Promise(res => { const b = document.querySelector('.piece[data-line="0"] .slow'), t0 = performance.now(); b.click();
      const i = setInterval(() => { if (!b.classList.contains('on') && performance.now() - t0 > 500) { clearInterval(i); res(performance.now() - t0) } }, 30) }));
    ok(slowMs > 8700 && slowMs < 10200, tag + ' line 1 Slow ~9.1 s: ' + Math.round(slowMs));
    // Stop works
    const stopped = await p.evaluate(() => new Promise(res => { const b = document.getElementById('playWhole'); b.click(); setTimeout(() => { b.click(); setTimeout(() => res(!b.classList.contains('on') && !document.querySelector('.lit')), 100) }, 700) }));
    ok(stopped, tag + ' Stop clears the lights');
    // the map box stays lit for its whole line; the glow of "find the fingers" rests while the music plays
    const steady = await p.evaluate(() => new Promise(res => { document.querySelector('.piece[data-line="0"] .play').click(); let n = 0, on = 0, glow = 0; const i = setInterval(() => { const l = [...document.querySelectorAll('.box.lit')]; if (!l.length && !n) return; n++; if (l.length === 1 && l[0].dataset.line === '0') on++; const k = document.querySelector('.wk.next:not(.lit)'); if (k && getComputedStyle(k).boxShadow !== 'none') glow++ }, 10); setTimeout(() => { clearInterval(i); pbStop(); res({ n, on, glow }) }, 2500) }));
    ok(steady.n > 100 && steady.on === steady.n && steady.glow === 0, tag + ' map box steady, no glow while playing ' + JSON.stringify(steady));
    // counts light during clap along (rhythm section)
    const ct = await p.evaluate(() => new Promise(res => { document.getElementById('clapAll').click(); setTimeout(() => { const l = [...document.querySelectorAll('#rhythm ~ .counts .ct.lit')].length; window.pbStop(); res(l) }, 4800) }));
    ok(ct >= 1, tag + ' clap along lights the count under the notes');
    // practice: follow the glow on line 3
    await p.click('.ptab[data-p="2"]');
    ok(await p.$eval('#pscore', e => e.querySelectorAll('.nh').length) === 7, tag + ' practice line 3 score has 7 notes');
    const seqM = [67, 67, 65, 65, 64, 64, 62];
    ok(await p.$eval('.kb .wk.next', e => +e.dataset.k) === 67, tag + ' first glowing key G');
    await p.click('.kb .wk[data-k="60"]'); ok((await p.textContent('#kbmsg')).includes('Not that one'), tag + ' wrong key says so');
    for (const m of seqM) await p.click('.kb .wk[data-k="' + m + '"]');
    ok((await p.textContent('#kbmsg')).includes('Well done'), tag + ' fingers done');
    // the finger numbers follow the line; lines 3 and 4 share their steps and counts
    const fn = []; for (const t of [0, 1, 2]) { await p.click('.ptab[data-p="' + t + '"]'); fn.push(await p.$$eval('.kb .fn', es => es.filter(e => e.textContent).map(e => e.dataset.f + ':' + e.textContent).join(' '))) }
    ok(JSON.stringify(fn) === JSON.stringify(['60:1 67:4 69:5', '60:1 62:2 64:3 65:4', '62:2 64:3 65:4 67:5']), tag + ' finger numbers by line: ' + fn.join(' / '));
    const l4 = await p.evaluate(() => new Promise(res => { document.querySelector('.piece[data-line="2"] .play').click(); const s = new Set(), st = new Set(); let score = 0; const i = setInterval(() => { document.querySelectorAll('.box.lit').forEach(b => s.add(b.dataset.line)); if (document.querySelector('.box.lit') && document.querySelector('.box.lit').dataset.line === '3') { document.querySelectorAll('#line3 .stairs .lit').forEach(b => st.add(b.dataset.m)); if (document.querySelector('#line3 .fr[data-l="3"] .nh.lit') && document.querySelector('#line3 .fr[data-l="3"] .bbx')) score++ } }, 20); setTimeout(() => { clearInterval(i); const on = document.querySelector('.piece[data-line="2"] .play').classList.contains('on'); pbStop(); res({ boxes: [...s].join(), steps: st.size, score, on }) }, 11900) }));
    ok(l4.boxes === '2,3' && l4.steps === 7 && l4.score > 50 && !l4.on, tag + ' lines 3 and 4 play in one go: ' + JSON.stringify(l4));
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
    for (const [sel, host, ms] of [['#listenFirst', '#wholeTop', 4000], ['.piece[data-line="2"] .play', '#line3', 2200], ['#clapAll', '.rhy', 6000], ['#pSlow', '#pscore', 6000]]) { const b = await beat(sel, host, ms); ok(b.on > .85 && b.late < 70 && b.gap < 1, tag + ' square ' + sel + ': ' + b.n + ' cells, late ≤ ' + b.late + ' ms, off the sound ≤ ' + b.gap + ' ms, ' + b.seq) }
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
