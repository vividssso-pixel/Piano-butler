// Studio K4: with Practice and drills OFF the student page still gives the family's link (lesson changes + times). Made-up students.
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-k4.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const n = (p, sel) => p.locator(sel).count();
const rpc = () => { let v; Object.defineProperty(window, 'supabase', { configurable: true, get: () => v, set: (x) => { const c0 = x.createClient;
  v = { ...x, createClient: (...a) => { const c = c0(...a); c.rpc = (name) => Promise.resolve(name === 'pb_lesson_info' ? { data: { ok: true }, error: null } : { data: null, error: { message: 'not in the fake' } }); return c; } }; } }); };
const clip = () => { window.__CLIP = []; Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: (t) => { window.__CLIP.push(t); return Promise.resolve(); } } }); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db(); d.lesson_requests = [{ id: 'r1', teacher_id: 'u1', student_id: 's1', lesson_at: '2027-03-08T05:00:00Z', kind: 'move', hours_before: 100, in_time: true, status: 'new', note: 'Tue after 4', created_at: '2027-03-01T07:00:00Z' }, { id: 'r2', teacher_id: 'u1', student_id: 's1', lesson_at: '2027-03-02T05:00:00Z', kind: 'miss', hours_before: 20, in_time: false, status: 'new', note: null, created_at: '2027-03-01T08:00:00Z' }]; d.student_links = [{ id: 'l1', student_id: 's1', token: 'tok1aaaa'.padEnd(40, 'x'), active: true, display_name: 'Mia' }];
  const { p, errs } = await open(b, file, { w: W, db: d, studio: { ...studio, drillsOn: false }, init: [rpc, clip] });
  const student = async (name) => { await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(500);
    await p.click('button:has-text("All students")').catch(() => {}); await p.waitForTimeout(300);
    await p.locator('text=' + name).first().click(); await p.waitForTimeout(900); };
  await p.click('.pb-tab:has-text("Schedule")').catch(() => {}); await p.waitForTimeout(500);
  await p.click('[data-testid=sched-part-requests]').catch(() => {}); await p.waitForTimeout(700);   // Studio M1: requests live in Schedule › Requests
  const tg = await p.$$eval('[data-testid=request-tag]', x => x.map(e => e.textContent)); ok(tg.includes('In time') && tg.includes('Under 2 days'), 'Requests: In time / Under 2 days (' + tg.join(',') + ')');
  ok((await p.textContent('[data-testid=requests]')).includes('offer another time (their times are in the note)'), 'Requests: in-time change says offer another time');
  await p.locator('[data-testid=requests]').screenshot({ path: `l1-inbox-${W}.png` });
  await student('Mia R');
  ok(await n(p, 'text=Link for parents') === 1, 'Mia: "Link for parents" on the student page with drills off');
  ok(await n(p, '[data-testid=lesson-link-copy]') === 1 && await n(p, '[data-testid=lesson-link-msg]') === 1 && await n(p, '[data-testid=lesson-link-times]') === 1, 'Mia: Copy link, Copy message, Copy times message');
  ok(await n(p, '#student-link-url') === 0 && await n(p, 'text=Trying it yourself') === 0, 'Mia: no drills link, no drills tips');
  await p.click('[data-testid=lesson-link-msg]'); await p.click('[data-testid=lesson-link-times]'); await p.waitForTimeout(200);
  const c = await p.evaluate(() => window.__CLIP);
  ok(c[0] && c[0].includes('lesson.html#k=tok1aaaa') && c[0].includes('2 days (48 hours)'), 'lesson-change message: link + 2 days’ notice (current policy)');
  ok(c[1] && /lesson\.html#k=tok1aaaa[x]+&times\n/.test(c[1]) && c[1].includes('I will confirm a time'), 'times message: link ending &times (opens at Times that suit you)');
  await p.locator('[data-testid=lesson-link]').scrollIntoViewIfNeeded(); await p.locator('section:has-text("Link for parents")').first().screenshot({ path: `k4-mia-${W}.png` });
  const sw1 = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  await student('Zoe Sample');
  ok(await n(p, '[data-testid=link-create]:has-text("Make the link")') === 1, 'Zoe (no link yet): "Make the link"');
  await p.locator('section:has-text("Link for parents")').first().screenshot({ path: `k4-zoe-${W}.png` });
  const sw2 = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw1 <= 0 && sw2 <= 0, 'no sideways scroll (' + sw1 + ', ' + sw2 + ')');
  ok(errs.length === 0, 'no page errors ' + errs.slice(0, 3).join(' | '));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
