// Studio M1: Schedule in Week / New times / Requests; Today to-do line; Offer from a tapped time. Made-up students. (computer widths: at 640 px and under the New times calendar is replaced by the list, see t-m4)
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots13/d' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
function data(withTable) {
  const d = db();
  const set = (id, avail) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); e.avail = avail; r.extra = JSON.stringify(e); };
  set('s6', { cells: ['Tuesday 16:00', 'Tuesday 16:30'], pref: [], note: 'teacher note', at: '2027-02-20' });               // hers, older
  set('s5', { cells: ['Monday 17:00', 'Monday 17:30'], pref: [], note: '', at: '2027-02-28T09:00:00.000Z' });             // hers, newer
  if (withTable) d.student_avail = [
    { student_id: 's6', avail: { cells: ['Friday 16:30', 'Friday 17:00', 'Friday 17:30'], pref: [{ day: 'Friday', time: '16:30' }], note: 'After school only' }, updated_at: '2027-02-25T03:00:00.123+00:00' },
    { student_id: 's5', avail: { cells: ['Saturday 10:00'], pref: [], note: '' }, updated_at: '2027-02-25T03:00:00+00:00' },
    { student_id: 's7', avail: { cells: ['Thursday 18:00'], pref: [], note: '' }, updated_at: '2027-02-26T01:00:00+00:00' },   // Ivy: never marked by her
    { student_id: 'zz', avail: { cells: ['Monday 07:00'], pref: [], note: '' }, updated_at: '2027-02-26T01:00:00+00:00' },     // not on her list
  ];
  return d;
}
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = data(true);
  d.student_avail[0].avail.from = '2027-04-27';
  d.lesson_requests = [{ id: 'q1', teacher_id: 'u1', student_id: 's1', lesson_at: '2027-03-08T05:00:00Z', kind: 'move', hours_before: 100, in_time: true, status: 'new', note: 'Tue after 4', created_at: '2027-03-01T07:00:00Z' }];
  d.time_offers = [{ id: 'o9', student_id: 's2', teacher_id: 'u1', day: 'Thursday', time: '17:00', minutes: 45, from_date: '2027-04-29', status: 'yes', answered_at: '2027-02-28T00:00:00Z', done: false, created_at: '2027-02-27T00:00:00Z' }];
  const { p, errs } = await open(b, file, { db: d, studio, w: W, h: 900, now: '2027-03-01T09:00:00', dsf: 1 });
  await p.waitForTimeout(600);
  ok(await p.locator('[data-testid=today-todo]').count() === 1, 'Today: a To do line');
  ok(/1\s*change request/.test(await p.textContent('[data-testid=todo-requests]')) && /1\s*time answer/.test(await p.textContent('[data-testid=todo-times]')), 'To do: 1 request, 1 answer');
  ok(await p.locator('[data-testid=requests]').count() === 0 && await p.locator('[data-testid=offers-inbox]').count() === 0, 'Today: the long lists are not here any more');
  await p.locator('[data-testid=today-todo]').screenshot({ path: `${OUT}/m1-todo.png` });
  await p.click('[data-testid=todo-requests]'); await p.waitForTimeout(600);
  ok(await p.getAttribute('[data-testid=sched-part-requests]', 'aria-selected') === 'true' && await p.locator('[data-testid=requests]').count() === 1, 'To do → Schedule › Requests, the request list');
  ok(await p.locator('[data-testid=week-scroll]').count() === 0, 'Requests: no calendar under it');
  ok((await p.textContent('[data-testid=sched-count-requests]')) === '1' && (await p.textContent('[data-testid=sched-count-times]')) === '1', 'badges on Requests and New times');
  await p.locator('[data-testid=sched-parts]').screenshot({ path: `${OUT}/m1-parts.png` });
  await p.click('[data-testid=sched-part-week]'); await p.waitForTimeout(500);
  ok(await p.locator('[data-testid=week-scroll]').count() === 1 && await p.locator('[data-testid=fit-panel]').count() === 0 && await p.isVisible('[data-testid=cd-toggle]'), 'Week: the calendar, Close days, no fitting panel');
  await p.click('[data-testid=sched-part-times]'); await p.waitForTimeout(600);
  ok(await p.locator('[data-testid=fit-panel]').count() === 1 && await p.locator('[data-testid=offers-inbox]').count() === 1 && await p.isVisible('[data-testid=times-steps]'), 'New times: steps, answers, families, calendar with their times');
  ok(await p.getAttribute('[data-testid=fit-chip][data-student=s6]', 'aria-pressed') === 'true', 'New times: a family who sent times is chosen already');
  ok(/from 27 Apr/.test(await p.textContent('[data-testid=fit-row][data-student=s6]')), 'the family\'s "from" date beside their times');
  await p.screenshot({ path: `${OUT}/m1-times.png` });
  // tap Friday 4:30 pm (Zoe can come) → Offer
  const col = p.locator('[data-day-col=Friday]'); await col.scrollIntoViewIfNeeded();
  await p.evaluate(() => { const box = document.querySelector('[data-testid=week-scroll]'), c = document.querySelector('[data-day-col=Friday]'); if (box) box.scrollLeft += c.getBoundingClientRect().left - box.getBoundingClientRect().left - 40; });
  const cb = await col.boundingBox(), eb = await p.locator('[data-day-col=Friday] [data-fit-seg=s6]').first().boundingBox();
  await p.mouse.click(cb.x + 8, eb.y + 6); await p.waitForTimeout(300);
  await p.click('[data-testid=fit-pick-row][data-student=s6] [data-testid=fit-pick-offer]'); await p.waitForTimeout(200);
  ok(await p.inputValue('[data-testid=fit-pick-offer-from]') === '2027-04-27', 'Offer: starts on the family\'s date');
  await p.locator('[data-testid=fit-pick]').screenshot({ path: `${OUT}/m1-offer.png` });
  await p.click('[data-testid=fit-pick-offer-send]'); await p.waitForTimeout(400);
  const o = await p.evaluate(() => window.__DB.time_offers.filter(x => x.student_id === 's6'));
  ok(o.length === 1 && o[0].day === 'Friday' && o[0].time === '16:30' && o[0].from_date === '2027-04-27', 'Offer sent: Friday 4:30 pm from 27 Apr');
  ok(/^Offered\./.test(await p.textContent('[data-testid=fit-pick-msg]')), 'the popover says Offered');
  // answers: Done takes the badge away
  await p.keyboard.press('Escape'); await p.mouse.click(5, 5); await p.waitForTimeout(200);
  await p.click('[data-testid=offers-inbox-done]'); await p.waitForTimeout(600);
  ok(await p.locator('[data-testid=sched-count-times]').count() === 0, 'Done: the New times badge goes');
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw <= 0 && errs.length === 0, 'no sideways scroll, no page errors ' + errs.slice(0, 2).join('|'));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
