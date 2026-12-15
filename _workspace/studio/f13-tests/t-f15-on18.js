// Studio F15 checks run on the F16 file (only the add-line step uses F16's form) (family invoices) with made-up students. node t-f15.js <file> <width> [shotdir]
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots15/t' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
function data() {
  const d = db();
  const ex = (id, f) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); f(e); r.extra = JSON.stringify(e); };
  // the F14 sample (Mia R $210 in March, Leo $330 with GST added) + a family: Mia R and Leo are "Sample" (Leo's written " sample ")
  ex('s1', e => { e.visit = true; e.visitFee = 20; e.family = 'Sample'; e.payer = 'Dana Sample'; e.mobile = '0400 000 000'; e.email = 'dana@example.com';
    e.sched = { w: { '2027-03-08/1': { visit: 'no' }, '2027-03-15/1': { visitFee: 30 }, '2027-03-22/1': { st: 'cant' } }, add: [{ id: 'm1', kind: 'makeup', date: '2027-03-24', time: '17:00', dur: 30, for: '2027-03-22' }] }; });
  ex('s3', e => { e.visit = true; e.visitFee = 15; e.family = ' sample '; });
  ex('s4', e => { e.family = 'Other'; });   // a family of one: an ordinary card
  return d;
}
(async () => {
  const b = await chromium.launch();
  const { p, errs } = await open(b, file, { db: data(), studio, w: W, h: 900, now: '2027-03-01T09:00:00', dsf: W < 600 ? 2 : 1 });
  const shot = async (n, full) => p.screenshot({ path: `${OUT}/${n}.png`, fullPage: !!full });
  const tab = async (t) => { await p.click(`.pb-tab:has-text("${t}")`); await p.waitForTimeout(500); };
  const extra = (id) => p.evaluate(id => JSON.parse(window.__DB.students.find(r => r.id === id).extra || '{}'), id);
  const invOf = async (id, k) => ((await extra(id)).invoices || {})[k || '2027-03'] || {};

  // 1. sums in the page
  const calc = await p.evaluate(() => { const st = { ...STUDIO_DEFAULT }, list = window.__DB.students.map(rowToStudent);
    const rows = list.map(s => ({ s, c: feeCalcMonth(s, '2027-03', st, {}) })), g = feeFamilies(rows), f = feeFamCalc(g[0]);
    const t = Object.keys(st.terms).sort()[0], trows = list.map(s => ({ s, c: feeCalc(s, t, st, []) })), tf = feeFamCalc(feeFamilies(trows)[0]);
    return { n: g.length, kids: g[0].kids.map(r => r.s.id), name: g[0].name, total: f.total, sub: f.sub, gstAdd: f.gstAdd, first: f.first,
      t: { total: tf.total, kids: trows.filter(r => ['s1', 's3'].includes(r.s.id)).map(r => r.c.total) },
      msg: feeFamMsg('invoice', f, '2027-03', st, '27-03-01'), rem: feeFamMsg('reminder', f, '2027-03', st, '27-03-01'),
      cash: feePayLine({ ...f.who, payBy: 'cash' }, st, 'x'), one: feePayLine({ ...list[0], payBy: 'cash' }, st, 'x') }; });
  console.log(JSON.stringify(calc, null, 1));
  ok(calc.n === 1 && JSON.stringify(calc.kids) === '["s1","s3"]' && calc.name === 'Sample', 'one family "Sample" = Mia R + Leo ("Sample" and " sample " match); Ava\'s family of one is not a family');
  ok(calc.total === 540 && calc.sub === 510 && calc.gstAdd === 30, 'March family: Mia R $210 + Leo $300 + GST $30 = $540 (no sibling discount)');
  ok(calc.t.total === calc.t.kids[0] + calc.t.kids[1], 'Term 1 family total = the two term invoices: ' + calc.t.kids.join(' + ') + ' = ' + calc.t.total);
  ok(/^Hi Dana, here is the piano lesson invoice for Mia and Leo for March 2027\./.test(calc.msg) && /Mia R\n4 lessons x \$40\.00 = \$160\.00\nHome visit: 1 x \$30\.00: \$30\.00\nHome visit: 1 x \$20\.00: \$20\.00/.test(calc.msg)
    && /Leo Sample\n5 lessons x \$45\.00 = \$225\.00\nHome visits: 5 x \$15\.00: \$75\.00\n\+ GST \$30\.00/.test(calc.msg) && /Subtotal \$510\.00 \+ GST \$30\.00 = \$540\.00/.test(calc.msg) && /Due before the first lesson, /.test(calc.msg), 'invoice message: each child\'s lines and the family total');
  ok(/Mia and Leo's piano fees .*\$540\.00/.test(calc.rem), 'reminder names both children and $540');
  ok(/envelope with Mia and Leo's names/.test(calc.cash) && /envelope with Mia's name,/.test(calc.one), 'cash line names both children');

  // 2. the Fees tab, March
  await tab('Fees'); await p.fill('[data-testid=month-pick]', '2027-03'); await p.waitForTimeout(400);
  const fam = p.locator('[data-testid=fee-family]');
  ok(await fam.count() === 1 && /\$540\.00/.test(await fam.locator('[data-testid=fam-total]').textContent()) && /\$540\.00/.test(await fam.locator('[data-testid=fam-sum]').textContent()), 'one family card, $540.00');
  ok(await fam.locator('[data-testid=fam-kid]').count() === 2 && /\$210\.00/.test(await fam.locator('[data-testid=fam-kid][data-student=s1]').textContent()) && /\$330\.00/.test(await fam.locator('[data-testid=fam-kid][data-student=s3]').textContent()), 'a line per child: $210.00, $330.00');
  ok(await p.locator('[data-testid=fee-row][data-student=s1], [data-testid=fee-row][data-student=s3]').count() === 0, 'the two children have no card of their own (until opened)');
  ok(await p.locator('[data-testid=fee-row][data-student=s4]').count() === 1 && await p.locator('[data-testid=fee-row][data-student=s2]').count() === 1, 'Ava (family of one) and Mia T keep their own cards');
  ok(/\+ GST \$30\.00/.test(await fam.locator('[data-testid=fam-gst]').textContent()), 'family GST note');
  const tot = await p.textContent('[data-testid=fees-total]'); console.log('month total', tot);
  await fam.scrollIntoViewIfNeeded(); await shot('01-family-card');
  // the printed invoice
  const [pop] = await Promise.all([p.waitForEvent('popup'), fam.locator('[data-testid=fam-print]').click()]);
  await pop.waitForLoadState(); const inv = await pop.textContent('body');
  ok(/TAX INVOICE/.test(inv) && /Dana Sample/.test(inv) && /for Mia R and Leo Sample/.test(inv) && /Home visits: 5 x \$15\.00Leo Sample/.test(inv) && /Home visit: 1 x \$30\.00Mia R/.test(inv)
    && /Subtotal\$510\.00/.test(inv) && /GST \(10%\)\$30\.00/.test(inv) && /\$540\.00/.test(inv) && /Mia and Leo's names|Reference: /.test(inv), 'printed invoice: both children\'s lines with names, subtotal $510, GST $30, total $540');
  await pop.setViewportSize({ width: W < 600 ? W : 800, height: 900 }); await pop.screenshot({ path: `${OUT}/02-invoice.png`, fullPage: true }); await pop.close();
  let a = await invOf('s1'), c3 = await invOf('s3');
  ok(a.no && a.no === c3.no && !a.sentAt && !c3.sentAt, 'opening the invoice fixes ONE number for both (' + a.no + '), not Sent');
  // Mark sent, Paid (cash), undo
  await fam.locator('[data-testid=fam-mark-sent]').click(); await p.waitForTimeout(400);
  a = await invOf('s1'); c3 = await invOf('s3');
  ok(a.sentAt === '2027-03-01' && c3.sentAt === '2027-03-01' && a.total === 210 && c3.total === 330 && a.no === c3.no, 'Mark sent: both children sent, each with its own total (210, 330), one number');
  ok(/sent 1 Mar/i.test(await fam.locator('[data-testid=fam-status]').textContent()), 'family status Sent: ' + await fam.locator('[data-testid=fam-status]').textContent());
  ok(/Sent, not paid \$540\.00/.test((await p.textContent('[data-testid=fees-totals]')).replace(/\s+/g, ' ')), 'totals: Sent, not paid $540.00');
  await fam.locator('[data-testid=fam-paid-cash]').click(); await p.waitForTimeout(400);
  a = await invOf('s1'); c3 = await invOf('s3');
  ok(a.paidAt && c3.paidAt && a.paidBy === 'cash' && c3.paidBy === 'cash', 'Paid (cash): both children paid by cash');
  ok(/Paid .*cash/.test(await fam.locator('[data-testid=fam-status]').textContent()) && await fam.locator('[data-testid=fam-receipt]').count() === 1, 'family status Paid · cash; Text receipt');
  await fam.scrollIntoViewIfNeeded(); await shot('03-family-paid');
  await fam.locator('[data-testid=fam-unpaid-unsent]').click(); await p.waitForTimeout(400);
  a = await invOf('s1'); c3 = await invOf('s3');
  ok(!a.paidAt && !a.sentAt && !c3.paidAt && !c3.sentAt && /Not sent/.test(await fam.locator('[data-testid=fam-status]').textContent()), 'Undo paid and sent: both back to Not sent');
  // the children's own cards
  await fam.locator('[data-testid=fam-kids-toggle]').click(); await p.waitForTimeout(300);
  const kids = p.locator('[data-testid=fam-kids] [data-testid=fee-row]');
  ok(await kids.count() === 2 && await p.locator('[data-testid=fam-kids] [data-testid=fee-mark-sent], [data-testid=fam-kids] [data-testid=fee-paid]').count() === 0 && await p.locator('[data-testid=fam-kids] [data-testid=fee-in-family]').count() === 2, 'each child\'s card opens without its own send / paid buttons, with the family note');
  // a hand line on Leo's card goes into the family total
  const leo = p.locator('[data-testid=fam-kids] [data-testid=fee-row][data-student=s3]');
  // (F16: the month's line is added with "+ Add an item" on the card, GST ticked as the old lines were)
  await leo.locator('[data-testid=fee-add-item]').click(); await leo.locator('[data-testid=fee-item-label]').fill('Music book'); await leo.locator('[data-testid=fee-item-amount]').fill('10');
  await leo.locator('[data-testid=fee-item-gst]').check(); await leo.locator('[data-testid=fee-item-save]').click(); await p.waitForTimeout(400);
  ok(/\$551\.00/.test(await fam.locator('[data-testid=fam-total]').textContent()), 'Leo + $10 book (+ GST $1) → family $551.00');
  await leo.scrollIntoViewIfNeeded(); await shot('04-children-cards');
  await leo.locator('[data-testid=fee-extra] button:has-text("remove")').click(); await p.waitForTimeout(400);
  ok(/\$540\.00/.test(await fam.locator('[data-testid=fam-total]').textContent()), 'removed → $540.00');
  // By term
  await p.click('[data-testid=fees-mode-term]'); await p.waitForTimeout(400);
  ok(await p.locator('[data-testid=fee-family]').count() === 1 && new RegExp('\\$' + calc.t.total.toFixed(2).replace('.', '\\.')).test(await p.textContent('[data-testid=fee-family] [data-testid=fam-total]')), 'By term: the family card, $' + calc.t.total.toFixed(2));
  await p.click('[data-testid=fees-mode-month]'); await p.waitForTimeout(300);

  // 3. (Studio F18) Link family on Ivy's page: Ivy joins Ava (typed "Other", a family of one) → a second family
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Ivy")').catch(async () => { await p.locator('text=Ivy Sample').first().click(); }); await p.waitForTimeout(400);
  await p.click('[data-testid=fam-link]'); await p.fill('[data-testid=fam-search]', 'ava'); await p.waitForTimeout(200);
  ok(await p.locator('[data-testid=fam-pick]').count() === 1, 'search "ava": one student');
  await p.locator('[data-testid=detail-fees]').scrollIntoViewIfNeeded(); await shot('05-form');
  await p.click('[data-testid=fam-pick]'); await p.waitForTimeout(500);
  const e7 = await extra('s7'), e4 = await extra('s4');
  ok(e7.famId && e7.famId === e4.famId && e4.family === undefined, 'Ivy and Ava share one famId; Ava\'s typed name gone');
  ok(/Ava Sample, Ivy Sample|Ivy Sample, Ava Sample/.test(await p.textContent('[data-testid=fam-members]')), 'Ivy\'s page: "Sample family: …"');
  await tab('Fees'); await p.fill('[data-testid=month-pick]', '2027-03'); await p.waitForTimeout(400);
  ok(await p.locator('[data-testid=fee-family]').count() === 2 && await p.locator('[data-testid=fee-family][data-family^="id:"] [data-testid=fam-kid]').count() === 2, 'a second family: Ava + Ivy (linked)');
  ok((await p.textContent('[data-testid=fees-total]')) === tot, 'Month total unchanged by the families (' + tot + ')');
  // unlink: Ivy out → Ava alone is no family
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Ivy")').catch(async () => { await p.locator('text=Ivy Sample').first().click(); }); await p.waitForTimeout(400);
  await p.click('[data-testid=fam-unlink]'); await p.waitForTimeout(500);
  ok(!(await extra('s7')).famId && !(await extra('s4')).famId, 'Unlink: neither keeps a famId');
  await tab('Fees'); await p.fill('[data-testid=month-pick]', '2027-03'); await p.waitForTimeout(400);
  ok(await p.locator('[data-testid=fee-family]').count() === 1, 'one family again (Mia R + Leo, typed "Sample")');

  const sw = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth); console.log('sideways', sw);
  ok(sw <= 0, 'no sideways scroll');
  ok(errs.length === 0, 'no page errors ' + errs.join(' | '));
  await b.close();
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK');
})();
