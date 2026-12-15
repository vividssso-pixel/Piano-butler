// Studio F14 checks (home visits) with made-up students. node t-f14.js <file> <width> [shotdir]
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots14/t' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
function data() {
  const d = db();
  const ex = (id, f) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); f(e); r.extra = JSON.stringify(e); };
  // Mia R (s1, $40, Mondays 1, 8, 15, 22 Mar; 29 Mar is Easter): home visits $20; 8 Mar at the studio, 15 Mar $30, 22 Mar can't come
  ex('s1', e => { e.visit = true; e.visitFee = 20; e.sched = { w: { '2027-03-08/1': { visit: 'no' }, '2027-03-15/1': { visitFee: 30 }, '2027-03-22/1': { st: 'cant' } },
    add: [{ id: 'm1', kind: 'makeup', date: '2027-03-24', time: '17:00', dur: 30, for: '2027-03-22' }] }; });
  // Leo (s3, $45 + GST added, Tuesdays): home visits $15
  ex('s3', e => { e.visit = true; e.visitFee = 15; });
  // Ava (s4, $80, Wednesdays, not a visit student, visit fee $25): one one-off at home on Fri 5 Mar
  ex('s4', e => { e.visitFee = 25; e.sched = { add: [{ id: 'o1', kind: 'oneoff', date: '2027-03-05', time: '10:00', dur: 60, visit: 'yes' }] }; });
  return d;
}
(async () => {
  const b = await chromium.launch();
  const { p, errs } = await open(b, file, { db: data(), studio, w: W, h: 900, now: '2027-03-01T09:00:00', dsf: W < 600 ? 2 : 1 });
  const shot = async (n, full) => p.screenshot({ path: `${OUT}/${n}.png`, fullPage: !!full });
  const tab = async (t) => { await p.click(`.pb-tab:has-text("${t}")`); await p.waitForTimeout(500); };
  const slot = (k) => p.locator(`[data-slot][data-override-key="${k}"]`);
  const extra = (id) => p.evaluate(id => JSON.parse(window.__DB.students.find(r => r.id === id).extra || '{}'), id);

  // 1. sums, computed in the page and checked against hand sums
  const calc = await p.evaluate(() => { const st = { ...STUDIO_DEFAULT }, rows = window.__DB.students.map(rowToStudent), o = {};
    rows.forEach(s => { const c = feeCalcMonth(s, '2027-03', st, {}); o[s.id] = { lessons: c.lessons, sub: c.sub, gst: c.gst, total: c.total, x: c.extras.map(e => [e.label, e.amount]) }; });
    const t = Object.keys(st.terms).sort()[0]; o.term = { key: t, s1: feeCalc(rows.find(s => s.id === 's1'), t, st, []).extras.map(e => [e.label, e.amount]), dates: feeLessonDates(rows.find(s => s.id === 's1'), st.terms[t], st.holidays) };
    o.msg = feeMsg('invoice', rows.find(s => s.id === 's1'), feeCalcMonth(rows.find(s => s.id === 's1'), '2027-03', st, {}), '2027-03', st, '27-03-01', '');
    return o; });
  console.log(JSON.stringify(calc.s1), JSON.stringify(calc.s3), JSON.stringify(calc.s4));
  ok(calc.s1.lessons === 4 && JSON.stringify(calc.s1.x) === JSON.stringify([['Home visit: 1 x $30.00', 30], ['Home visit: 1 x $20.00', 20]]) && calc.s1.total === 160 + 50,
    'Mia R March: 4 lessons $160 + visit 1 Mar $20, 15 Mar $30; 8 Mar at the studio; 22 Mar can\'t come: no visit fee; make-up none = $210');
  // Leo: Tuesdays in March 2027 = 2, 9, 16, 23, 30 (5); $45 x 5 = 225 + 5 x 15 = 75 -> 300 + GST 30 = 330
  ok(calc.s3.lessons === 5 && calc.s3.sub === 300 && calc.s3.gst === 30 && calc.s3.total === 330, 'Leo March: 5 x $45 + 5 visits x $15 = $300, + GST $30 = $330 (GST on the visit fee too)');
  // Ava: Wednesdays 3, 10, 17, 24, 31 = 5 x 80 = 400 + one-off 5 Mar (1st rate) 80 = 480 + its visit 25 = 505
  ok(calc.s4.lessons === 6 && calc.s4.total === 505 && JSON.stringify(calc.s4.x) === JSON.stringify([['Home visit: 1 x $25.00', 25]]), 'Ava March: 6 lessons $480 + one one-off home visit $25 = $505; her weekly lessons no visit');
  ok(calc.s2.x.length === 0 && calc.s2.total === 240, 'Mia T (no visits): unchanged $240');
  const tv = calc.term.s1.reduce((a, e) => a + e[1], 0), nDates = calc.term.dates.length;
  console.log('term', calc.term.key, nDates, 'dates', JSON.stringify(calc.term.s1));
  ok(calc.term.dates.includes('2027-03-08') && calc.term.dates.includes('2027-03-15') && calc.term.dates.includes('2027-03-22') && tv === 20 * (nDates - 3) + 30, 'term invoice: visit lines on the term dates (8 Mar and can\'t-come 22 Mar out, 15 Mar $30, the rest $20): ' + tv);
  ok(/Home visit: 1 x \$30\.00: \$30\.00/.test(calc.msg) && /Home visit: 1 x \$20\.00: \$20\.00/.test(calc.msg) && /Total \$210\.00/.test(calc.msg), 'invoice message: the visit lines and Total $210');

  // 2. By month + the fee card
  await tab('Fees'); await p.fill('[data-testid=month-pick]', '2027-03'); await p.waitForTimeout(400);
  const r1 = await p.textContent('[data-testid=month-row][data-student=s1]');
  ok(/2 home visits \$50\.00/.test(r1) && /\$210\.00/.test(r1), 'By month, Mia R: "2 home visits $50.00", $210.00: ' + r1);
  ok(!/home visit/.test(await p.textContent('[data-testid=month-row][data-student=s2]')), 'By month, Mia T: no visit words');
  const all = await p.textContent('[data-testid=month-all]'); console.log('All', all);
  await p.locator('[data-testid=month-row][data-student=s1]').scrollIntoViewIfNeeded(); await shot('01-by-month');
  const card = p.locator('[data-testid=fee-row][data-student=s1]');
  if (await card.count()) {
    ok(await card.locator('[data-testid=fee-visit]').count() === 2 && /\$210\.00/.test(await card.locator('[data-testid=fee-total]').textContent()), 'fee card: two visit lines, total $210.00');
    ok(await card.locator('[data-testid=fee-visit] button').count() === 0, 'fee card: the visit lines have no remove');
    await card.scrollIntoViewIfNeeded(); await shot('02-fee-card');
    // her own extra line still adds and removes, visits kept
    await card.locator('[data-testid=fee-contact-toggle]').click(); await p.waitForTimeout(200); const add = card.locator('[data-testid=fee-extra-form]'); if (await add.count()) {
      await card.locator('input[name=label]').fill('Music book'); await card.locator('input[name=amount]').fill('12'); await add.locator('button').first().click(); await p.waitForTimeout(400);
      ok(/\$222\.00/.test(await card.locator('[data-testid=fee-total]').textContent()), 'her own line + $12 → $222.00');
      await card.locator('[data-testid=fee-extra] button:has-text("remove")').click(); await p.waitForTimeout(400);
      const e1 = await extra('s1'); ok(/\$210\.00/.test(await card.locator('[data-testid=fee-total]').textContent()) && ((e1.invoices || {})['2027-03'] || {}).extras.length === 0, 'remove takes off her line only → $210.00');
    } else console.log('(no add-line form visible; skipped)');
    // the printed invoice
    const [pop] = await Promise.all([p.waitForEvent('popup'), card.locator('[data-testid=fee-print]').click()]);
    await pop.waitForLoadState(); const inv = await pop.textContent('body');
    ok(/Home visit: 1 x \$20\.00/.test(inv) && /\$210\.00/.test(inv), 'printed invoice: visit lines and $210.00');
    await pop.setViewportSize({ width: 800, height: 900 }); await pop.screenshot({ path: `${OUT}/03-invoice.png`, fullPage: true }); await pop.close();
  } else ok(false, 'fee card for s1 not found');

  // 3. Schedule: the house on Mia R's Monday and Leo's Tuesday, not on Mia T
  await tab('Schedule');
  ok(await slot('2027-03-01/s1/1').locator('[data-testid=slot-visit]').count() === 1 && await slot('2027-03-01/s3/1').locator('[data-testid=slot-visit]').count() === 1, 'Schedule: a house on Mia R and Leo');
  ok(await slot('2027-03-01/s2/1').locator('[data-testid=slot-visit]').count() === 0, 'Schedule: no house on Mia T');
  await slot('2027-03-01/s1/1').scrollIntoViewIfNeeded(); await shot('04-schedule');
  // the menu: at the studio this week, then back
  await slot('2027-03-01/s1/1').click({ position: { x: 20, y: 8 } }); await p.waitForSelector('[data-testid=slot-menu]');
  ok(await p.locator('[data-testid=slot-menu] [data-testid=sx-visit]').count() === 1, 'menu: Home visit tag'); await shot('05-menu');
  await p.click('[data-testid=sm-visit-off]'); await p.waitForTimeout(400);
  let e = await extra('s1'); ok(e.sched.w['2027-03-01/1'] && e.sched.w['2027-03-01/1'].visit === 'no', 'At the studio this week → sched.w visit "no"');
  ok(await slot('2027-03-01/s1/1').locator('[data-testid=slot-visit]').count() === 0, 'house gone that week');
  await slot('2027-03-01/s1/1').click({ position: { x: 20, y: 8 } }); await p.waitForSelector('[data-testid=slot-menu]');
  await p.click('[data-testid=sm-visit-on]'); await p.waitForTimeout(400);
  e = await extra('s1'); ok(!e.sched.w['2027-03-01/1'], 'Home visit this week again → back to her usual (nothing stored)');
  // the can't-come week (22 Mar): no house, no visit buttons
  await p.click('[aria-label="Next week"]'); await p.waitForTimeout(250); await p.click('[aria-label="Next week"]'); await p.waitForTimeout(250); await p.click('[aria-label="Next week"]'); await p.waitForTimeout(300);
  ok(await slot('2027-03-22/s1/1').locator('[data-testid=slot-visit]').count() === 0, 'can\'t-come week 22 Mar: no house');
  await slot('2027-03-22/s1/1').click({ position: { x: 20, y: 8 } }); await p.waitForSelector('[data-testid=slot-menu]');
  ok(await p.locator('[data-testid=sm-visit-on], [data-testid=sm-visit-off], [data-testid=slot-menu] [data-testid=sx-visit]').count() === 0, 'can\'t-come week: no visit tag or buttons in the menu');
  await shot('05b-menu-cant'); await p.click('[data-testid=slot-menu-backdrop]'); await p.waitForTimeout(200);
  for (let i = 0; i < 3; i++) { await p.click('[aria-label="Previous week"]'); await p.waitForTimeout(250); }
  // a fee for this lesson
  await slot('2027-03-01/s1/1').click({ position: { x: 20, y: 8 } }); await p.waitForSelector('[data-testid=slot-menu]');
  await p.click('[data-testid=sm-visitfee]'); await p.fill('[data-testid=sm-f-visitfee]', '25'); await p.click('[data-testid=sm-form-save]'); await p.waitForTimeout(400);
  e = await extra('s1'); ok(e.sched.w['2027-03-01/1'] && e.sched.w['2027-03-01/1'].visitFee === 25 && !e.sched.w['2027-03-01/1'].visit, 'Visit fee for this lesson: 25 stored for that week');
  // Mia T: a home visit this week only (she has no visit fee: the line tells where to set it)
  await slot('2027-03-01/s2/1').click({ position: { x: 20, y: 8 } }); await p.waitForSelector('[data-testid=slot-menu]');
  ok(/Set the visit fee/.test(await p.textContent('[data-testid=sm-visit-on]')), 'Mia T: "Home visit this week" says to set the fee');
  await p.click('[data-testid=sm-visit-on]'); await p.waitForTimeout(300);
  e = await extra('s2'); ok(e.sched.w['2027-03-01/1'].visit === 'yes', 'Mia T this week: visit "yes"');
  // the one-off at home (Ava, Fri 5 Mar)
  const oo = p.locator('[data-slot][data-kind=oneoff]');
  ok(await oo.locator('[data-testid=slot-visit]').count() === 1, 'Ava\'s one-off: a house');

  // 4. sums after the menu changes: Mia R 1 Mar now $25 -> 160 + 25 + 30 + 20 = 235; Mia T 1 Mar visit with fee 0 -> unchanged 240
  await tab('Fees'); await p.fill('[data-testid=month-pick]', '2027-03'); await p.waitForTimeout(400);
  ok(/\$215\.00/.test(await p.textContent('[data-testid=month-row][data-student=s1]')), 'By month after: Mia R $215.00');
  ok(/\$240\.00/.test(await p.textContent('[data-testid=month-row][data-student=s2]')) && !/home visit/.test(await p.textContent('[data-testid=month-row][data-student=s2]')), 'Mia T: a visit with no fee adds nothing');

  // 5. Today (Mon 1 Mar): the tag on Mia R's row
  await tab('Today');
  const t1 = p.locator('[data-lesson-row]:has-text("Mia R")');
  ok(await t1.locator('[data-testid=sx-visit]').count() === 1 && await p.locator('[data-lesson-row]:has-text("Noah") [data-testid=sx-visit]').count() === 0, 'Today: Home visit tag on Mia R, none on Noah');
  await t1.scrollIntoViewIfNeeded(); await shot('06-today');

  // 6. (Studio F18) the student's page: Ivy gets a "Home visit" extra charge, every lesson, $18, the house ticked
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Ivy")').catch(async () => { await p.locator('text=Ivy Sample').first().click(); }); await p.waitForTimeout(400);
  await p.click('[data-testid=chg-open]'); await p.click('[data-testid=chg-add]');
  await p.fill('[data-testid=chg-name]', 'Home visit'); await p.fill('[data-testid=chg-amount]', '18'); await p.check('[data-testid=chg-visit]'); await p.check('[data-testid=chg-gst]');
  await p.locator('[data-testid=detail-fees]').scrollIntoViewIfNeeded(); await shot('07-form');
  await p.click('[data-testid=chg-save]'); await p.waitForTimeout(500);
  e = await extra('s7'); ok(e.visit === true && e.visitFee === 18 && e.charges.length === 1 && e.charges[0].every === 'lesson', 'Ivy: a Home visit charge, visit true, visitFee 18 in extra');
  ok(/Home visit · \$18\.00/.test(await p.textContent('[data-testid=detail-when]')), 'Ivy\'s page: "Home visit · $18.00"');
  await shot('08-student-page');
  await p.click('[data-testid=chg-open]'); await p.click('[data-testid=chg-remove]'); await p.click('[data-testid=chg-save]'); await p.waitForTimeout(500);
  e = await extra('s7'); ok(!e.visit && e.charges.length === 0, 'Ivy: charge removed → no visit (fee kept for later: ' + e.visitFee + ')');

  const sw = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth); console.log('sideways', sw);
  ok(sw <= 0, 'no sideways scroll');
  ok(errs.length === 0, 'no page errors ' + errs.join(' | '));
  await b.close();
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK');
})();
