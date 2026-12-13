// Studio F16: a student with two weekly lessons at two rates (made-up): two rows of date chips; leaving a 2nd-slot date off takes it off at the 2nd rate.
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots16/split'; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
(async () => { const d = db(); const r = d.students.find(x => x.id === 's7'); r.lesson_day2 = 'Thursday'; r.lesson_time2 = '16:00'; const e = JSON.parse(r.extra); e.lessonsPerWeek = 2; e.fee2 = 30; r.extra = JSON.stringify(e);
  const b = await chromium.launch(); const { p, errs } = await open(b, file, { db: d, studio, w: W, now: '2027-05-01T09:00:00', dsf: 2 });
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(400); await p.fill('[data-testid=month-pick]', '2027-05'); await p.waitForTimeout(400);
  const card = p.locator('[data-testid=fee-row][data-student=s7]'), tot = async () => (await card.locator('[data-testid=fee-total]').textContent()).trim();
  // May 2027: Fridays 7, 14, 21, 28 ($40), Thursdays 6, 13, 20, 27 ($30) = $280
  ok(await tot() === '$280.00' && await card.locator('[data-testid=fee-dates] > div').count() === 2 && await card.locator('[data-testid=fee-date]').count() === 8, 'two rows of chips (Friday, Thursday), 8 dates, $280.00');
  await card.locator('[data-testid=fee-date][data-date="2027-05-13"]').click(); await p.waitForTimeout(400);
  ok(await tot() === '$250.00' && (await card.locator('[data-testid=fee-lessons2]').inputValue()) === '3', 'Thursday 13 May off → 3 Thursday lessons, $250.00');
  const msg = await p.evaluate(() => { const st = { ...STUDIO_DEFAULT }, s = window.__DB.students.map(rowToStudent).find(x => x.id === 's7'); return feeMsg('invoice', s, feeCalcMonth(s, '2027-05', st, {}), '2027-05', st, 'N', ''); });
  ok(/3 lessons \(Thursday\) x \$30\.00 = \$90\.00\nNot charged: 13 May/.test(msg), 'message: "Not charged: 13 May" under the two lines');
  await card.scrollIntoViewIfNeeded(); await card.screenshot({ path: OUT + '/09-two-rates-' + W + '.png' });
  await card.locator('[data-testid=fee-date][data-date="2027-05-13"]').click(); await p.waitForTimeout(300); ok(await tot() === '$280.00', 'tap again → $280.00');
  ok(errs.length === 0, 'no page errors ' + errs.join(' | ')); await b.close(); console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); })();
