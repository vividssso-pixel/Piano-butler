// Studio M4: the fixes from the usability walk. Made-up students. node t-m4.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-m4.html', W = +(process.argv[3] || 390);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const n = (p, sel) => p.locator(sel).count();
const clip = () => { window.__CLIP = []; Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: (t) => { window.__CLIP.push(t); return Promise.resolve(); } } }); };
const rpc = () => { let v; Object.defineProperty(window, 'supabase', { configurable: true, get: () => v, set: (x) => { const c0 = x.createClient;
  v = { ...x, createClient: (...a) => { const c = c0(...a); c.rpc = () => Promise.resolve({ data: { ok: true }, error: null }); return c; } }; } }); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  d.student_avail = [{ student_id: 's6', avail: { cells: ['Friday 16:30', 'Friday 17:00', 'Friday 17:30'], pref: [{ day: 'Friday', time: '16:30' }], note: '', from: '2027-04-27' }, updated_at: '2027-02-25T03:00:00Z' }];
  d.lesson_requests = [{ id: 'q1', teacher_id: 'u1', student_id: 's1', lesson_at: '2027-03-08T05:00:00Z', kind: 'move', hours_before: 100, in_time: true, status: 'new', note: null, created_at: '2027-03-01T07:00:00Z' }];
  d.student_links = [{ id: 'l6', student_id: 's6', token: 'z'.repeat(40), active: true, display_name: 'Zoe' }];
  const { p, errs } = await open(b, file, { w: W, h: 850, db: d, studio, now: '2027-03-01T09:00:00', dsf: 1, init: [clip, rpc] });
  await p.waitForTimeout(700);
  // 5 Today: To do above the studio office
  const yTodo = await p.locator('[data-testid=today-todo]').boundingBox(), yParts = await p.locator('[data-testid=sched-parts]').boundingBox();
  ok(yTodo && yParts && yTodo.y < yParts.y, 'Schedule: To do above the parts (Studio M11)');
  if (W <= 420) { const a = await p.locator('[data-testid=todo-requests]').boundingBox(), c = (await n(p, '[data-testid=todo-times]')) ? await p.locator('[data-testid=todo-times]').boundingBox() : a; ok(a && c && Math.abs(a.y - c.y) < 4, 'Today: the two To do buttons sit on one line on a phone (M5: the label on its own line above)'); }
  // 7 New times on a phone: the list; tap a time -> Offer
  await p.click('.pb-tab:has-text("Schedule")'); await p.waitForTimeout(400); await p.click('[data-testid=sched-part-times]'); await p.waitForTimeout(600);
  ok((await n(p, '[data-testid=fit-more]')) === 1 && (await n(p, '[data-testid=fit-chip]')) === 1, 'New times: only families with times as chips, the rest behind "+ N without times"');
  ok((await n(p, '[data-testid=times-steps]')) === 1 && !(await p.textContent('[data-testid=fit-panel]')).includes('Choose who to fit in'), 'New times: one line of steps');
  if (W <= 640) {
    ok(await p.isVisible('[data-testid=fit-list]') && !(await p.isVisible('.fit-cal')), 'phone: the day-by-day list, no wide calendar');
    const times = await p.$$eval('[data-testid=fit-list-time]', x => x.map(e => e.textContent));
    ok(times.join('|') === '4:30 PM · 1st|5 PM', 'phone: Zoe on Friday: 4:30 (1st choice) and 5 (45 min fit) (' + times.join('|') + ')');
    await p.click('[data-testid=fit-list-time] >> nth=0'); await p.waitForTimeout(300);
    await p.click('[data-testid=fit-pick-row][data-student=s6] [data-testid=fit-pick-offer]'); await p.waitForTimeout(200);
    await p.click('[data-testid=fit-pick-offer-send]'); await p.waitForTimeout(400);
    const o = await p.evaluate(() => (window.__DB.time_offers || []).filter(x => x.student_id === 's6'));
    ok(o.length === 1 && o[0].day === 'Friday' && o[0].time === '16:30' && o[0].from_date === '2027-04-27', 'phone: Offer from the list (Fri 4:30 pm from 27 Apr)');
    await p.mouse.click(5, 5); await p.waitForTimeout(200);
  } else {
    ok(!(await p.isVisible('[data-testid=fit-list]')) && await p.isVisible('.fit-cal'), 'computer: the calendar, no list');
  }
  // 8 Waiting student: Find a time
  await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(400); await p.locator('text=Zoe Sample').first().click(); await p.waitForTimeout(800);
  ok(await n(p, '[data-testid=detail-log]') === 0 && await n(p, '[data-testid=detail-findtime]') === 1, 'Waiting student: "Find a time" in place of Log lesson');
  // 2 the link box for no time: the times message only
  ok(await n(p, '[data-testid=lesson-link-msg]') === 0 && await n(p, '[data-testid=lesson-link-times]') === 1 && await n(p, '[data-testid=lesson-link-notime]') === 1, 'no time yet: times message only, with the note');
  await p.click('[data-testid=lesson-link-times]'); await p.waitForTimeout(100);
  let c = await p.evaluate(() => window.__CLIP);
  ok(/find a lesson time/.test(c[0]) && /&times\n/.test(c[0]), 'no time yet: the "find a lesson time" message');
  await p.click('[data-testid=detail-findtime]'); await p.waitForTimeout(600);
  ok(await p.getAttribute('[data-testid=sched-part-times]', 'aria-selected') === 'true', 'Find a time opens Schedule › New times');
  // 3 Families
  await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(300); await p.click('[data-testid=stu-part-families]');   // Studio M11: Families is Students › Family links await p.waitForTimeout(700);
  ok(await n(p, '[data-testid=fam-row][data-student=s6] [data-testid=fam-copy-times]') === 1 && await n(p, '[data-testid=fam-row][data-student=s6] [data-testid=fam-copy-msg]') === 0, 'Families: Zoe (no time) has the times message, not the lesson-change one');
  ok(await n(p, '.pb-act.quiet[data-testid^=fam-copy]') === 0, 'Families: copy buttons are buttons (not quiet text)');
  ok(/Make links for 6 without one/.test(await p.textContent('[data-testid=fam-make-all]')), 'Families: make links counts families with no time too');
  // 4 notice line
  ok(!(await p.textContent('[data-testid=families]')).includes('under Contact below'), 'notice: no "Contact below"');
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw <= 0 && errs.length === 0, 'no sideways scroll, no page errors ' + errs.slice(0, 2).join('|'));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
