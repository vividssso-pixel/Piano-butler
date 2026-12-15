// Studio F18 checks (extra charges, linked families, GST on the student page) with made-up students only.
// node t-f18.js <file> <width> [shotdir]
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots18/t' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const near = (a, b) => Math.abs(a - b) < 0.005;
function data() {
  const d = db();
  const ex = (id, f) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); f(e); r.extra = JSON.stringify(e); };
  // Mia R (s1): an OLD home-visit student (F14 keys only, no charges list): shows as a "Home visit" line
  ex('s1', e => { e.visit = true; e.visitFee = 20; });
  // Mia T (s2, $60, Mondays, no GST). May 2027: 3, 10, 17, 24, 31; 17 May can't come
  ex('s2', e => { e.charges = [
      { id: 'a', name: 'Home visit', amount: 20, every: 'lesson', gst: true, visit: true },
      { id: 'b', name: 'Books', amount: 15, every: 'month', gst: false },
      { id: 'c', name: 'Exam fee', amount: 85, every: 'once', date: '2027-05-12', gst: false },
      { id: 'd', name: 'Discount', amount: -5, every: 'lesson', gst: true } ];
    e.visit = true; e.visitFee = 20; e.sched = { w: { '2027-05-17/1': { st: 'cant' } } }; });
  // Leo (s3, $45, Tuesdays, GST added). May: 4, 11, 18, 25
  ex('s3', e => { e.charges = [{ id: 'e', name: 'Travel', amount: 10, every: 'lesson', gst: true }, { id: 'f', name: 'Books', amount: 20, every: 'month', gst: false }]; });
  // Ava (s4, $80, Wednesdays, GST included). May: 5, 12, 19, 26
  ex('s4', e => { e.gstMode = 'incl'; e.charges = [{ id: 'g', name: 'Materials', amount: 33, every: 'once', date: '2027-05-19', gst: true }, { id: 'h', name: 'Library', amount: 11, every: 'month', gst: false }]; });
  // Noah (s5) and Zoe (s6): an OLD typed family name "Lee" shared by two -> one family on read
  ex('s5', e => { e.family = 'Lee'; }); ex('s6', e => { e.family = ' lee '; });
  return d;
}
(async () => {
  const b = await chromium.launch();
  const { p, errs } = await open(b, file, { db: data(), studio, w: W, h: 900, now: '2027-05-01T09:00:00', dsf: W < 600 ? 2 : 1 });
  const shot = async (n, full) => p.screenshot({ path: `${OUT}/${n}.png`, fullPage: !!full });
  const tab = async (t) => { await p.click(`.pb-tab:has-text("${t}")`); await p.waitForTimeout(500); };
  const extra = (id) => p.evaluate(id => JSON.parse(window.__DB.students.find(r => r.id === id).extra || '{}'), id);
  const calc = () => p.evaluate(() => { const st = { ...STUDIO_DEFAULT }, list = window.__DB.students.map(rowToStudent);
    const one = (id) => { const c = feeCalcMonth(list.find(s => s.id === id), '2027-05', st, {}); return { lessons: c.lessons, sub: c.sub, gst: c.gst, total: c.total, x: c.extras.map(x => [x.label, x.amount]) }; };
    const term = (id) => { const c = feeCalc(list.find(s => s.id === id), '2027-T2', st, []); return { lessons: c.lessons, sub: c.sub, gst: c.gst, total: c.total, x: c.extras.map(x => [x.label, x.amount]) }; };
    const rows = list.map(s => ({ s, c: feeCalcMonth(s, '2027-05', st, {}) })), fams = feeFamilies(rows);
    return { s1: one('s1'), s2: one('s2'), s3: one('s3'), s4: one('s4'), s7: one('s7'), t2: term('s2'), t3: term('s3'),
      fams: fams.map(g => ({ name: g.name, kids: g.kids.map(r => r.s.id), total: feeFamCalc(g).total })) }; });

  // 1. sums by hand (May 2027; Term 2 = 29 Apr - 2 Jul, 14 Jun closed)
  let c = await calc(); console.log(JSON.stringify(c.s2), JSON.stringify(c.s3), JSON.stringify(c.s4));
  // Mia T: 5 x $60 = 300 (a can't-come week is still charged, F11) + Home visit 4 x 20 = 80 (not in the can't-come week)
  //        + Books 15 (monthly, no GST) + Exam fee 85 (12 May) + Discount 4 x -5 = -20  = 460, no GST
  ok(c.s2.lessons === 5 && c.s2.sub === 460 && c.s2.total === 460 && c.s2.gst === 0, 'Mia T May: 300 + visits 80 + Books 15 + Exam 85 - 20 = $460, no GST');
  ok(JSON.stringify(c.s2.x) === JSON.stringify([['Home visits: 4 x $20.00', 80], ['Books', 15], ['Exam fee (12 May)', 85], ['Discount: 4 x -$5.00', -20]]), 'Mia T: the four lines as written');
  // Leo: 4 x $45 = 180 + Travel 4 x 10 = 40 + Books 20 (no GST) = 240; GST 10% of 220 = 22; total 262
  ok(c.s3.sub === 240 && near(c.s3.gst, 22) && near(c.s3.total, 262), 'Leo May: $240, GST on $220 = $22, total $262');
  // Ava: 4 x $80 = 320 + Materials 33 (19 May) + Library 11 (no GST) = 364; GST included in 353 = 32.09
  ok(c.s4.sub === 364 && near(c.s4.gst, 32.09) && c.s4.total === 364, 'Ava May: $364, includes GST $32.09 (on $353)');
  // Mia R, old data: Mondays 5 x $40 = 200 + Home visits 5 x 20 = 100 = 300
  ok(c.s1.total === 300 && JSON.stringify(c.s1.x) === JSON.stringify([['Home visits: 5 x $20.00', 100]]), 'Mia R (old visit keys): Home visits 5 x $20, $300');
  // Term 2, Mia T: Mondays 3/10/17/24/31 May, 7/21/28 Jun (14 Jun closed) = 8 x 60 = 480; visits 7 x 20 = 140; Books 2 months 30;
  //   Exam 85; Discount 7 x -5 = -35  = 700
  ok(c.t2.lessons === 8 && c.t2.total === 700, 'Mia T Term 2: 480 + 140 + 30 + 85 - 35 = $700 (' + c.t2.total + ')');
  // Term 2, Leo: Tuesdays 4 May - 29 Jun = 9 x 45 = 405 + Travel 90 + Books 2 x 20 = 40 = 535; GST on 495 = 49.50; 584.50
  ok(c.t3.sub === 535 && near(c.t3.gst, 49.5) && near(c.t3.total, 584.5), 'Leo Term 2: $535 + GST $49.50 = $584.50 (' + c.t3.total + ')');
  ok(c.fams.length === 1 && c.fams[0].name === 'Lee' && c.fams[0].kids.join() === 's5,s6', 'the old typed "Lee" / " lee " is one family: Noah + Zoe');

  // 2. the student's page: GST near the top, the charges, Edit charges
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Mia T")').catch(async () => { await p.locator('text=Mia T').first().click(); }); await p.waitForTimeout(400);
  ok(await p.locator('[data-testid=detail-fees] [data-testid=detail-gst]').count() === 1 && await p.inputValue('[data-testid=detail-gst]') === 'none', 'Mia T\'s page: GST "No GST" at the top');
  ok(await p.locator('[data-testid=chg-row]').count() === 4, 'four charge lines on the page');
  const top = await p.evaluate(() => { const a = document.querySelector('[data-testid=detail-fees]').getBoundingClientRect(), l = document.querySelector('[data-testid=last-lesson]').getBoundingClientRect(); return a.top < l.top; });
  ok(top, 'the Fees card sits above Last lesson');
  await shot('01-student-fees', true);
  // Mia R: the old visit keys read as a line
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Mia R")').catch(async () => { await p.locator('text=Mia R').first().click(); }); await p.waitForTimeout(400);
  ok(/Home visit\s*\$20\.00\s*every lesson/.test((await p.textContent('[data-testid=chg-row]')).replace(/\s+/g, ' ')), 'Mia R (old data): "Home visit $20.00 every lesson"');

  // 3. Ivy: add a charge from 15 May (Snacks $2 every lesson) on her page
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Ivy")').catch(async () => { await p.locator('text=Ivy Sample').first().click(); }); await p.waitForTimeout(400);
  await p.click('[data-testid=chg-open]'); await p.click('[data-testid=chg-add]');
  await p.fill('[data-testid=chg-name]', 'Snacks'); await p.fill('[data-testid=chg-amount]', '2'); await p.fill('[data-testid=chg-from]', '2027-05-15');
  await p.locator('[data-testid=detail-fees]').scrollIntoViewIfNeeded(); await shot('02-charge-editor');
  await p.click('[data-testid=chg-save]'); await p.waitForTimeout(500);
  let e7 = await extra('s7'); ok(e7.charges.length === 1 && e7.charges[0].amount === 2 && e7.charges[0].from === '2027-05-15' && e7.charges[0].gst === false, 'Ivy: Snacks $2 every lesson from 15 May (GST tick off by default)');
  c = await calc(); ok(c.s7.total === 164, 'Ivy May: Fridays 7, 14, 21, 28 = 4 x 40 = 160 + Snacks 2 x 2 (21, 28) = $164 (' + c.s7.total + ')');

  // 4. Link family: on Leo's page pick Ivy
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Leo")').catch(async () => { await p.locator('text=Leo Sample').first().click(); }); await p.waitForTimeout(400);
  await p.click('[data-testid=fam-link]'); await p.fill('[data-testid=fam-search]', 'iv'); await p.waitForTimeout(200);
  ok(await p.locator('[data-testid=fam-pick]').count() === 1, 'search "iv": Ivy only');
  await p.locator('[data-testid=detail-fees]').scrollIntoViewIfNeeded(); await shot('03-link-family');
  await p.click('[data-testid=fam-pick]'); await p.waitForTimeout(500);
  const e3 = await extra('s3'); e7 = await extra('s7');
  ok(e3.famId && e3.famId === e7.famId, 'Leo and Ivy share one famId');
  ok(/Sample family: Leo Sample, Ivy Sample/.test(await p.textContent('[data-testid=fam-members]')), 'Leo\'s page: "Sample family: Leo Sample, Ivy Sample"');
  await shot('04-family-linked');
  c = await calc(); const lf = c.fams.find(g => g.kids.includes('s3'));
  ok(c.fams.length === 2 && lf && lf.kids.sort().join() === 's3,s7' && near(lf.total, 426), 'family Leo + Ivy: $262 + $164 = $426 (' + (lf && lf.total) + ')');

  // 5. GST on the page: Ivy to "added" and back
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Ivy")').catch(async () => { await p.locator('text=Ivy Sample').first().click(); }); await p.waitForTimeout(400);
  ok(/Sample family/.test(await p.textContent('[data-testid=fam-members]')), 'Ivy\'s page shows the family too');
  await p.selectOption('[data-testid=detail-gst]', 'add'); await p.waitForTimeout(400);
  ok((await extra('s7')).gstMode === 'add', 'GST on the page saves gstMode');
  c = await calc(); ok(near(c.s7.gst, 16) && near(c.s7.total, 180), 'Ivy, GST added: 10% of $160 (Snacks untaxed) = $16, total $180 (' + c.s7.total + ')');
  await p.selectOption('[data-testid=detail-gst]', 'none'); await p.waitForTimeout(400);

  // 6. the Fees tab, May, Cards: Mia T's lines, the family card
  await tab('Fees'); await p.fill('[data-testid=month-pick]', '2027-05'); await p.waitForTimeout(400);
  try { await p.click('text=Cards'); await p.waitForTimeout(300); } catch (x) {}
  const mt = p.locator('[data-testid=fee-row][data-student=s2]').first();
  ok(await mt.count() === 1 && await mt.locator('[data-testid=fee-visit]').count() === 1 && await mt.locator('[data-testid=fee-charge]').count() === 3, 'Mia T\'s card: the visit line + three charge lines');
  ok(/\$460\.00/.test(await mt.textContent()), 'Mia T\'s card: $460.00');
  await mt.scrollIntoViewIfNeeded(); await shot('05-fees-card');
  const fam = p.locator('[data-testid=fee-family]:has-text("Leo")');
  ok(await fam.count() === 1 && /\$426\.00/.test(await fam.locator('[data-testid=fam-total]').textContent()), 'the family card: $426.00');
  await fam.scrollIntoViewIfNeeded(); await shot('06-family-card');

  // 7. Edit student: the charges list in the form, no typed Family field
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Mia T")').catch(async () => { await p.locator('text=Mia T').first().click(); }); await p.waitForTimeout(400);
  await p.click('[data-testid=detail-edit]'); await p.waitForSelector('[data-testid=sm-charges]');
  ok(await p.locator('[data-testid=sm-charges] [data-testid=chg-edit-row]').count() === 4 && await p.locator('[data-testid=sm-family]').count() === 0 && await p.locator('[data-testid=sm-visit]').count() === 0, 'Edit: four charge rows; no Home visits box, no Family field');
  await p.locator('[data-testid=sm-charges]').scrollIntoViewIfNeeded(); await shot('07-edit');
  await p.click('button:has-text("Save")'); await p.waitForTimeout(500);
  c = await calc(); ok(c.s2.total === 460, 'Save from Edit leaves the sums ($460)');

  // 8. Unlink Ivy: no family left for Leo
  await tab('Students'); await p.click('[data-testid=name-chip]:has-text("Ivy")').catch(async () => { await p.locator('text=Ivy Sample').first().click(); }); await p.waitForTimeout(400);
  await p.click('[data-testid=fam-unlink]'); await p.waitForTimeout(500);
  ok(!(await extra('s7')).famId && !(await extra('s3')).famId, 'Unlink: Ivy out, Leo alone has no famId');
  c = await calc(); ok(c.fams.length === 1, 'one family left (the old "Lee")');

  const sw = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth); console.log('sideways', sw);
  ok(sw <= 0, 'no sideways scroll');
  ok(errs.length === 0, 'no page errors ' + errs.join(' | '));
  await b.close();
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK');
})();
