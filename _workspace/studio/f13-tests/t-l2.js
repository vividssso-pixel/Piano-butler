// Studio L2: "Offer a new regular time" on the student page, the family's answer on Today, the family's "from when".
// Made-up students only. node t-l2.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-l2.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const n = (p, sel) => p.locator(sel).count();
const noTable = () => { let v; Object.defineProperty(window, 'supabase', { configurable: true, get: () => v, set: (x) => { const c0 = x.createClient;
  v = { ...x, createClient: (...a) => { const c = c0(...a); const f0 = c.from; c.from = (t) => t === 'time_offers' ? { select() { return this; }, eq() { return this; }, in() { return this; }, order() { return this; }, limit() { return this; },
    then(res) { return Promise.resolve({ data: null, error: { message: 'relation "time_offers" does not exist' } }).then(res); } } : f0(t); return c; } }; } }); };
const student = async (p, name) => { await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(500);
  await p.click('button:has-text("All students")').catch(() => {}); await p.waitForTimeout(300);
  await p.locator('text=' + name).first().click(); await p.waitForTimeout(900); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  d.student_avail = [{ student_id: 's1', avail: { cells: ['Tuesday 16:00', 'Tuesday 16:30'], pref: [{ day: 'Tuesday', time: '16:00' }], note: '', from: '2027-04-27' }, updated_at: '2027-02-20T00:00:00Z' }];
  d.time_offers = [{ id: 'o9', student_id: 's2', teacher_id: 'u1', day: 'Thursday', time: '17:00', minutes: 45, from_date: '2027-04-29', status: 'yes', answered_at: '2027-02-28T00:00:00Z', done: false, created_at: '2027-02-27T00:00:00Z' }];
  let { p, errs } = await open(b, file, { w: W, db: d, studio });
  await p.click('.pb-tab:has-text("Schedule")').catch(() => {}); await p.waitForTimeout(500);
  await p.click('[data-testid=sched-part-times]').catch(() => {}); await p.waitForTimeout(700);   // Studio M1
  ok(await n(p, '[data-testid=offers-inbox-row][data-status=yes]') === 1, 'New times: the family\'s Yes is shown');
  ok((await p.textContent('[data-testid=offers-inbox]')).includes('Thursdays 5 pm · 45 min, from 29 Apr'), 'New times: what was offered, from when');
  await p.locator('[data-testid=offers-inbox]').screenshot({ path: `l2-inbox-${W}.png` });
  await p.click('[data-testid=offers-inbox-done]'); await p.waitForTimeout(400);
  ok(await n(p, '[data-testid=offers-inbox]') === 0, 'Done: the answer goes');
  await student(p, 'Mia R');
  ok((await p.textContent('[data-testid=detail-avail-wantfrom]')).includes('27 Apr'), 'student page: "wants it from 27 Apr"');
  await p.click('[data-testid=offer-open]'); await p.waitForTimeout(200);
  ok(await p.inputValue('[data-testid=offer-day]') === 'Tuesday' && await p.inputValue('[data-testid=offer-time]') === '16:00' && await p.inputValue('[data-testid=offer-from]') === '2027-04-27', 'form starts on their 1st choice and their date');
  await p.locator('[data-testid=offer-form]').screenshot({ path: `l2-form-${W}.png` });
  await p.click('[data-testid=offer-send]'); await p.waitForTimeout(500);
  const sent = await p.evaluate(() => window.__DB.time_offers.filter(o => o.student_id === 's1'));
  ok(sent.length === 1 && sent[0].day === 'Tuesday' && sent[0].time === '16:00' && sent[0].from_date === '2027-04-27' && !('status' in sent[0]) && !('teacher_id' in sent[0]), 'insert: day, time, from; status and teacher left to the server');
  await p.evaluate(() => { window.__DB.time_offers.forEach(o => { if (o.student_id === 's1') o.status = 'sent'; }); });
  await student(p, 'Zoe Sample'); await student(p, 'Mia R');
  ok(await n(p, '[data-testid=offer-row][data-status=sent]') === 1, 'the offer shows as waiting for the family');
  await p.locator('[data-testid=offers]').screenshot({ path: `l2-offer-${W}.png` });
  await p.click('[data-testid=offer-withdraw]'); await p.waitForTimeout(500);
  ok(await n(p, '[data-testid=offer-row]') === 0, 'Withdraw: the offer goes');
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw <= 0 && errs.length === 0, 'no sideways scroll, no page errors ' + errs.slice(0, 2).join('|'));
  // without migration L
  ({ p, errs } = await open(b, file, { w: W, db: db(), studio, init: [noTable] }));
  await p.click('.pb-tab:has-text("Schedule")').catch(() => {}); await p.waitForTimeout(400);
  await p.click('[data-testid=sched-part-times]').catch(() => {}); await p.waitForTimeout(600);
  ok(await n(p, '[data-testid=offers-inbox]') === 0, 'no table: no answers box');
  await student(p, 'Mia R');
  ok(await n(p, '[data-testid=offers], [data-testid=offer-open]') === 0 && errs.length === 0, 'no table: no offer button, no errors');
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
