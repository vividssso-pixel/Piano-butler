// Studio M10: a new regular time is "New time" on its first lesson only; one-week moves stay "Moved". Made-up students.
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-m10.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  d.lesson_overrides = [
    { id: 'v1', user_id: 'u1', student_id: 's2', slot_idx: 1, week_key: null, from_week: '2027-01-25', day: 'Saturday', time: '08:30' },   // first lesson Sat 30 Jan
    { id: 'v2', user_id: 'u1', student_id: 's3', slot_idx: 1, week_key: null, from_week: '2027-01-25', day: 'Tuesday', time: '17:00' },    // Tue 26 Jan is before term: first Tue 2 Feb
    { id: 'v3', user_id: 'u1', student_id: 's5', slot_idx: 1, week_key: '2027-02-01', from_week: null, day: 'Friday', time: '16:00' }];   // one week only
  const st = { ...studio, closed: [{ from: '2027-01-06', to: '2027-01-27', label: 'Christmas break' }] };
  const { p, errs } = await open(b, file, { w: W, h: 900, db: d, studio: st, now: '2027-01-26T09:00:00', dsf: 1 });
  await p.waitForTimeout(700);
  await p.click('.pb-tab:has-text("Schedule")'); await p.waitForTimeout(400);
  await p.click('[data-testid=sched-part-week]').catch(() => {}); await p.waitForTimeout(600);
  const sx = async (name) => p.$$eval('[data-slot]', (x, n) => x.filter(e => e.textContent.includes(n)).map(e => [e.dataset.sx, e.dataset.moved, e.textContent.slice(0, 40)]), name);
  let a = await sx('Mia T'), c3 = await sx('Leo');
  ok(a.length === 1 && a[0][0] === 'newtime' && /New time/.test(a[0][2] + (await p.textContent('body'))), 'week of 25 Jan: Mia T on Saturday shows "New time" ' + JSON.stringify(a));
  ok(c3.length && c3.every(x => x[0] === 'holiday'), 'Leo (Tuesday before the term): a holiday that week ' + JSON.stringify(c3));
  await p.screenshot({ path: `m10-w1-${W}.png`, fullPage: false });
  await p.click('button[aria-label="Next week"]'); await p.waitForTimeout(500);
  a = await sx('Mia T'); c3 = await sx('Leo'); const c5 = await sx('Noah');
  ok(a.length === 1 && a[0][0] === '' && a[0][1] === '0', 'week of 1 Feb: Mia T plain (no colour, not marked moved) ' + JSON.stringify(a));
  ok(c3.length === 1 && c3[0][0] === 'newtime', 'week of 1 Feb: Leo\'s first lesson at the new time is "New time" ' + JSON.stringify(c3));
  ok(c5.length === 1 && c5[0][0] === 'moved' && c5[0][1] === '1', 'a one-week move still says Moved ' + JSON.stringify(c5));
  await p.click('button[aria-label="Next week"]'); await p.waitForTimeout(500);
  c3 = await sx('Leo'); a = await sx('Mia T');
  ok(c3[0] && c3[0][0] === '' && a[0] && a[0][0] === '' && /Sat|8:30/.test(JSON.stringify(a)) === /8:30/.test(a[0][2]), 'week of 8 Feb: both plain at their new times ' + JSON.stringify([a, c3]));
  ok(errs.length === 0, 'no page errors ' + errs.slice(0, 2).join('|'));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
