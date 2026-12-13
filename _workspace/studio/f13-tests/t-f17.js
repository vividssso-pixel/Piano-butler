// Studio F17 checks (the month's invoices as one compact table, by lesson day) with made-up students only.
// node t-f17.js <file> <width> [shotdir]   May 2027: five Mondays (3-31), four of every other weekday, all in Term 2.
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'f17.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots17/t' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const M = '2027-05', money = t => +String(t).replace(/[^0-9.\-]/g, '');
function data() {
  const d = db();
  const ex = (id, f) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); f(e); r.extra = JSON.stringify(e); };
  ex('s1', e => { e.family = 'Lee'; e.visit = true; e.visitFee = 20; });                       // Mon $40 + visit $20, family Lee
  ex('s7', e => { e.family = 'lee'; e.payBy = 'cash'; });                                       // Fri $40, family Lee
  ex('s2', e => { e.invoices = { [M]: { no: 'CM-2027-05-001', sentAt: '2027-04-28', total: 300 } }; });   // Mon $60: sent
  ex('s3', e => { e.payBy = 'cash'; e.invoices = { [M]: { no: 'CM-2027-05-002', sentAt: '2027-04-28', paidAt: '2027-04-30', paidBy: 'cash', total: 198 } }; });   // Tue: paid
  const a = d.students.find(x => x.id === 's4'); a.lesson_day2 = 'Saturday'; a.lesson_time2 = '10:00';
  ex('s4', e => { e.lessonsPerWeek = 2; e.fee2 = 50; e.invoices = { [M]: { extras: [{ label: 'Books', unit: 15, qty: 2, amount: 30, gst: true }] } }; });   // Wed $80 + Sat $50, GST incl
  return d;
}
(async () => {
  const b = await chromium.launch();
  const { p, errs } = await open(b, file, { db: data(), studio, w: W, h: 900, now: '2027-05-01T09:00:00', dsf: 2 });
  const shot = async (n, loc) => (loc ? loc.screenshot({ path: `${OUT}/${n}-${W}.png` }) : p.screenshot({ path: `${OUT}/${n}-${W}.png`, fullPage: true }));
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(500);
  await p.fill('[data-testid=month-pick]', M); await p.waitForTimeout(500);
  const T = p.locator('[data-testid=fees-table]');
  ok(await T.count() === 1 && await p.locator('[data-testid=fee-row]').count() === 0, 'By month opens as the table (no cards listed)');
  const groups = await p.$$eval('[data-testid=ft-group]', a => a.map(x => x.getAttribute('data-day')));
  console.log('groups', groups.join(' '));
  ok(JSON.stringify(groups) === JSON.stringify(['Monday', 'Tuesday', 'Wednesday', 'Saturday', 'none']), 'groups in week order, Monday first, no lesson day last (Friday has only Ivy, who is in the Lee family under Monday)');
  const rowsIn = (day) => p.$$eval(`[data-testid=ft-group][data-day=${day}] [data-testid=ft-row]`, a => a.map(x => x.getAttribute('data-key') + (x.getAttribute('data-dup') === '1' ? '*' : '')));
  ok((await rowsIn('Monday')).join() === 'f:lee,s:s2,s:s5', 'Monday: the Lee family (first child Mia R, 15:30), Mia T 16:00, Noah 17:00 (by time)');
  ok((await rowsIn('Wednesday')).join() === 's:s4' && (await rowsIn('Saturday')).join() === 's:s4*', 'Ava (two lessons a week) under Wednesday and again under Saturday, marked as the 2nd');
  ok((await rowsIn('none')).join() === 's:s6', 'Zoe (no lesson day yet) last');
  ok(/also Saturday/.test(await p.textContent('[data-testid=ft-group][data-day=Wednesday] [data-testid=ft-row]')) && /counted under Wednesday/.test(await p.textContent('[data-testid=ft-group][data-day=Saturday] [data-testid=ft-row]')), 'notes: "also Saturday" / "2nd lesson · counted under Wednesday"');
  await shot('01-table');

  // the table's numbers against the cards' (Cards view: the old list)
  const tableTotals = async () => p.$$eval('[data-testid=ft-row][data-dup="0"]', a => Object.fromEntries(a.map(x => [x.getAttribute('data-key'), x.querySelector('[data-testid=ft-total]').textContent.trim()])));
  const subs = async () => p.$$eval('[data-testid=ft-sub-total]', a => a.map(x => x.textContent.trim()));
  const monthTotal = async () => (await p.textContent('[data-testid=fees-total]')).trim();
  const checkSums = async (tag) => {
    const tt = await tableTotals(), ss = await subs(), mt = await monthTotal();
    await p.click('[data-testid=ft-view-cards]'); await p.waitForTimeout(400);
    const cards = await p.$$eval('[data-testid=fee-row]', a => Object.fromEntries(a.map(x => ['s:' + x.getAttribute('data-student'), x.querySelector('[data-testid=fee-total]').textContent.trim()])));
    const fam = await p.$$eval('[data-testid=fee-family]', a => Object.fromEntries(a.map(x => ['f:' + x.getAttribute('data-family'), x.querySelector('[data-testid=fam-total]').textContent.trim()])));
    const want = { ...cards, ...fam }, keys = Object.keys(tt);
    const same = keys.length === Object.keys(want).length && keys.every(k => tt[k] === want[k]);
    ok(same, tag + ': every row\'s total = its card\'s ' + JSON.stringify(tt));
    if (!same) console.log('  cards', JSON.stringify(want));
    const sumSubs = Math.round(ss.reduce((a, x) => a + money(x), 0) * 100) / 100;
    ok(sumSubs === money(mt) && mt === (await monthTotal()), tag + ': day subtotals ' + ss.join(' + ') + ' = ' + sumSubs.toFixed(2) + ' = month total ' + mt);
    await p.click('[data-testid=ft-view-day]'); await p.waitForTimeout(400);
    return tt;
  };
  let tt = await checkSums('first look');
  // hand sums: Lee family = Mia R 5 x $40 + 5 visits x $20 + Ivy 4 x $40 = $460; Mia T 5 x $60 = $300; Leo 4 x $45 + GST = $198; Ava 4 x $80 + 4 x $50 + Books $30 = $550 (GST incl); Noah 5 x $45 = $225
  ok(tt['f:lee'] === '$460.00' && tt['s:s2'] === '$300.00' && tt['s:s3'] === '$198.00' && tt['s:s4'] === '$600.00' && tt['s:s5'] === '$225.00', 'hand sums: Lee $460, Mia T $300, Leo $198, Ava $600 (5 Saturdays), Noah $225');
  const subT = Object.fromEntries(await p.$$eval('[data-testid=ft-sub]', a => a.map(x => [x.getAttribute('data-day'), x.querySelector('[data-testid=ft-sub-total]').textContent.trim()])));
  ok(subT.Monday === '$985.00' && subT.Wednesday === '$600.00' && subT.Saturday === '$0.00' && subT.Tuesday === '$198.00', 'subtotals: Monday $985, Tuesday $198, Wednesday $600, Saturday $0 (Ava counted once, under Wednesday)');
  ok(await monthTotal() === '$1783.00', 'month total $1783.00 on top');
  const st = await p.$$eval('[data-testid=ft-row][data-dup="0"]', a => Object.fromEntries(a.map(x => [x.getAttribute('data-key'), x.querySelector('[data-testid=ft-status]').textContent.trim()])));
  ok(st['s:s2'] === 'Sent' && st['s:s3'] === 'Paid' && st['f:lee'] === 'Not sent', 'status chips: Mia T Sent, Leo Paid, Lee family Not sent');
  const payby = await p.$eval('[data-testid=ft-row][data-key="s:s3"]', x => x.children[4].textContent.trim());
  ok(payby === 'Cash', 'pays by: Leo Cash');

  // filters
  const count = async () => p.locator('[data-testid=ft-row]').count();
  ok(/Not sent\s*4/.test(await p.textContent('[data-testid=ft-filter-not]')) && /Sent, not paid\s*1/.test(await p.textContent('[data-testid=ft-filter-sent]')) && /Paid\s*1/.test(await p.textContent('[data-testid=ft-filter-paid]')), 'filter chips count: Not sent 4, Sent, not paid 1, Paid 1');
  await p.click('[data-testid=ft-filter-paid]'); await p.waitForTimeout(300);
  ok(await count() === 1 && (await p.getAttribute('[data-testid=ft-row]', 'data-key')) === 's:s3', 'Paid: only Leo');
  await p.click('[data-testid=ft-filter-not]'); await p.waitForTimeout(300);
  ok(await count() === 5 && await p.locator('[data-testid=ft-row][data-key="s:s3"]').count() === 0, 'Not sent: 4 invoices (Ava twice, as Wednesday and Saturday), no Leo');
  await shot('04-not-sent');
  await p.click('[data-testid=ft-filter-all]'); await p.waitForTimeout(300);

  // a tap opens the card in place; a date chip there changes the row, the subtotal and the month total together
  const row = p.locator('[data-testid=ft-group][data-day=Monday] [data-testid=ft-row][data-key="s:s2"]');
  await row.click(); await p.waitForTimeout(300);
  const openCard = p.locator('[data-testid=ft-open] [data-testid=fee-row][data-student=s2]');
  ok(await openCard.count() === 1 && await openCard.locator('[data-testid=fee-date]').count() === 5 && await p.locator('[data-testid=ft-open]').count() === 1, 'a tap on Mia T opens her own card (5 date chips) under the row');
  await shot('03-open', p.locator('[data-testid=ft-group][data-day=Monday]'));
  await openCard.locator('[data-testid=fee-date][data-date="2027-05-17"]').click(); await p.waitForTimeout(400);
  ok((await row.locator('[data-testid=ft-total]').textContent()).trim() === '$240.00' && await openCard.count() === 1, '17 May left off in the open card → row $240.00, the card stays open');
  tt = await checkSums('after a date left off');
  await row.click(); await p.waitForTimeout(300);
  await openCard.locator('[data-testid=fee-date][data-date="2027-05-17"]').click(); await p.waitForTimeout(300);
  await row.click(); await p.waitForTimeout(300);
  ok(await p.locator('[data-testid=ft-open]').count() === 0, 'a tap again closes it');
  await row.focus(); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
  ok(await p.locator('[data-testid=ft-open]').count() === 1, 'Enter on a focused row opens it too'); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
  // the family's row opens the family card; Mark sent there changes the chip
  await p.click('[data-testid=ft-row][data-key="f:lee"]'); await p.waitForTimeout(300);
  ok(await p.locator('[data-testid=ft-open] [data-testid=fee-family][data-family=lee]').count() === 1, 'the Lee family row opens the family card');
  await shot('06-family-open', p.locator('[data-testid=ft-group][data-day=Monday]'));
  const fs1 = p.locator('[data-testid=ft-open] [data-testid=fee-family] button:has-text("Mark sent")');
  if (await fs1.count()) { await fs1.first().click(); await p.waitForTimeout(400);
    ok((await p.textContent('[data-testid=ft-row][data-key="f:lee"] [data-testid=ft-status]')).trim() === 'Sent', 'Mark sent on the family card → the row says Sent'); }
  else ok(false, 'family card has a Mark sent button');
  await p.click('[data-testid=ft-row][data-key="f:lee"]'); await p.waitForTimeout(200);
  // a second slot's row opens the same student's card under Saturday
  await p.click('[data-testid=ft-group][data-day=Saturday] [data-testid=ft-row]'); await p.waitForTimeout(300);
  ok(await p.locator('[data-testid=ft-group][data-day=Saturday] [data-testid=ft-open] [data-testid=fee-row][data-student=s4]').count() === 1, 'Ava\'s Saturday row opens her card under Saturday');
  await p.click('[data-testid=ft-group][data-day=Saturday] [data-testid=ft-row]'); await p.waitForTimeout(200);

  // A-Z
  await p.click('[data-testid=ft-view-az]'); await p.waitForTimeout(300);
  const az = await p.$$eval('[data-testid=ft-row]', a => a.map(x => x.getAttribute('data-key'))); console.log('az', az.join());
  ok(az.join() === 's:s4,f:lee,s:s3,s:s2,s:s5,s:s6' && await p.locator('[data-testid=ft-sub]').count() === 0, 'A-Z: Ava, Lee family, Leo, Mia T, Noah, Zoe; each once, no day subtotals');
  await shot('05-a-z');
  // the choice is kept on this device
  await p.reload(); await p.waitForSelector('.pb-tab'); await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(500);
  ok(await p.getAttribute('[data-testid=ft-view-az]', 'aria-selected') === 'true', 'after a reload A-Z is still chosen (this device)');
  await p.click('[data-testid=ft-view-day]'); await p.waitForTimeout(200);
  await p.fill('[data-testid=month-pick]', M); await p.waitForTimeout(400);
  // By term keeps the cards
  await p.click('[data-testid=fees-mode-term]'); await p.waitForTimeout(300);
  ok(await p.locator('[data-testid=fees-table]').count() === 0 && await p.locator('[data-testid=ft-bar]').count() === 0 && await p.locator('[data-testid=fee-row]').count() > 0, 'By term: the cards, as before (no table)');
  await p.click('[data-testid=fees-mode-month]'); await p.waitForTimeout(300);

  // phone width: name, total and status seen; the rest only in the opened row; nothing past the screen's edge
  const vis = await p.$$eval('[data-testid=ft-table] thead th', a => a.map(x => getComputedStyle(x).display !== 'none' ? x.textContent : '').filter(Boolean));
  if (W < 600) ok(vis.join() === 'Student,Total,Status', 'at ' + W + ' px the columns are Student, Total, Status');
  else ok(vis.join() === 'Student,Lessons,Extras,Total,Pays by,Status', 'at ' + W + ' px all six columns');
  const edge = await p.$eval('[data-testid=ft-table]', t => Math.round(t.getBoundingClientRect().right)), vw = await p.evaluate(() => document.documentElement.clientWidth);
  ok(edge <= vw, 'the table ends inside the screen (' + edge + ' ≤ ' + vw + ')');
  const ov = await p.$$eval('[data-testid=ft-row]', a => a.filter(r => [...r.children].some(td => getComputedStyle(td).display !== 'none' && td.scrollWidth > td.clientWidth + 1)).length);
  ok(ov === 0, 'no cell cut off');
  await shot('02-table-top', p.locator('[data-testid=fees-table]'));
  ok(errs.length === 0, 'no page errors ' + errs.join(' | '));
  await b.close(); console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK');
})();
