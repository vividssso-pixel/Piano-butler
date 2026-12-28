// Studio F19 checks (Fees & notices in three parts; Close days; weeks outside every term; Add a term) with made-up students.
// node t-f19.js <file> <width> [shotdir]
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots19/t' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const money = (t) => +String(t).replace(/[^0-9.\-]/g, '');
(async () => {
  const b = await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let allErrs = [];
  // ---------- 1. June 2027 (clock 1 Jun 2027) ----------
  { const { p, errs } = await open(b, file, { db: db(), studio, w: W, h: 900, now: '2027-06-01T09:00:00', dsf: W < 600 ? 2 : 1 }); allErrs = allErrs.concat(errs);
    const shot = async (n, loc, full) => (loc ? loc.screenshot({ path: `${OUT}/${n}.png` }) : p.screenshot({ path: `${OUT}/${n}.png`, fullPage: !!full }));
    const tab = async (t) => { await p.click(`.pb-tab:has-text("${t}")`); await p.waitForTimeout(500); };
    const part = async (k) => { await p.click(`[data-testid=fees-tab-${k}]`); await p.waitForTimeout(300); };
    const week = async (n) => { for (let i = 0; i < Math.abs(n); i++) { await p.click(n > 0 ? '[aria-label="Next week"]' : '[aria-label="Previous week"]'); await p.waitForTimeout(250); } };
    const slot = (k) => p.locator(`[data-slot][data-override-key="${k}"]`);
    const menuOf = async (k) => { const l = slot(k); await l.scrollIntoViewIfNeeded(); await l.click({ position: { x: 20, y: 8 } }); await p.waitForSelector('[data-testid=slot-menu]'); };
    const closeMenu = async () => { await p.keyboard.press('Escape'); await p.waitForTimeout(200); if (await p.locator('[data-testid=slot-menu]').count()) { await p.mouse.click(5, 5); await p.waitForTimeout(200); } };
    const totals = async (m) => { await tab('Fees'); await part('lessons'); await p.fill('[data-testid=month-pick]', m); await p.waitForTimeout(300);
      const all = money(await p.textContent('[data-testid=month-all]'));
      await part('month'); const ft = money(await p.textContent('[data-testid=fees-total]')); return [all, ft]; };
    // (A) the three parts
    await tab('Fees');
    ok(await p.locator('[data-testid=fees-tabs] [role=tab]').count() === 3, 'three buttons in Fees & notices');
    ok((await p.getAttribute('[data-testid=fees-tab-month]', 'aria-selected')) === 'true', '"This month" is the first part shown');
    ok(await p.locator('[data-testid=fees-month-head] [data-testid=month-pick]').count() === 1 && await p.locator('[data-testid=fees-totals]').count() === 1, 'This month: the month box and the month summary');
    ok(await p.locator('[data-testid=fees-table], [data-testid=ft-bar]').count() >= 1, 'This month: the by-day table and its views');
    ok(await p.locator('[data-testid=month-table]').count() === 0 && await p.locator('[data-testid=studio-details]').count() === 0 && await p.locator('[data-testid=notice]').count() === 0, 'This month: no lesson list, no settings');
    const topY = async () => (await p.locator('[data-testid=fees-tabs]').boundingBox()).y;
    await shot('01-fees-this-month', null, false);
    await part('lessons');
    ok(await p.locator('[data-testid=month-table]').count() === 1 && await p.locator('[data-testid=fees-totals]').count() === 0, 'Lessons by student: the per-student list only');
    ok(await p.locator('[data-testid=fees-mode]').count() === 1, 'By month / By term on top in Lessons by student');
    await shot('02-fees-lessons', null, false);
    await part('settings');
    ok(await p.locator('[data-testid=studio-details]').count() === 1 && await p.locator('[data-testid=notice-moved]').count() === 1 && await p.locator('[data-testid=closed-card]').count() === 1, 'Settings: studio details, closed days, the line to Families (M2: the notice moved there)');
    ok(await p.locator('[data-testid=fees-mode]').count() === 1 && await p.locator('[data-testid=month-table]').count() === 0, 'By month / By term on top in Settings; no lesson list');
    ok(await p.locator('[data-testid=add-term]').count() === 1, 'Settings: Add a term row');
    await shot('03-fees-settings', null, true);
    await p.reload(); await p.waitForSelector('.pb-tab'); await tab('Fees');
    ok((await p.getAttribute('[data-testid=fees-tab-settings]', 'aria-selected')) === 'true', 'the last part opened is kept after a reload (Settings)');
    await part('month');
    await p.click('[data-testid=fees-mode-term]'); await p.waitForTimeout(300);
    ok((await p.textContent('[data-testid=fees-tab-month]')).trim() === 'This term' && await p.locator('[data-testid^=term-2027]').count() === 4, 'By term: "This term" with the term buttons');
    await p.click('[data-testid=fees-mode-month]'); await p.waitForTimeout(300);
    // (B) June: a closed range, Lesson anyway, Undo
    const [j0a, j0b] = await totals('2027-06');
    ok(j0a === 1242.5 && j0b === 1242.5, 'June before: $1242.50 (by hand: Mon 7, 21, 28 [14 King\'s Birthday]; 5 Tue, 5 Wed, 4 Fri) [' + j0a + ' / ' + j0b + ']');
    await tab('Schedule');
    await p.click('[data-testid=cd-toggle]'); await p.waitForTimeout(200);
    ok(await p.locator('[data-testid=cd-panel]').count() === 1, 'Close days opens its panel above the Schedule');
    await p.fill('[data-testid=cd-from]', '2027-06-21'); await p.fill('[data-testid=cd-to]', '2027-06-25'); await p.fill('[data-testid=cd-label]', 'Mid-term break');
    ok(/Close 5 days/.test(await p.textContent('[data-testid=cd-save]')), 'the button says "Close 5 days"');
    if (W >= 600) await shot('04-close-days-form', p.locator('[data-testid=cd-panel]'));
    await p.click('[data-testid=cd-save]'); await p.waitForTimeout(400);
    ok(/Closed: Mid-term break/.test(await p.textContent('[data-testid=cd-msg]')) && await p.locator('[data-testid=cd-panel] [data-testid=cr-row]').count() === 1, 'saved; the range is listed with Undo');
    await p.click('[data-testid=cd-close]'); await p.waitForTimeout(200);
    await week(3);   // Mon 21 Jun
    ok(await p.locator('[data-testid=cd-band]').count() === 1 && /Mid-term break/.test(await p.textContent('[data-testid=cd-band]')), 'week of 21 Jun: the "Closed: Mid-term break" band');
    const hol = await p.locator('[data-slot]', { hasText: 'Holiday' }).count();
    ok(hol === 6, 'week of 21 Jun: all 6 lessons greyed "Holiday" (' + hol + ')');
    await menuOf('2027-06-21/s4/1');
    ok(/Closed: Mid-term break: not on the invoice/.test(await p.textContent('[data-testid=slot-menu]')), 'the lesson menu says why: "Closed: Mid-term break: not on the invoice."');
    await p.click('[data-testid=sm-anyway]'); await p.waitForTimeout(400); await closeMenu();
    ok(await p.locator('[data-slot][data-override-key="2027-06-21/s4/1"] ').filter({ hasText: 'Lesson anyway' }).count() === 1, 'Ava\'s Wed 23 Jun: "Lesson anyway"');
    await shot('05-schedule-closed-week', null, false);
    const [j1a, j1b] = await totals('2027-06');
    ok(j1a === 1008 && j1b === 1008, 'June with the break and Ava\'s Lesson anyway: $1008.00 (1242.50 - 314.50 + 80) [' + j1a + ' / ' + j1b + ']');
    await part('settings');
    ok(await p.locator('[data-testid=closed-card] [data-testid=cr-row]').count() === 1 && /Mid-term break/.test(await p.textContent('[data-testid=closed-card]')), 'Settings lists the closed range');
    // a week outside every term: Mon 5 Jul (Term 2 ends Fri 2 Jul, Term 3 starts Tue 20 Jul)
    await tab('Schedule'); await week(5);
    ok(await p.locator('[data-testid=hol-band]').count() === 1 && /This week is outside your terms/.test(await p.textContent('[data-testid=hol-band]')), 'week of 5 Jul: "Holidays: this week is outside your terms"');
    const hol2 = await p.locator('[data-slot]', { hasText: 'Holiday' }).count();
    ok(hol2 === 6, 'week of 5 Jul: all 6 lessons greyed (' + hol2 + ')');
    await menuOf('2027-07-05/s2/1');
    ok(/Outside your terms: not on the invoice/.test(await p.textContent('[data-testid=slot-menu]')), 'menu: "Outside your terms: not on the invoice."');
    await p.click('[data-testid=sm-anyway]'); await p.waitForTimeout(400); await closeMenu();
    ok(await p.locator('[data-slot][data-override-key="2027-07-05/s2/1"] ').filter({ hasText: 'Lesson anyway' }).count() === 1, 'Mia T\'s Mon 5 Jul: "Lesson anyway"');
    await shot('06-schedule-holidays-week', null, false);
    const [k1a, k1b] = await totals('2027-07');
    ok(k1a === 584 && k1b === 584, 'July with Mia T\'s Lesson anyway on 5 Jul: $584.00 ($524 + $60) [' + k1a + ' / ' + k1b + ']');
    // Undo the range from the Schedule's band
    await tab('Schedule'); await week(3);
    await p.click('[data-testid=cd-undo]'); await p.waitForTimeout(400);
    ok(await p.locator('[data-testid=cd-band]').count() === 0 && await p.locator('[data-slot]', { hasText: 'Holiday' }).count() === 0, 'Undo: the band goes, no lesson greyed that week');
    const [j2a, j2b] = await totals('2027-06');
    ok(j2a === 1242.5 && j2b === 1242.5, 'June after Undo: back to $1242.50 [' + j2a + ' / ' + j2b + ']');
    await part('settings'); ok(await p.locator('[data-testid=cr-none]').count() === 1, 'Settings: no closed range left');
    // the Schedule week of 7 Jun 2027 (a normal term week): no band
    await tab('Schedule'); await week(1);
    ok(await p.locator('[data-testid=week-bands]').count() === 0, 'a term week: no band');
    const sw = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); ok(sw <= 0, 'no sideways scroll (' + sw + ')');
  }
  // ---------- 2. Add Term 4, 2026 (clock Tue 15 Dec 2026) ----------
  { const { p, errs } = await open(b, file, { db: db(), studio, w: W, h: 900, now: '2026-12-15T09:00:00', dsf: W < 600 ? 2 : 1 }); allErrs = allErrs.concat(errs);
    const tab = async (t) => { await p.click(`.pb-tab:has-text("${t}")`); await p.waitForTimeout(500); };
    const part = async (k) => { await p.click(`[data-testid=fees-tab-${k}]`); await p.waitForTimeout(300); };
    await tab('Schedule');
    ok(await p.locator('[data-testid=week-bands]').count() === 0 && await p.locator('[data-slot]', { hasText: 'Holiday' }).count() === 0, 'before any 2026 term: this week is not judged (no band, nothing greyed)');
    await tab('Fees'); await part('lessons'); await p.fill('[data-testid=month-pick]', '2026-12'); await p.waitForTimeout(300);
    ok(money(await p.textContent('[data-testid=month-all]')) === 0, 'December 2026 before: $0 (no term)');
    await part('settings');
    await p.selectOption('[data-testid=at-n]', '4'); await p.fill('[data-testid=at-y]', '2026'); await p.fill('[data-testid=at-a]', '2026-10-13'); await p.fill('[data-testid=at-b]', '2026-12-18');
    await p.click('[data-testid=at-add]'); await p.waitForTimeout(200);
    ok(await p.locator('[aria-label="Term 4, 2026 first day"]').count() === 1, 'Term 4, 2026 in the list');
    await p.locator('[data-testid=add-term]').screenshot({ path: `${OUT}/07-add-term.png` });
    await p.click('[data-testid=sd-save]'); await p.waitForTimeout(400);
    ok((await p.evaluate(() => window.__STUDIO.terms['2026-T4'] && window.__STUDIO.terms['2026-T4'].end)) === '2026-12-18', 'saved: Term 4, 2026 ends 18 Dec');
    await part('lessons'); await p.fill('[data-testid=month-pick]', '2026-12'); await p.waitForTimeout(300);
    const dec = money(await p.textContent('[data-testid=month-all]'));
    ok(dec === 798.5, 'December 2026 after: $798.50 (Mon 7, 14; Tue 1, 8, 15; Wed 2, 9, 16; Fri 4, 11, 18) [' + dec + ']');
    await part('month'); await p.click('[data-testid=fees-mode-term]'); await p.waitForTimeout(300);
    ok(await p.locator('[data-testid=term-2026-T4]').count() === 1, 'By term: a Term 4, 2026 button');
    await p.click('[data-testid=fees-mode-month]'); await p.waitForTimeout(200);
    await tab('Schedule');
    ok(await p.locator('[data-testid=week-bands]').count() === 0, 'this week (13-19 Dec, in Term 4): no band');
    await p.click('[aria-label="Next week"]'); await p.waitForTimeout(300);
    ok(await p.locator('[data-testid=hol-band]').count() === 1 && await p.locator('[data-slot]', { hasText: 'Holiday' }).count() === 6, 'next week (20-26 Dec): Holidays band, 6 lessons greyed');
    const sw = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); ok(sw <= 0, 'no sideways scroll (' + sw + ')');
    await p.screenshot({ path: `${OUT}/08-schedule-after-term4.png` });
  }
  ok(!allErrs.length, 'no page errors ' + allErrs.join(' | '));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close(); process.exit(fails.length ? 1 : 0);
})();
