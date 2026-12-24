// Studio phase K: lesson.html leaves out days with no lesson and names them (made-up data, stubbed Supabase).
//   node t-k.js <lesson html> <outdir>
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const FILE = path.resolve(process.argv[2]), OUT = process.argv[3] || 'out-k'; fs.mkdirSync(OUT, { recursive: true });
const TOK = 'a'.repeat(40);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m); } else { fail++; console.log('FAIL', m); } };
const OFF = { terms: [{start:'2027-01-28',end:'2027-04-09'},{start:'2027-04-29',end:'2027-07-02'},{start:'2027-07-20',end:'2027-09-24'},{start:'2027-10-11',end:'2027-12-17'}],
  days: ['2027-03-26','2027-03-27','2027-03-29','2027-04-26','2027-06-14','2027-10-04'],
  closed: [{ from: '2027-01-06', to: '2027-01-27', label: 'Christmas break' }] };
const NOW = '2026-12-24T01:00:00Z';   // Thu 24 Dec 2026, 12:00 Sydney
async function open(b, { w = 390, h = 844, hash = '#k=' + TOK, lessons = [{ day: 'Wednesday', time: '16:00' }], off = OFF, now = NOW, reqAnswer } = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, locale: 'en-AU', timezoneId: 'Australia/Sydney' });
  const p = await ctx.newPage(); const errs = [], calls = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.route('**/*', async r => {
    const u = r.request().url();
    if (u.startsWith('http://pb.test/lesson.html')) return r.fulfill({ path: FILE, contentType: 'text/html' });
    const m = /\/rest\/v1\/rpc\/(\w+)/.exec(u);
    if (m) {
      const body = JSON.parse(r.request().postData() || '{}'); calls.push({ fn: m[1], body });
      if (m[1] === 'pb_lesson_info') { const j = { name: 'Mia', lessons, minutes: 30, notice_hours: 48, server_time: now }; if (off) j.off = off; return r.fulfill({ json: j }); }
      if (m[1] === 'pb_lesson_request') return r.fulfill({ json: reqAnswer || { ok: true, in_time: true, hours_before: 100 } });
      return r.fulfill({ status: 404, json: { code: 'PGRST202' } });
    }
    return r.fulfill({ status: 204, body: '' });
  });
  await p.goto('http://pb.test/lesson.html' + hash); await p.waitForTimeout(600);
  return { ctx, p, errs, calls };
}
const dates = p => p.$$eval('#lessons .les .d', ds => ds.map(d => d.textContent.replace(/(\D)(\d)/, '$1 $2').replace(/(\d)(\D)/, '$1 $2').replace(/\s+/g, ' ').trim()));
const note = p => p.$eval('#offnote', e => e.hidden ? '' : e.innerText.trim());
const sideways = p => p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  for (const w of [390, 1280]) {
    let o = await open(b, { w });
    let d = await dates(o.p);
    ok(JSON.stringify(d) === JSON.stringify(['Wed 30 Dec', 'Wed 3 Feb', 'Wed 10 Feb', 'Wed 17 Feb']), w + ' Wednesday: 30 Dec, then 3, 10, 17 Feb (6-27 Jan closed) — got ' + JSON.stringify(d));
    ok(await note(o.p) === 'Christmas break: no lesson from Wed 6 Jan to Wed 27 Jan.', w + ' note names the break — got ' + JSON.stringify(await note(o.p)));
    ok(await sideways(o.p) <= 0 && o.errs.length === 0, w + ' no sideways scroll, no errors ' + o.errs.join(' | '));
    await o.p.screenshot({ path: `${OUT}/wed-${w}.png`, fullPage: false });
    await o.ctx.close();
  }
  let o = await open(b, { lessons: [{ day: 'Monday', time: '16:00' }, null] });
  ok(JSON.stringify(await dates(o.p)) === JSON.stringify(['Mon 28 Dec', 'Mon 4 Jan', 'Mon 1 Feb', 'Mon 8 Feb']), 'Monday: 28 Dec, 4 Jan, then 1, 8 Feb');
  ok(await note(o.p) === 'Christmas break: no lesson from Mon 11 Jan to Mon 25 Jan.', 'Monday note');
  await o.ctx.close();
  // two lessons a week
  o = await open(b, { lessons: [{ day: 'Monday', time: '16:00' }, { day: 'Thursday', time: '17:30' }] });
  ok(JSON.stringify(await dates(o.p)) === JSON.stringify(['Thu 24 Dec', 'Mon 28 Dec', 'Thu 31 Dec', 'Mon 4 Jan']), 'two a week: today 5:30 pm and the next three — got ' + JSON.stringify(await dates(o.p)));
  ok(await note(o.p) === '', 'two a week: no closed day before the 4th lesson, no note — got ' + JSON.stringify(await note(o.p)));
  await o.ctx.close();
  // between terms: April 2027 (Term 1 ends 9 Apr, Term 2 starts 29 Apr; Easter Monday 29 Mar a day off)
  o = await open(b, { lessons: [{ day: 'Monday', time: '16:00' }], now: '2027-03-21T01:00:00Z' });
  ok(JSON.stringify(await dates(o.p)) === JSON.stringify(['Mon 22 Mar', 'Mon 5 Apr', 'Mon 3 May', 'Mon 10 May']), 'April: Easter Monday and the school holidays left out, Anzac Day observed 26 Apr — got ' + JSON.stringify(await dates(o.p)));
  ok(await note(o.p) === 'No lesson: no lesson on Mon 29 Mar.\nHolidays: no lesson from Mon 12 Apr to Mon 19 Apr.\nNo lesson: no lesson on Mon 26 Apr.', 'April note, three runs: ' + JSON.stringify(await note(o.p)));
  await o.ctx.close();
  // two a week across the break: from Mon 4 Jan
  o = await open(b, { lessons: [{ day: 'Monday', time: '16:00' }, { day: 'Thursday', time: '17:30' }], now: '2027-01-04T01:00:00Z' });
  ok(JSON.stringify(await dates(o.p)) === JSON.stringify(['Mon 4 Jan', 'Thu 28 Jan', 'Mon 1 Feb', 'Thu 4 Feb']), 'two a week from 4 Jan: then Term 1 — got ' + JSON.stringify(await dates(o.p)));
  ok(await note(o.p) === 'Christmas break: no lesson from Thu 7 Jan to Mon 25 Jan.', 'two a week: one line for the break — got ' + JSON.stringify(await note(o.p)));
  await o.ctx.close();
  // before phase K: no `off` -> four Wednesdays in a row, no note
  o = await open(b, { off: null });
  ok(JSON.stringify(await dates(o.p)) === JSON.stringify(['Wed 30 Dec', 'Wed 6 Jan', 'Wed 13 Jan', 'Wed 20 Jan']) && await note(o.p) === '', 'no phase K: the next four Wednesdays, no note');
  await o.ctx.close();
  // everything closed in 60 days
  o = await open(b, { off: { terms: [], days: [], closed: [{ from: '2026-12-25', to: '2027-03-31', label: 'Away' }] } });
  ok(await o.p.$$eval('#lessons .les', x => x.length) === 0 && (await o.p.innerText('#lessons')).includes('No lessons in the next 60 days') && (await note(o.p)).startsWith('Away: no lesson from Wed 30 Dec'), 'all closed: says so and names it');
  await o.ctx.close();
  // the server refuses a closed day (an old page, a reload later): its message shows
  o = await open(b, { reqAnswer: { ok: false, reason: 'closed' } });
  await o.p.click('#lessons .les'); await o.p.click('#o-miss'); await o.p.click('#send'); await o.p.waitForTimeout(300);
  ok((await o.p.innerText('#err')).includes('the studio is closed'), 'server reason closed -> its message');
  await o.ctx.close();
  // demo
  o = await open(b, { hash: '#demo' });
  ok((await note(o.p)).startsWith('Christmas break: no lesson') && await o.p.$$eval('#lessons .les', x => x.length) === 4 && o.errs.length === 0, 'demo shows a break and four lessons');
  await o.p.screenshot({ path: `${OUT}/demo-390.png` });
  await o.ctx.close();
  await b.close(); console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
