// Studio F13: lesson.html "Times that suit you" with a stubbed Supabase (made-up data only).
//   node t-lesson.js <lesson html> <outdir>     (playwright as installed; Chromium)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const FILE = path.resolve(process.argv[2]), OUT = process.argv[3] || 'out'; fs.mkdirSync(OUT, { recursive: true });
const TOK = 'a'.repeat(40);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m); } else { fail++; console.log('FAIL', m); } };
async function open(b, { w = 390, h = 844, hash = '#k=' + TOK, avail = 'saved', touch = false, saveAnswer } = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: touch, isMobile: touch, locale: 'en-AU', timezoneId: 'Australia/Sydney' });
  const p = await ctx.newPage(); const errs = [], calls = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.route('**/*', async r => {
    const u = r.request().url();
    if (u.startsWith('http://pb.test/lesson.html')) return r.fulfill({ path: FILE, contentType: 'text/html' });
    const m = /\/rest\/v1\/rpc\/(\w+)/.exec(u);
    if (m) {
      const body = JSON.parse(r.request().postData() || '{}'); calls.push({ fn: m[1], body });
      if (m[1] === 'pb_lesson_info') return r.fulfill({ json: { name: 'Mia', lessons: [{ day: 'Monday', time: '16:00' }], minutes: 30, notice_hours: 48, server_time: new Date().toISOString() } });
      if (m[1] === 'pb_avail_get') {
        if (avail === 'missing') return r.fulfill({ status: 404, json: { code: 'PGRST202' } });
        if (avail === 'none') return r.fulfill({ json: { ok: true, from: 'none', avail: null } });
        return r.fulfill({ json: { ok: true, from: 'family', at: '2026-12-13T08:00:00Z', avail: { cells: ['Tuesday 16:00', 'Tuesday 16:30'], pref: [{ day: 'Tuesday', time: '16:00' }], note: 'Not in swimming term' } } });
      }
      if (m[1] === 'pb_save_avail') return r.fulfill({ json: saveAnswer || { ok: true, at: new Date().toISOString(), avail: body.p_avail } });
      return r.fulfill({ status: 404, json: {} });
    }
    return r.fulfill({ status: 204, body: '' });   // fonts
  });
  await p.goto('http://pb.test/lesson.html' + hash); await p.waitForTimeout(600);
  return { ctx, p, errs, calls };
}
const pressed = p => p.$$eval('#tgrid .c[aria-pressed="true"]', bs => bs.map(b => b.dataset.k));
const sideways = p => p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  // 1. before the migration: pb_avail_get answers 404 -> no section, page as before
  let o = await open(b, { avail: 'missing' });
  ok(await o.p.isHidden('#times') && await o.p.isHidden('#tlink'), 'no migration: the section and its link stay hidden');
  ok(await o.p.$$eval('#lessons .les', x => x.length) === 4 && o.errs.length === 0, 'no migration: the next four Mondays (60 days ahead since phase K; before it 3 in 21 days), no errors');
  await o.ctx.close();
  // 2. saved times show; mouse drag paints; save sends the right value
  o = await open(b, { w: 1280, h: 900 });
  ok(await o.p.isVisible('#times') && await o.p.isVisible('#tlink'), 'section and link shown');
  ok(JSON.stringify(await pressed(o.p)) === JSON.stringify(['Tuesday 16:00', 'Tuesday 16:30']), 'saved cells shown');
  ok(await o.p.$eval('[data-pd="0"]', s => s.value) === 'Tuesday' && await o.p.$eval('[data-pt="0"]', s => s.value) === '16:00' && await o.p.inputValue('#tnote') === 'Not in swimming term', 'saved 1st choice and note shown');
  ok(await o.p.$eval('#times .sub', e => e.textContent.includes('Mia could come')), 'the child\'s first name in the line');
  const box = async k => { const e = await o.p.$(`[data-k="${k}"]`); await e.scrollIntoViewIfNeeded(); return e.boundingBox(); };
  let a = await box('Wednesday 15:00'), z = await box('Wednesday 16:30');
  await o.p.mouse.move(a.x + a.width / 2, a.y + 5); await o.p.mouse.down();
  for (let i = 1; i <= 8; i++) await o.p.mouse.move(a.x + a.width / 2, a.y + 5 + (z.y - a.y) * i / 8);
  await o.p.mouse.up();
  let pr = await pressed(o.p);
  ok(['Wednesday 15:00', 'Wednesday 15:30', 'Wednesday 16:00', 'Wednesday 16:30'].every(k => pr.includes(k)) && pr.length === 6, 'mouse drag paints Wed 3:00-5:00 pm');
  a = await box('Tuesday 16:00'); await o.p.mouse.click(a.x + 5, a.y + 5);
  ok(!(await pressed(o.p)).includes('Tuesday 16:00'), 'mouse click unpaints one cell');
  await o.p.focus('[data-k="Friday 17:00"]'); await o.p.keyboard.press('Enter');
  ok((await pressed(o.p)).includes('Friday 17:00'), 'keyboard Enter paints a cell');
  await o.p.selectOption('[data-pd="1"]', 'Wednesday'); await o.p.fill('[data-pt="1"]', '15:10');   // any minute (her 29 Dec 18:13)
  await o.p.selectOption('[data-pd="2"]', 'Friday');   // no time: dropped
  await o.p.fill('#tnote', '  After school only  ');
  await o.p.click('#tsave'); await o.p.waitForTimeout(300);
  const sv = o.calls.filter(c => c.fn === 'pb_save_avail').pop();
  ok(sv && sv.body.p_token === TOK && sv.body.p_avail.cells.length === 6 && sv.body.p_avail.cells.includes('Friday 17:00') && !sv.body.p_avail.cells.includes('Tuesday 16:00'), 'save sends the painted cells');
  ok(sv && JSON.stringify(sv.body.p_avail.pref) === JSON.stringify([{ day: 'Tuesday', time: '16:00' }, { day: 'Wednesday', time: '15:10' }]) && sv.body.p_avail.note === 'After school only', 'save sends two whole choices and the trimmed note');
  ok(Object.keys(sv.body.p_avail).sort().join() === 'cells,from,note,pref', 'save sends nothing else (from since phase L)');
  ok(await o.p.isVisible('#tsaved') && (await o.p.textContent('#tsaved')).startsWith('Saved, '), 'Saved line shown');
  await o.p.screenshot({ path: OUT + '/03-times-1280.png', fullPage: true });
  ok(o.errs.length === 0 && await sideways(o.p) <= 0, '1280: no errors, no sideways scroll');
  await o.ctx.close();
  // 3. phone (touch): taps toggle, the page still scrolls over the grid
  for (const w of [320, 390]) {
    o = await open(b, { w, h: 740, touch: true, avail: 'none', hash: '#k=' + TOK + '&times' });
    ok(await o.p.isVisible('#times') && (await pressed(o.p)).length === 0, w + ': nothing marked yet');
    ok(await o.p.evaluate(() => scrollY) > 300, w + ': &times opens at the section');
    await o.p.tap('[data-k="Monday 16:00"]'); await o.p.tap('[data-k="Monday 16:30"]'); await o.p.tap('[data-k="Monday 16:30"]');
    ok(JSON.stringify(await pressed(o.p)) === '["Monday 16:00"]', w + ': tap paints, second tap unpaints');
    ok(await o.p.$eval('#tgrid', g => getComputedStyle(g).touchAction) === 'pan-y', w + ': the grid lets the page scroll (touch-action pan-y)');
    const cw = await o.p.$eval('[data-k="Monday 16:00"]', e => e.getBoundingClientRect().width);
    ok(cw >= 28, w + ': cells at least 28 px wide (' + cw.toFixed(1) + ')');
    ok(await sideways(o.p) <= 0 && o.errs.length === 0, w + ': no sideways scroll, no errors');
    await o.p.evaluate(() => scrollTo(0, 0)); await o.p.screenshot({ path: OUT + `/0${w === 320 ? 1 : 2}-phone-${w}-top.png` });
    await o.p.$eval('#times', e => e.scrollIntoView()); await o.p.screenshot({ path: OUT + `/0${w === 320 ? 1 : 2}-phone-${w}-times.png`, fullPage: false });
    await o.ctx.close();
  }
  // 4. errors from the server
  for (const [ans, txt] of [[{ ok: false, reason: 'too_many' }, 'saved many times'], [{ ok: false, reason: 'note' }, '300 characters'], [{ ok: false, reason: 'link' }, 'no longer active']]) {
    o = await open(b, { saveAnswer: ans }); await o.p.click('#tsave'); await o.p.waitForTimeout(200);
    ok(await o.p.isVisible('#terr') && (await o.p.textContent('#terr')).includes(txt) && await o.p.isHidden('#tsaved'), 'server answer ' + ans.reason + ' shown');
    await o.ctx.close();
  }
  // 5. the old part still works: a lesson change goes through
  o = await open(b, {}); await o.p.click('#lessons .les'); await o.p.click('#o-online'); await o.p.click('#send'); await o.p.waitForTimeout(200);
  ok(o.calls.some(c => c.fn === 'pb_lesson_request'), 'lesson change still sent');
  await o.ctx.close();
  // 6. #demo
  o = await open(b, { hash: '#demo', w: 390 });
  ok(await o.p.isVisible('#times') && (await pressed(o.p)).length === 4 && o.calls.length === 0, '#demo shows sample times and calls nothing');
  await o.p.click('#tsave'); await o.p.waitForTimeout(100); ok(await o.p.isVisible('#tsaved') && o.calls.length === 0, '#demo save sends nothing');
  await o.ctx.close();
  await b.close();
  console.log(`\n${pass} passed, ${fail} failed`);
})();
