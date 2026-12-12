// Menus, custom, My voice, Korean, reduced motion, no needle; pictures. node t2.js <outdir>
const { openPage, chromium } = require('./t1.js'); const fs = require('fs');
const OUT = process.argv[2] || 'pics'; fs.mkdirSync(OUT, { recursive: true });
const clean = e => e.filter(x => !/404|Failed to load resource/.test(x));
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const res = [];
  const ok = (c, msg) => { res.push((c ? 'OK   ' : 'FAIL ') + msg); };
  for (const [w, h, tag] of [[390, 844, 'phone'], [1280, 1000, 'desktop']]) {
    const { ctx, p, errs } = await openPage(b, w, h, { dsf: 2 });
    await p.screenshot({ path: `${OUT}/${tag}-1-stopped.png`, fullPage: false });
    // each menu: opens, screenshot, closes by Escape (focus back on pill) and by an outside tap
    for (const id of ['time', 'beat', 'sound']) {
      await p.click(`[data-testid=mt-pill-${id}]`); await p.waitForTimeout(250);
      ok(await p.isVisible(`[data-testid=mt-menu-${id}]`), `${tag} ${id} menu opens`);
      const box = await p.locator(`[data-testid=mt-menu-${id}]`).boundingBox();
      ok(box.x >= 0 && box.x + box.width <= w + 1, `${tag} ${id} menu inside the screen (${Math.round(box.x)}..${Math.round(box.x + box.width)})`);
      await p.screenshot({ path: `${OUT}/${tag}-2-menu-${id}.png`, fullPage: false });
      if (id === 'beat' && w <= 600) { await p.evaluate(() => { document.querySelector('[data-testid=mt-menu-beat]').scrollTop = 1e4; }); await p.waitForTimeout(100); await p.screenshot({ path: `${OUT}/${tag}-2-menu-beat-lower.png` }); }
      await p.keyboard.press('Escape'); await p.waitForTimeout(150);
      ok(!(await p.isVisible(`[data-testid=mt-menu-${id}]`)), `${tag} ${id} closes on Escape`);
      ok(await p.evaluate(id => document.activeElement && document.activeElement.dataset.testid === 'mt-pill-' + id, id), `${tag} ${id} focus back on its pill`);
      await p.click(`[data-testid=mt-pill-${id}]`); await p.waitForTimeout(150);
      await p.mouse.click(w - 10, 160); await p.waitForTimeout(150);
      ok(!(await p.isVisible(`[data-testid=mt-menu-${id}]`)), `${tag} ${id} closes on an outside tap`);
    }
    // pick 6/8: dots 1-6, bpm doubled
    await p.click('[data-testid=mt-pill-time]'); await p.click('[data-testid=mt-menu-time] >> text="6/8"'); await p.waitForTimeout(150);
    ok((await p.locator('.md-beat').count()) === 6 && (await p.textContent('[data-testid=md-bpm]')) === '176', `${tag} 6/8: 6 dots, 88 -> 176`);
    await p.click('[data-testid=mt-pill-time]'); await p.click('[data-testid=mt-menu-time] >> text="7/8 (3+2+2)"'); await p.waitForTimeout(150);
    ok((await p.locator('.md-beat').count()) === 7 && (await p.textContent('[data-testid=md-bpm]')) === '88', `${tag} 7/8 (3+2+2): 7 dots, back to 88`);
    await p.click('[data-testid=mt-pill-time]'); await p.click('[data-testid=mt-menu-time] >> text="4/4"'); await p.waitForTimeout(150);
    // custom: open, every beat in 5, then each beat its own, a pulse cycled, Reset
    await p.click('[data-testid=mt-pill-beat]'); await p.click('[data-testid=md-sub-custom]'); await p.waitForTimeout(150);
    for (let i = 0; i < 2; i++) await p.click('[data-testid=md-custom] >> [aria-label=More]');
    ok((await p.textContent('[data-testid=md-cust-n]')) === '5', `${tag} custom: every beat 5`);
    await p.click('[data-testid=md-each]'); await p.waitForTimeout(100);
    if (w > 600) await p.screenshot({ path: `${OUT}/${tag}-3-custom-menu.png`, fullPage: false });
    else { await p.evaluate(() => { document.querySelector('[data-testid=mt-menu-beat]').scrollTop = 1e4; }); await p.waitForTimeout(100); await p.screenshot({ path: `${OUT}/${tag}-3-custom-menu.png` }); }
    await p.keyboard.press('Escape'); await p.waitForTimeout(100);
    await p.click('.md-beat:nth-child(2) .md-n button:first-child'); await p.click('.md-beat:nth-child(2) .md-n button:first-child');
    await p.click('[data-testid=md-pulses-0] button:nth-child(2)'); await p.click('[data-testid=md-pulses-0] button:nth-child(3)'); await p.click('[data-testid=md-pulses-0] button:nth-child(3)');
    const cls = await p.evaluate(() => [...document.querySelectorAll('[data-testid=md-pulses-0] button')].map(x => x.className.split(' ')[1]).join(''));
    ok(cls === 'LSLNN' && (await p.locator('[data-testid=md-pulses-1] button').count()) === 3, `${tag} custom: beat 1 pulses ${cls} (want LSLNN), beat 2 has 3`);
    await p.screenshot({ path: `${OUT}/${tag}-4-custom-open.png`, fullPage: false });
    const stored = await p.evaluate(() => localStorage.getItem('pb_metro_custom_v1'));
    ok(stored && JSON.parse(stored).each === true, `${tag} custom remembered on the device`);
    await p.reload(); await p.waitForSelector('[data-testid=md-dial]'); await p.waitForTimeout(300);
    await p.click('[data-testid=mt-pill-beat]'); await p.click('[data-testid=md-sub-custom]'); await p.waitForTimeout(100);
    ok((await p.locator('[data-testid=md-pulses-1] button').count()) === 3, `${tag} custom still there after a reload`);
    await p.click('[data-testid=md-reset]'); await p.waitForTimeout(100);
    ok(!(await p.isVisible('[data-testid=md-pulses-0]')) && (await p.evaluate(() => JSON.parse(localStorage.getItem('pb_metro_custom_v1')).each)) === false, `${tag} Reset: back to beat only`);
    // My voice
    await p.click('[data-testid=mt-pill-sound]'); await p.click('[data-testid=mt-menu-sound] >> text="My voice"'); await p.waitForTimeout(300);
    ok(await p.isVisible('[data-testid=mt-myvoice]'), `${tag} My voice opens the recorder under the card`);
    const last = await p.evaluate(() => { const r = document.querySelector('[data-testid=mt-myvoice]'); return r.innerText; });
    ok(/\band\b/.test(last) && !/\n\+\n/.test(last), `${tag} recorder's last word reads "and"`);
    await p.screenshot({ path: `${OUT}/${tag}-5-my-voice.png`, fullPage: false });
    // back to woodblock, play: needle swings, only the sounding dot is red
    await p.click('[data-testid=mt-pill-sound]'); await p.click('[data-testid=mt-menu-sound] >> text="Woodblock"'); await p.waitForTimeout(200);
    await p.click('[data-testid=mt-go]'); await p.waitForTimeout(1300);
    const reds = await p.evaluate(() => [...document.querySelectorAll('.md-dot')].filter(d => getComputedStyle(d).backgroundColor === 'rgb(228, 87, 46)').length);
    ok(reds <= 1, `${tag} playing: ${reds} red dot(s)`);
    // no needle any more (her 20:27): only the ring, BPM, the number and the word inside the dial; a lit dot in the picture
    ok(await p.evaluate(() => !document.querySelector('[data-testid=md-needle],[data-testid=md-weight]') && (d => d.querySelectorAll('[data-testid=md-ticks] line').length === 60 && d.querySelectorAll('[data-testid=md-bow]').length === 1 && d.querySelectorAll('[data-testid=md-cameo]').length === 1 && d.querySelectorAll('text').length === 3 && d.querySelectorAll(':scope > circle').length === 3)(document.querySelector('[data-testid=md-dial]'))), `${tag} The Butler's Metronome: no needle; watch bow, face, two rings, 60 ticks, the cameo, 3 texts`);
    for (let i = 0; i < 80; i++) { if (await p.evaluate(() => document.querySelectorAll('.md-dot.on').length === 1)) break; await p.waitForTimeout(15); }
    await p.screenshot({ path: `${OUT}/${tag}-6-playing.png`, fullPage: false });
    ok((await p.textContent('[data-testid=mt-go]')).includes('Stop'), `${tag} Start becomes Stop`);
    await p.click('[data-testid=mt-go]');
    // Korean
    await p.click('text=한국어'); await p.waitForTimeout(300);
    const ko = await p.evaluate(() => document.querySelector('[data-testid=metro-site]').innerText);
    ok(/시작/.test(ko) && /탭/.test(ko), `${tag} Korean: 시작, 탭`);
    ok(new URL(p.url()).searchParams.get('site') === '1', `${tag} address keeps site=1 after the language switch`);
    await p.screenshot({ path: `${OUT}/${tag}-7-korean.png`, fullPage: false });
    const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    ok(sx <= 0, `${tag} no sideways scroll (${sx})`);
    ok(clean(errs).length === 0, `${tag} no console errors ${JSON.stringify(clean(errs))}`);
    await ctx.close();
  }
  // Reduced motion: the dots still light while playing
  { const { ctx, p, errs } = await openPage(b, 390, 844, { reduce: true });
    await p.click('[data-testid=mt-go]'); let lit = 0;
    for (let i = 0; i < 40; i++) { lit = Math.max(lit, await p.evaluate(() => document.querySelectorAll('.md-dot.on').length)); await p.waitForTimeout(40); }
    ok(lit === 1, `reduced motion: dots still light (${lit})`);
    await ctx.close(); }
  await b.close();
  console.log(res.join('\n')); console.log(res.some(x => x.startsWith('FAIL')) ? 'SOME FAILED' : 'ALL OK');
})();
