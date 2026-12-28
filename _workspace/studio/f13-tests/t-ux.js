// Usability walk: every tab and part at one width, full-page shots. Made-up students.
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2], W = +(process.argv[3] || 390), OUT = 'ux' + W; fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  const set = (id, avail) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); e.avail = avail; r.extra = JSON.stringify(e); };
  d.student_avail = [{ student_id: 's6', avail: { cells: ['Friday 16:30', 'Friday 17:00', 'Friday 17:30'], pref: [{ day: 'Friday', time: '16:30' }], note: 'After school only', from: '2027-04-27' }, updated_at: '2027-02-25T03:00:00Z' }];
  d.lesson_requests = [{ id: 'q1', teacher_id: 'u1', student_id: 's1', lesson_at: '2027-03-08T05:00:00Z', kind: 'move', hours_before: 100, in_time: true, status: 'new', note: 'Tue after 4', created_at: '2027-03-01T07:00:00Z' }];
  d.time_offers = [{ id: 'o9', student_id: 's2', teacher_id: 'u1', day: 'Thursday', time: '17:00', minutes: 45, from_date: '2027-04-29', status: 'yes', answered_at: '2027-02-28T00:00:00Z', done: false, created_at: '2027-02-27T00:00:00Z' }];
  d.student_links = [{ id: 'l1', student_id: 's1', token: 't'.repeat(40), active: true, display_name: 'Mia' }];
  const { p, errs } = await open(b, file, { w: W, h: 850, db: d, studio, now: '2027-03-01T09:00:00', dsf: 1 });
  await p.waitForTimeout(800);
  const shot = async (n) => { await p.waitForTimeout(500); await p.screenshot({ path: `${OUT}/${n}.png`, fullPage: true }); };
  await shot('1-today');
  await p.click('.pb-tab:has-text("Schedule")'); await shot('2-week');
  await p.click('[data-testid=sched-part-times]'); await shot('3-times');
  await p.click('[data-testid=sched-part-requests]'); await shot('4-requests');
  await p.click('.pb-tab:has-text("Families")'); await shot('5-families');
  await p.click('.pb-tab:has-text("Fees")'); await shot('6-fees');
  await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(400); await p.locator('text=Zoe Sample').first().click(); await shot('7-student');
  console.log('errs', errs.length); await b.close();
})();
