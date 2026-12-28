// Studio M5: a Yes sets the time; a change request opens its week; To do first. Made-up students. node t-m5.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-m5.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const n = (p, sel) => p.locator(sel).count();
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  d.lesson_requests = [{ id: 'q1', teacher_id: 'u1', student_id: 's1', lesson_at: '2027-03-15T04:30:00Z', kind: 'move', hours_before: 100, in_time: true, status: 'new', note: 'Tue after 4', created_at: '2027-03-01T07:00:00Z' }];
  d.time_offers = [
    { id: 'o1', student_id: 's2', teacher_id: 'u1', day: 'Thursday', time: '17:00', minutes: 45, from_date: '2027-04-29', status: 'yes', answered_at: '2027-02-28T00:00:00Z', done: false, created_at: '2027-02-27T00:00:00Z' },
    { id: 'o2', student_id: 's6', teacher_id: 'u1', day: 'Friday', time: '16:30', minutes: 30, from_date: '2027-04-27', status: 'yes', answered_at: '2027-02-28T00:00:00Z', done: false, created_at: '2027-02-27T00:00:00Z' }];
  const { p, errs } = await open(b, file, { w: W, h: 900, db: d, studio, now: '2027-03-01T09:00:00', dsf: 1 });
  await p.waitForTimeout(700);
  const t = await p.locator('[data-testid=today-todo]').boundingBox(), c = await p.locator('text=EVERYONE ELSE, text=Everyone else').first().boundingBox().catch(() => null);
  ok(t && (!c || t.y < c.y), 'Today: To do above the name chips');
  // requests: Move it in the Week opens that week
  await p.click('[data-testid=todo-requests]'); await p.waitForTimeout(600);
  ok((await p.textContent('[data-testid=requests]')).includes('4 days before'), 'request: "4 days before the lesson"');
  await p.click('[data-testid=request-week]'); await p.waitForTimeout(700);
  ok(await p.getAttribute('[data-testid=sched-part-week]', 'aria-selected') === 'true', 'Move it in the Week: Schedule › Week');
  ok(/15 Mar|14 Mar/.test(await p.textContent('body')) && /in 2 weeks|14 Mar to 20 Mar|15 Mar/.test(await p.textContent('body')), 'Week opens at the lesson\'s week (15 Mar)');
  // answers: set the time
  await p.click('[data-testid=sched-part-times]'); await p.waitForTimeout(600);
  const btns = await p.$$eval('[data-testid=offers-inbox-apply]', x => x.map(e => e.textContent));
  ok(btns.some(x => /^Set Thursdays 5 pm from 29 Apr$/.test(x)) && btns.some(x => /^Make Fridays 4:30 pm their lesson time$/.test(x)), 'answers: "Set … from …" (has a time) and "Make … their lesson time" (Waiting): ' + btns.join(' | '));
  await p.click('[data-testid=offers-inbox-row][data-status=yes] >> nth=0 >> [data-testid=offers-inbox-apply]'); await p.waitForTimeout(600);
  await p.click('[data-testid=offers-inbox-apply]'); await p.waitForTimeout(600);
  const ov = await p.evaluate(() => window.__DB.lesson_overrides.filter(o => o.student_id === 's2'));
  ok(ov.length === 1 && ov[0].from_week === '2027-04-26' && ov[0].day === 'Thursday' && ov[0].time === '17:00' && ov[0].week_key === null, 'Mia T: Thursday 5 pm from the week of 26 Apr (a from-this-week move)');
  const zoe = await p.evaluate(() => window.__DB.students.find(x => x.id === 's6'));
  ok(zoe.lesson_day === 'Friday' && zoe.lesson_time === '16:30' && !/"noSlot":true/.test(zoe.extra || ''), 'Zoe (Waiting): Friday 4:30 pm is her lesson time now');
  ok(await n(p, '[data-testid=offers-inbox]') === 0, 'both answers cleared after setting');
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw <= 0 && errs.length === 0, 'no sideways scroll, no page errors ' + errs.slice(0, 2).join('|'));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
