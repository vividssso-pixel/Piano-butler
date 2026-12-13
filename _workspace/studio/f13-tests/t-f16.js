// Studio F16 checks (extra items and dates left off a MONTH invoice) with made-up students only. node t-f16.js <file> <width> [shotdir]
// May 2027 has five Mondays (3, 10, 17, 24, 31), all inside Term 2, no holiday; four Tuesdays, Wednesdays and Fridays.
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots16/t' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const M = '2027-05';
function data() {
  const d = db();
  const ex = (id, f) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); f(e); r.extra = JSON.stringify(e); };
  ex('s2', e => { e.payer = 'Pat Sample'; e.mobile = '0400 000 001'; e.email = 'pat@example.com'; });                    // Mon $60, no GST
  ex('s4', e => { e.gstMode = 'incl'; });                                                                            // Wed $80, GST included
  ex('s1', e => { e.family = 'Lee'; e.visit = true; e.visitFee = 20; e.payer = 'Sam Lee'; e.mobile = '0400 000 002'; }); // Mon $40 + visit $20
  ex('s7', e => { e.family = 'lee'; });                                                                              // Fri $40
  return d;
}
(async () => {
  const b = await chromium.launch();
  const { p, errs } = await open(b, file, { db: data(), studio, w: W, h: 900, now: '2027-05-01T09:00:00', dsf: 2 });
  const shot = async (n, loc) => (loc ? loc.screenshot({ path: `${OUT}/${n}.png` }) : p.screenshot({ path: `${OUT}/${n}.png` }));
  const extra = (id) => p.evaluate(id => JSON.parse(window.__DB.students.find(r => r.id === id).extra || '{}'), id);
  const invOf = async (id) => ((await extra(id)).invoices || {})[M] || {};
  const calc = (id) => p.evaluate(([id, M]) => { const st = { ...STUDIO_DEFAULT, ...window.__STUDIO }, s = window.__DB.students.map(rowToStudent).find(x => x.id === id), c = feeCalcMonth(s, M, st, {});
    return { lessons: c.lessons, sub: c.sub, gst: c.gst, total: c.total, mode: c.gstMode, off: c.off, x: c.extras.map(e => [e.label, e.amount]), msg: feeMsg('invoice', s, c, M, st, 'N1', '') }; }, [id, M]);
  const total = (card) => card.locator('[data-testid=fee-total]').textContent();
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(500);
  await p.fill('[data-testid=month-pick]', M); await p.waitForTimeout(500);
  const fmt = await p.evaluate(() => fmtShort('2027-05-17')); console.log('fmtShort', fmt);

  // 1. a five-week month: Mia T, Monday $60, no GST
  const mt = p.locator('[data-testid=fee-row][data-student=s2]');
  let c = await calc('s2');
  ok(c.lessons === 5 && c.total === 300 && await mt.locator('[data-testid=fee-date]').count() === 5, 'Mia T May: 5 Mondays x $60 = $300, five date chips');
  ok(/\$300\.00/.test(await total(mt)), 'card shows $300.00');
  const sched0 = JSON.stringify((await extra('s2')).sched || null), ov0 = await p.evaluate(() => JSON.stringify(window.__DB.lesson_overrides));
  await mt.locator('[data-testid=fee-date][data-date="2027-05-17"]').click(); await p.waitForTimeout(400);
  c = await calc('s2');
  ok(c.lessons === 4 && c.total === 240 && /\$240\.00/.test(await total(mt)), '17 May left off → 4 lessons, $240.00');
  ok(JSON.stringify((await invOf('s2')).off) === '["2027-05-17"]', 'kept as invoices["2027-05"].off = ["2027-05-17"]');
  ok(await mt.locator('[data-testid=fee-date][data-off="1"]').count() === 1 && /not charged/.test(await mt.locator('[data-testid=fee-date][data-date="2027-05-17"]').textContent()), 'the chip is struck through and says "not charged"');
  ok(JSON.stringify((await extra('s2')).sched || null) === sched0 && await p.evaluate(() => JSON.stringify(window.__DB.lesson_overrides)) === ov0, 'the Schedule is not changed (no override, no can\'t-come)');
  // a book line (2 x $15) and an exam fee ($85)
  const addItem = async (card, label, each, qty, gst, kid) => {
    await card.locator('[data-testid=fee-add-item]').click();
    if (kid) await card.locator('[data-testid=fee-item-kid]').selectOption({ label: kid });
    if (['Travel fee', 'Books', 'Exam fee'].includes(label)) await card.locator(`[data-testid=fee-item-pick]:has-text("${label}")`).click(); else await card.locator('[data-testid=fee-item-label]').fill(label);
    await card.locator('[data-testid=fee-item-amount]').fill(String(each)); if (qty) await card.locator('[data-testid=fee-item-qty]').fill(String(qty));
    if (gst) await card.locator('[data-testid=fee-item-gst]').check();
    await card.locator('[data-testid=fee-item-save]').click(); await p.waitForTimeout(400);
  };
  await mt.locator('[data-testid=fee-add-item]').click(); await mt.locator('[data-testid=fee-item-pick]:has-text("Books")').click(); await mt.locator('[data-testid=fee-item-amount]').fill('15'); await mt.locator('[data-testid=fee-item-qty]').fill('2');
  ok(await mt.locator('[data-testid=fee-item-gst]').count() === 0, 'no GST tick for a student with no GST');
  await mt.scrollIntoViewIfNeeded(); await shot('02-add-item-form', mt);
  await mt.locator('[data-testid=fee-item-save]').click(); await p.waitForTimeout(400);
  await addItem(mt, 'Exam fee', 85);
  c = await calc('s2');
  ok(c.total === 355 && /\$355\.00/.test(await total(mt)), '$240 + Books 2 x $15 + Exam fee $85 = $355.00');
  ok(JSON.stringify(c.x) === '[["Books: 2 x $15.00",30],["Exam fee",85]]', 'lines: "Books: 2 x $15.00" $30, "Exam fee" $85');
  const iv = await invOf('s2'); ok(iv.extras.length === 2 && iv.extras[0].qty === 2 && iv.extras[0].unit === 15 && iv.extras[0].amount === 30 && iv.extras[0].gst === false, 'stored { label, unit 15, qty 2, amount 30, gst false }');
  ok(/4 lessons x \$60\.00 = \$240\.00\nNot charged: 17 May\nBooks: 2 x \$15\.00: \$30\.00\nExam fee: \$85\.00\nTotal \$355\.00/.test(c.msg), 'message: 4 lessons, "Not charged: 17 May", both lines, Total $355.00');
  ok(/1 not charged/.test(await p.textContent('[data-testid=month-row][data-student=s2]')) && /\$355\.00/.test(await p.textContent('[data-testid=month-row][data-student=s2] [data-testid=month-amount]'))
    && (await p.textContent('[data-testid=month-row][data-student=s2] [data-testid=month-lessons]')).trim() === '4', 'By month row: 4 lessons, "1 not charged", $355.00');
  await mt.scrollIntoViewIfNeeded(); await shot('01-card-date-off-and-items', mt);
  let [pop] = await Promise.all([p.waitForEvent('popup'), mt.locator('[data-testid=fee-print]').click()]);
  await pop.waitForLoadState(); let inv = await pop.textContent('body');
  ok(/3 May, 10 May, 24 May, 31 May · not charged: 17 May/.test(inv) && /Books: 2 x \$15\.00\$30\.00/.test(inv) && /Exam fee\$85\.00/.test(inv) && /\$355\.00/.test(inv) && !/TAX INVOICE/.test(inv), 'printed invoice: the four dates, "not charged: 17 May", both lines, $355.00');
  await pop.setViewportSize({ width: W < 600 ? W : 800, height: 900 }); await pop.screenshot({ path: `${OUT}/03-invoice.png`, fullPage: true }); await pop.close();
  // CSV
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('[data-testid=fees-csv]')]);
  const csv = fs.readFileSync(await dl.path(), 'utf8'); const row = csv.split('\r\n').find(l => l.includes('"Mia T"')) || '';
  ok(/"Not charged"$/.test(csv.split('\r\n')[0]) && /"Books: 2 x \$15\.00 30\.00; Exam fee 85\.00"/.test(row) && /"355\.00"/.test(row) && /"2027-05-17"$/.test(row) && /"4"/.test(row), 'CSV: lines, 355.00, 4 lessons, "Not charged" 2027-05-17');
  // undo each
  await mt.locator('[data-testid=fee-date][data-date="2027-05-17"]').click(); await p.waitForTimeout(400);
  ok((await calc('s2')).total === 415 && JSON.stringify((await invOf('s2')).off) === '[]', 'tap 17 May again → charged: $415.00');
  await mt.locator('[data-testid=fee-extra]:has-text("Exam fee") button:has-text("remove")').click(); await p.waitForTimeout(400);
  ok((await calc('s2')).total === 330, 'remove Exam fee → $330.00');
  await mt.locator('[data-testid=fee-extra]:has-text("Books") button:has-text("remove")').click(); await p.waitForTimeout(400);
  c = await calc('s2'); ok(c.total === 300 && (await invOf('s2')).extras.length === 0 && /\$300\.00/.test(await total(mt)), 'remove Books → back to $300.00, no lines kept');
  // a discount
  await addItem(mt, 'Discount', -20); ok((await calc('s2')).total === 280, 'a minus line (Discount -$20) → $280.00');
  await mt.locator('[data-testid=fee-extra]:has-text("Discount") button:has-text("remove")').click(); await p.waitForTimeout(400);

  // 2. GST added: Leo, Tuesday $45 (4 lessons = $180 + GST $18 = $198)
  const leo = p.locator('[data-testid=fee-row][data-student=s3]');
  c = await calc('s3'); ok(c.total === 198 && c.gst === 18, 'Leo May: $180 + GST $18 = $198');
  await addItem(leo, 'Books', 20); c = await calc('s3');
  ok(c.sub === 200 && c.gst === 18 && c.total === 218 && /Books \(no GST\)/.test(JSON.stringify(c.x)), 'Books $20 without the tick: subtotal $200, GST still $18, $218 ("Books (no GST)")');
  await addItem(leo, 'Exam fee', 50, 1, true); c = await calc('s3');
  ok(c.sub === 250 && c.gst === 23 && c.total === 273, 'Exam fee $50 with GST ticked: subtotal $250, GST $23 ($230 x 10%), $273');
  ok(/Subtotal \$250\.00 \+ GST \$23\.00 = \$273\.00/.test(c.msg), 'message: Subtotal $250.00 + GST $23.00 = $273.00');
  await leo.scrollIntoViewIfNeeded(); await shot('04-gst-added', leo);
  [pop] = await Promise.all([p.waitForEvent('popup'), leo.locator('[data-testid=fee-print]').click()]);
  await pop.waitForLoadState(); inv = await pop.textContent('body');
  ok(/TAX INVOICE/.test(inv) && /Books \(no GST\)\$20\.00/.test(inv) && /Subtotal\$250\.00/.test(inv) && /GST \(10%\)\$23\.00/.test(inv) && /\$273\.00/.test(inv), 'tax invoice: "Books (no GST)", subtotal $250, GST $23, $273');
  await pop.close();
  await leo.locator('[data-testid=fee-extra]:has-text("Exam fee") button:has-text("remove")').click(); await p.waitForTimeout(300);
  await leo.locator('[data-testid=fee-extra]:has-text("Books") button:has-text("remove")').click(); await p.waitForTimeout(300);
  ok((await calc('s3')).total === 198, 'both removed → $198 again');

  // 3. GST included: Ava, Wednesday $80 (4 lessons = $320, includes GST $29.09)
  const ava = p.locator('[data-testid=fee-row][data-student=s4]');
  c = await calc('s4'); ok(c.total === 320 && c.gst === 29.09, 'Ava May: $320 includes GST $29.09');
  await addItem(ava, 'Books', 22); c = await calc('s4');
  ok(c.total === 342 && c.gst === 29.09, 'Books $22 without the tick: $342, GST still $29.09');
  await addItem(ava, 'Exam fee', 11, 1, true); c = await calc('s4');
  ok(c.total === 353 && c.gst === 30.09, 'Exam fee $11 with GST ticked: $353, GST $30.09 ($331 / 11)');
  ok(/Total \$353\.00 \(includes GST \$30\.09\)/.test(c.msg), 'message: Total $353.00 (includes GST $30.09)');

  // 4. no GST with a GST-ticked line (stored by hand): nothing taxed
  await p.evaluate(() => { const r = window.__DB.students.find(x => x.id === 's2'); const e = JSON.parse(r.extra); e.invoices = { ...(e.invoices || {}), '2027-05': { extras: [{ label: 'Exam fee', unit: 50, qty: 1, amount: 50, gst: true }] } }; r.extra = JSON.stringify(e); });
  c = await calc('s2'); ok(c.total === 350 && c.gst === 0 && c.mode === 'none', 'no-GST student with a ticked $50 line: $350, GST $0');
  await p.evaluate(() => { const r = window.__DB.students.find(x => x.id === 's2'); const e = JSON.parse(r.extra); delete e.invoices; r.extra = JSON.stringify(e); });

  // 5. a family: Mia R (Mon $40 + home visit $20) and Ivy (Fri $40), "Lee"
  // May: Mia R 5 x ($40 + $20) = $300; Ivy 4 x $40 = $160; family $460
  const fam = p.locator('[data-testid=fee-family]');
  ok(await fam.count() === 1 && /\$460\.00/.test(await fam.locator('[data-testid=fam-total]').textContent()), 'Lee family May: $300 + $160 = $460.00');
  await addItem(fam, 'Books', 12, 1, false, 'Ivy Sample');
  ok(/\$472\.00/.test(await fam.locator('[data-testid=fam-total]').textContent()) && /Books: \$12\.00/.test(await fam.locator('[data-testid=fam-kid][data-student=s7]').textContent())
    && ((await invOf('s7')).extras || []).length === 1 && !((await invOf('s1')).extras || []).length, 'family "+ Add an item" for Ivy: on Ivy\'s line and invoice, family $472.00');
  await fam.locator('[data-testid=fam-kids-toggle]').click(); await p.waitForTimeout(300);
  const miar = p.locator('[data-testid=fam-kids] [data-testid=fee-row][data-student=s1]');
  await miar.locator('[data-testid=fee-date][data-date="2027-05-10"]').click(); await p.waitForTimeout(400);
  ok(/\$412\.00/.test(await fam.locator('[data-testid=fam-total]').textContent()) && /Not charged: 10 May/.test(await fam.locator('[data-testid=fam-kid][data-student=s1]').textContent()), 'Mia R\'s 10 May left off (lesson $40 and its visit $20) → family $412.00, "Not charged: 10 May"');
  const fmsg = await p.evaluate(() => { const st = { ...STUDIO_DEFAULT }, list = window.__DB.students.map(rowToStudent); const rows = list.map(s => ({ s, c: feeCalcMonth(s, '2027-05', st, {}) })); return feeFamMsg('invoice', feeFamCalc(feeFamilies(rows)[0]), '2027-05', st, 'N2'); });
  ok(/Mia R\n4 lessons x \$40\.00 = \$160\.00\nNot charged: 10 May\nHome visits: 4 x \$20\.00: \$80\.00/.test(fmsg) && /Ivy Sample\n4 lessons x \$40\.00 = \$160\.00\nBooks: \$12\.00/.test(fmsg) && /Total \$412\.00/.test(fmsg), 'family message: Mia R 4 lessons, "Not charged: 10 May", 4 visits; Ivy\'s Books $12; Total $412.00');
  await fam.scrollIntoViewIfNeeded(); await shot('05-family-card', fam);
  [pop] = await Promise.all([p.waitForEvent('popup'), fam.locator('[data-testid=fam-print]').click()]);
  await pop.waitForLoadState(); inv = await pop.textContent('body');
  ok(/not charged: 10 May/.test(inv) && /Books\s*Ivy Sample\$12\.00/.test(inv.replace(/<[^>]+>/g, '')) && /\$412\.00/.test(inv), 'family invoice: "not charged: 10 May", Ivy\'s Books $12.00, $412.00');
  await pop.setViewportSize({ width: W < 600 ? W : 800, height: 900 }); await pop.screenshot({ path: `${OUT}/06-family-invoice.png`, fullPage: true }); await pop.close();
  await miar.scrollIntoViewIfNeeded(); await shot('07-child-card-date-off', miar);
  // undo
  await miar.locator('[data-testid=fee-date][data-date="2027-05-10"]').click(); await p.waitForTimeout(300);
  await p.locator('[data-testid=fam-kids] [data-testid=fee-row][data-student=s7] [data-testid=fee-extra] button:has-text("remove")').click(); await p.waitForTimeout(400);
  ok(/\$460\.00/.test(await fam.locator('[data-testid=fam-total]').textContent()), 'undo both → family $460.00');

  // 6. By term untouched: the old extra-line form is still in Contact, no chips, no "+ Add an item"
  await p.click('[data-testid=fees-mode-term]'); await p.waitForTimeout(400);
  const t2 = p.locator('[data-testid=fee-row][data-student=s2]');
  ok(await p.locator('[data-testid=fee-date], [data-testid=fee-add-item]').count() === 0, 'By term: no date chips, no "+ Add an item"');
  await t2.locator('[data-testid=fee-contact-toggle]').click(); await p.waitForTimeout(200);
  ok(await t2.locator('[data-testid=fee-extra-form]').count() === 1, 'By term: the old extra-line form in Contact as before');
  await p.click('[data-testid=fees-mode-month]'); await p.waitForTimeout(300);
  await shot('08-page');

  const sw = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth); console.log('sideways', sw);
  const cards = await p.evaluate(() => Math.max(...[...document.querySelectorAll('[data-testid=fee-row],[data-testid=fee-family],[data-testid=fee-item-form]')].map(e => e.getBoundingClientRect().right)));
  ok(cards <= W, 'cards end inside the page (right edge ' + Math.round(cards) + ')');
  console.log('sideways scroll px (the old header scroll at narrow widths is not F16\'s):', sw);
  ok(errs.length === 0, 'no page errors ' + errs.join(' | '));
  await b.close();
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK');
})();
