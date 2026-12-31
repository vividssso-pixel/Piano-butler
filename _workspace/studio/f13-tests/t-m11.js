// Studio M11: three tabs, the Week first, quick edits from a lesson, fewer extras. Made-up students. node t-m11.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-m11.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const n = (p, sel) => p.locator(sel).count();
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  d.lesson_logs = [{ id: 'g1', user_id: 'u1', student_id: 's2', date: '2027-03-01', type: 'regular', repertoire: 'Minuet', extra: '{}' }];   // Mia T already logged today
  const { p, errs } = await open(b, file, { w: W, h: 900, db: d, studio, now: '2027-03-01T18:00:00', dsf: 1 });
  await p.waitForTimeout(900);
  const tabs = await p.$$eval('.pb-tab', x => x.map(e => [e.textContent.trim(), e.getAttribute('aria-selected')]));
  ok(JSON.stringify(tabs.map(t => t[0])) === '["Schedule","Students","Fees"]' && tabs[0][1] === 'true', 'tabs: Schedule (open first) · Students · Fees ' + JSON.stringify(tabs));
  ok(await p.getAttribute('[data-testid=sched-part-week]', 'aria-selected') === 'true' && await n(p, '[data-slot]') > 3, 'the Week shows first (also at ' + W + ')');
  ok(await n(p, '[data-testid=name-chips], .pb-name') === 0, 'no name chips');
  await p.screenshot({ path: `m11-first-${W}.png`, fullPage: false });
  // a lesson on the Week: quick edits (Mia R, Monday 1 Mar 3:30 pm, today)
  await p.locator('[data-slot]:has-text("Mia R")').first().click(); await p.waitForTimeout(400);
  ok(await n(p, '[data-testid=slot-menu]') === 1 && await n(p, '[data-testid=sm-log]') === 1 && await n(p, '[data-testid=sm-nolesson]') === 1 && await n(p, '[data-testid=sm-edit-student]') === 1, 'tap a lesson: Log this lesson, No lesson, Open page, Edit details, Move …');
  await p.screenshot({ path: `m11-menu-${W}.png`, fullPage: false });
  await p.click('[data-testid=sm-log]'); await p.waitForTimeout(500);
  const dv = await p.$$eval('input[type=date]', x => x.map(e => e.value));
  ok(dv.includes('2027-03-01'), 'Log this lesson opens the log with the lesson\'s date ' + JSON.stringify(dv));
  await p.mouse.click(4, 300); await p.waitForTimeout(400);
  if (await n(p, '[data-testid=slot-menu]') === 0) { await p.locator('[data-slot]:has-text("Mia R")').first().click().catch(() => {}); await p.waitForTimeout(300); }
  if (await n(p, '[data-testid=sm-edit-student]')) { await p.click('[data-testid=sm-edit-student]'); await p.waitForTimeout(400); }
  const vals = await p.$$eval('input', x => x.map(e => e.value));
  ok(vals.includes('Mia R'), 'Edit details opens the student form');
  await p.screenshot({ path: `m11-edit-${W}.png`, fullPage: false });
  await p.mouse.click(4, 300); await p.waitForTimeout(400);
  if (await n(p, 'button:has-text("Cancel"):visible')) { await p.locator('button:has-text("Cancel"):visible').first().click(); await p.waitForTimeout(300); }
  await p.click('[data-testid=sched-part-week]'); await p.waitForTimeout(400);
  await p.locator('[data-slot]:has-text("Mia T")').first().click({ timeout: 5000 }); await p.waitForTimeout(400);
  ok(await n(p, '[data-testid=sm-editlog]') === 1 && await n(p, '[data-testid=sm-log]') === 0 && await n(p, '[data-testid=sm-nolesson]') === 0, 'a lesson already logged: "Edit the log for this day", no second log');
  await p.mouse.click(4, 300); await p.waitForTimeout(300);
  // Schedule › Confirm: calendar only
  await p.click('[data-testid=sched-part-confirm]'); await p.waitForTimeout(600);
  ok(await n(p, '[data-testid=cf-view-list]') === 0 && await n(p, '[data-testid=cf-cal]') === 1, 'Confirm: the calendar only, no List');
  // Students: Students / Family links; search only
  await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(500);
  ok(await n(p, '[data-testid=stu-parts]') === 1 && await n(p, 'select:has(option[value="monthcount"])') === 0 && await n(p, 'text=All grades') === 0 && await n(p, 'input[placeholder="Search students…"]') === 1, 'Students: Students / Family links, search only (no sorts, no grade or exam filters)');
  await p.click('[data-testid=stu-part-families]'); await p.waitForTimeout(500);
  ok(await n(p, '[data-testid=families]') === 1 && await n(p, '[data-testid=student-card]') === 0, 'Family links: the families list');
  await p.click('[data-testid=stu-part-list]'); await p.waitForTimeout(400);
  await p.locator('[data-testid=student-card]:has-text("Mia R")').click(); await p.waitForTimeout(700);
  ok(await n(p, '[data-testid=more-statement]') === 1, 'Statement for parents kept, in its own row');
  ok(await n(p, '[data-testid=more-guide]') === 0 && await n(p, '[data-testid=more-passport]') === 0, 'student page: no Teaching guide, no Progress passport');
  // Fees
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(600);
  ok(await n(p, '[data-testid=fees-mode]') === 0 && await n(p, '[data-testid=fees-tab-lessons]') === 0 && await n(p, '[data-testid=fees-tab-month]') === 1 && await n(p, '[data-testid=fees-tab-settings]') === 1, 'Fees: This month · Settings (no By term switch, no Lessons by student)');
  await p.click('[data-testid=fees-tab-settings]'); await p.waitForTimeout(300);
  ok(await n(p, '[data-testid=fees-mode-set] [data-testid=fees-mode-term]') === 1, 'By month / By term kept, inside Settings');
  await p.click('[data-testid=fees-tab-month]'); await p.waitForTimeout(300);
  ok(await n(p, '[data-testid=office-open]') === 0, 'office notes on Fees, without an "Open Fees" button');
  await p.click('button:has-text("Export")'); await p.waitForTimeout(200);
  ok(await n(p, 'text=Download Excel') === 0 && await n(p, 'text=Backup (JSON)') === 1, 'Export: Backup only');
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw <= 0 && errs.length === 0, 'no sideways scroll, no page errors ' + sw + ' ' + errs.slice(0, 2).join('|'));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
