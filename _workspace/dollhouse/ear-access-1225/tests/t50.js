// DIR=L60 W=390 node ea/t50.js : who gets what on the ear training pages
const pw = require('playwright'); const { mk } = require('../lad.js'); const W = +(process.env.W || 390), TK = 'a'.repeat(40);
(async () => { const b = await pw.chromium.launch(); let bad = 0; const ok = (c, m) => { if (!c) { bad++; console.log('FAIL', m); } };
  const open = async (url, { ls = {}, rpc = 'none' } = {}) => { const o = await mk(b, W); const { p } = o;
    await p.route('**/rest/v1/rpc/**', r => { const fn = r.request().url().split('/').pop(); if (rpc === 'offline') return r.abort(); return r.fulfill({ status: 200, contentType: 'application/json', body: fn === 'pb_student_info' ? (rpc === 'ok' ? '{"name":"Test"}' : 'null') : 'null' }); });
    await p.addInitScript((ls) => { for (const k in ls) if (localStorage.getItem(k) == null) localStorage.setItem(k, ls[k]); }, ls);
    await p.goto('http://pb.test' + url); await p.waitForTimeout(3500); return o; };
  const who = (p) => p.evaluate(() => document.querySelector('[data-ear-only]').getAttribute('data-ear-who'));
  const ga = (p, n) => p.evaluate((n) => (window.dataLayer || []).filter(a => a[0] === 'event' && a[1] === n).map(a => JSON.stringify(a[2])), n);
  const fin = async (o, name) => { const side = await o.p.evaluate(() => document.documentElement.scrollWidth - innerWidth); const e = o.errs.filter(x => !/ERR_FAILED|Failed to load/.test(x)); ok(side <= 0, name + ' side ' + side); ok(!e.length, name + ' ' + e.join('|')); };
  // who
  for (const [name, url, opt, want] of [['visitor', '/ear-training/', {}, 'visitor'], ['link in address', '/ear-training/#k=' + TK, { rpc: 'ok' }, 'student'], ['stored link', '/ear-training/', { rpc: 'ok', ls: { pb_link_token_v1: TK, pb_link_name_v1: 'Test' } }, 'student'],
    ['stored link offline', '/ear-training/', { rpc: 'offline', ls: { pb_link_token_v1: TK, pb_link_name_v1: 'Test' } }, 'student'], ['dead link', '/ear-training/#k=' + TK, { rpc: 'dead' }, 'visitor'],
    ['teacher', '/ear-training/', { ls: { 'sb-x-auth-token': '{"user":{"email":"t@x.y"}}' } }, 'teacher'], ['teacher as visitor', '/ear-training/?visitor=1', { ls: { 'sb-x-auth-token': '{"user":{"email":"t@x.y"}}' } }, 'visitor']]) {
    const o = await open(url, opt); const w = await who(o.p); ok(w === want, name + ' is ' + w); if (name === 'dead link') ok(await o.p.$('[data-ear-badlink]'), 'dead link line');
    await o.p.click('[data-ear-skills]'); await o.p.waitForTimeout(250); await o.p.click('[data-ear-skill-card="rhythm"]'); await o.p.waitForTimeout(400); const n = await o.p.$$eval('[data-shut="1"]', x => x.length), t = await o.p.$$eval('[data-step]', x => x.length);
    ok(want === 'visitor' ? n === t - 1 : n === 0, name + ' locks ' + n + '/' + t); console.log(name, w, 'locked', n + '/' + t); await fin(o, name); await o.ctx.close(); }
  // the visitor, all the way
  const o = await open('/ear-training/'), { p } = o; await p.screenshot({ path: `ea/home-${W}.png`, fullPage: true });
  await p.click('[data-ear-skills]'); await p.waitForTimeout(250); await p.screenshot({ path: `ea/skills-${W}.png` });
  const skills = await p.$$eval('[data-ear-skill-card]', x => x.map(e => e.getAttribute('data-ear-skill-card')));
  for (const id of skills) { await p.click(`[data-ear-skill-card="${id}"]`); await p.waitForTimeout(350); const st = await p.$$('[data-step]');
    ok((await p.$$('[data-ear-soon]')).length === 0, id + ' opens with a soon card'); await st[0].click(); await p.waitForTimeout(700); ok(await p.$('[data-step-open]') && !(await p.$('[data-step]')), id + ' step 1 not on its own page'); await p.click('[data-ep-back]'); await p.waitForTimeout(200);
    for (let k = 1; k < st.length; k++) { await (await p.$$('[data-step]'))[k].click(); await p.waitForTimeout(120); ok(await p.$('[data-ear-soon]') && !(await p.$('[data-step-open]')), id + ' step ' + (k + 1) + ' is open'); }
    if (id === skills[0]) await p.screenshot({ path: `ea/skill-${W}.png` });
    if (id === 'rhythm') ok(!(await p.$('[data-rr]')), 'Rhythm reading still on the skill page');
    await p.click('[data-skill-back]'); await p.waitForTimeout(250); }
  await p.click('button:has-text("← Ear training")'); await p.waitForTimeout(250);
  await p.click('[data-ear-read]'); await p.waitForTimeout(400); { for (const [lv, free] of [[1, 1], [2, 1], [3, 0], [8, 0]]) { await p.click(`[data-rr-level="${lv}"]`); await p.waitForTimeout(200); const cur = await p.getAttribute('[data-rr]', 'data-rr'); ok(free ? cur == lv : cur == 2, 'rhythm level ' + lv + ' -> ' + cur); } await p.evaluate(() => scrollTo(0, 0)); await p.screenshot({ path: `ea/rhythm-${W}.png` }); } await p.click('button:has-text("← Ear training")'); await p.waitForTimeout(250);
  await p.click('[data-ear-play]'); await p.waitForTimeout(500); ok(!(await p.$('[data-ear-soon]')), 'Ode locked'); await p.click('button:has-text("← Ear training")'); await p.waitForTimeout(250);
  const gs = await p.$$eval('[data-ear-grade]', x => x.map(e => e.getAttribute('data-ear-grade'))); let nTests = 0, freeSeen = 0;
  for (const g of gs) { await p.click(`[data-ear-grade="${g}"]`); await p.waitForTimeout(300); await p.click('[data-aural="mock-start"]'); await p.waitForTimeout(150); ok(await p.$('[data-ear-soon]') && !(await p.$('[data-ear-grade-mode="mock"]')), g + ' mock opens');
    if (g === 'Grade 3') { await p.screenshot({ path: `ea/grade-${W}.png`, fullPage: true }); }
    const rows = await p.$$eval('[data-ear-test-row]', x => x.map(e => e.getAttribute('data-ear-test-row')));
    for (const r of rows) { nTests++; await p.click(`[data-ear-test-row="${r}"]`); await p.waitForTimeout(350); if (await p.getAttribute(`[data-ear-test-row="${r}"]`, 'data-test-shut', { timeout: 300 }).catch(() => null) === '1') { ok(await p.$('[data-ear-soon]') && !(await p.$('[data-step]')), g + ' ' + r + ' closed test'); await p.click(`[data-ear-test-row="${r}"]`); await p.waitForTimeout(100); continue; } const own = await p.$('[data-ep-back]'); if (own) { await own.click(); await p.waitForTimeout(200); } const f = await p.$$eval('[data-shut="0"]', x => x.length); freeSeen += f; ok(!!own === f > 0, g + ' ' + r + ' own page ' + !!own + ' free ' + f); ok(!(await p.$('[data-ear-soon]')), g + r + ' soon by itself'); if (!f) ok(!(await p.$('[data-step-open]')), g + ' ' + r + ' locked test open'); await p.click('button.ghost-btn:has-text("←")'); await p.waitForTimeout(150); }
    await p.click('button:has-text("← Ear training")'); await p.waitForTimeout(250); }
  console.log('tests', nTests, 'free steps met there', freeSeen);
  // the ear check, answered 'I don't know', then a result with everything reachable
  await p.click('[data-ear-check-start]'); for (let i = 0; i < 9; i++) { await p.waitForTimeout(250); await p.click('[data-ear-check-dunno]'); await p.waitForTimeout(200); await p.click('[data-ear-check-next]'); }
  await p.waitForTimeout(500); ok(await p.$('[data-ear-result]'), 'no ear check result'); await p.screenshot({ path: `ea/result-${W}.png`, fullPage: true });
  console.log('ear_open', await ga(p, 'ear_open'), 'locked', (await ga(p, 'ear_locked')).length, (await ga(p, 'ear_locked')).slice(0, 3), 'check', await ga(p, 'ear_check_done')); await fin(o, 'visitor'); await o.ctx.close();
  // every free step done: the home says so
  { const rec = {}; const o2 = await open('/ear-training/'); await o2.p.click('[data-ear-skills]'); await o2.p.waitForTimeout(250); const free = []; for (const id of skills) { await o2.p.click(`[data-ear-skill-card="${id}"]`); await o2.p.waitForTimeout(250); free.push(await o2.p.getAttribute('[data-step]', 'data-step')); await o2.p.click('[data-skill-back]'); await o2.p.waitForTimeout(150); } await o2.ctx.close(); console.log('free:', free.join(' ')); }
  console.log(bad ? 'BAD ' + bad : 'ALL OK'); await b.close(); })();
