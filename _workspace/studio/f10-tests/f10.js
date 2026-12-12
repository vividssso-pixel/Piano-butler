// Studio F10 checks with made-up students (sample data only). node f10.js
const { chromium } = require('playwright');
const fs = require('fs'); fs.mkdirSync(__dirname + '/shots', { recursive: true });
const want = {
  // hand-worked (see README-f10.md): month -> student -> [lessons, total, gst]
  '2027-01': { a: [1, 50, 0], b: [0, 0, 0], c: [0, 0, 0], d: [0, 0, 0] },
  '2027-02': { a: [8, 500, 0], b: [4, 264, 24], c: [3, 210, 19.09], d: [0, 0, 0] },
  '2027-03': { a: [8, 500, 0], b: [5, 330, 30], c: [5, 350, 31.82], d: [2, 160, 0] },
};
(async () => {
  const b = await chromium.launch(); const out = { fails: [] };
  const fail = (m) => out.fails.push(m);
  // 1. the sums
  {
    const pg = await b.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto('file://' + __dirname + '/new-test.html');
    const r = await pg.evaluate(() => {
      const st = { ...STUDIO_DEFAULT }, res = {};
      for (const ym of ['2027-01', '2027-02', '2027-03']) { res[ym] = {}; for (const s of STUDENTS) { const c = feeCalcMonth(s, ym, st, OVR); res[ym][s.id] = { n: c.lessons, total: c.total, gst: c.gst, ex: c.exGst, split: !!c.split, lines: c.lines && c.lines.map(x => [x.n, x.rate, x.amount]), dates: c.dates, row: feeMonthRow(s, ym, st, OVR).amount }; } }
      res.msgA = feeMsg('invoice', STUDENTS[0], feeCalcMonth(STUDENTS[0], '2027-02', st, OVR), '2027-02', st, '27-02-01', '');
      res.msgB = feeMsg('invoice', STUDENTS[1], feeCalcMonth(STUDENTS[1], '2027-02', st, OVR), '2027-02', st, '27-02-02', '');
      res.msgC = feeMsg('invoice', STUDENTS[2], feeCalcMonth(STUDENTS[2], '2027-02', st, OVR), '2027-02', st, '27-02-03', '');
      res.noM = feeNextNo([{ invoices: { '2027-02': { no: '27-02-01' } } }, { invoices: { '2027-T1': { no: '27T1-05' } } }], '2027-02');
      res.noT = feeNextNo([{ invoices: { '2027-02': { no: '27-02-01' } } }, { invoices: { '2027-T1': { no: '27T1-05' } } }], '2027-T1');
      res.termB = feeCalc(STUDENTS[1], '2027-T1', st, []); res.termB = { n: res.termB.lessons, total: res.termB.total, gst: res.termB.gst };
      res.termNone = feeCalc({ ...STUDENTS[1], gstMode: undefined }, '2027-T1', { ...st, gst: true }, []).gst;
      res.label = feeTermLabel('2027-02');
      return res;
    });
    for (const ym in want) for (const id in want[ym]) {
      const [n, t, g] = want[ym][id], x = r[ym][id];
      if (x.n !== n || Math.abs(x.total - t) > 0.001 || Math.abs(x.gst - g) > 0.001) fail(`${ym} ${id}: got ${x.n} ${x.total} ${x.gst}, want ${n} ${t} ${g}`);
      const exGst = STUDENTS_MODE(id) === 'add' ? x.total - x.gst : x.total - x.gst;
      if (Math.abs(x.ex - exGst) > 0.006) fail(`ex ${ym} ${id} ${x.ex} ${exGst}`);
    }
    function STUDENTS_MODE(id) { return { a: 'none', b: 'add', c: 'incl', d: 'none' }[id]; }
    if (r.noM !== '27-02-02') fail('month no ' + r.noM);
    if (r.noT !== '27T1-06') fail('term no ' + r.noT);
    if (r.termNone !== 0) fail('a student with no GST choice got GST from the studio box: ' + r.termNone);
    out.calc = r; out.calcErrs = errs; if (errs.length) fail('page errors ' + errs);
    await pg.close();
  }
  // 2. the screen at phone and desktop
  for (const w of [390, 1280]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: w === 390 ? 2 : 1 });
    const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    await pg.addInitScript(() => { window.__csv = null; URL.createObjectURL = (bl) => { bl.text().then(t => window.__csv = t); return 'blob:x'; }; window.__clip = null; navigator.clipboard && (navigator.clipboard.writeText = (t) => { window.__clip = t; return Promise.resolve(); }); });
    await pg.goto('file://' + __dirname + '/new-test.html');
    await pg.evaluate(() => mount(STUDENTS)); await pg.waitForSelector('[data-testid=fee-row]');
    const R = { errs };
    R.defaultMode = await pg.getAttribute('[data-testid=fees-mode-month]', 'aria-selected');
    await pg.fill('[data-testid=month-pick]', '2027-02'); await pg.waitForTimeout(200);
    const cards = async () => pg.$$eval('[data-testid=fee-row]', els => els.map(e => ({ s: e.dataset.student, total: e.querySelector('[data-testid=fee-total]').textContent, gst: (e.querySelector('[data-testid=fee-gst]') || {}).textContent || '', l: [...e.querySelectorAll('[data-testid^=fee-lessons]')].map(i => i.value), status: e.querySelector('[data-testid=fee-status]').textContent })));
    R.feb = await cards();
    R.febTot = await pg.textContent('[data-testid=fees-totals]'); R.febMonth = await pg.textContent('[data-testid=month-totals]');
    const exp = { a: '$500.00', b: '$264.00', c: '$210.00' };
    for (const c of R.feb) if (exp[c.s] && c.total !== exp[c.s]) fail(`${w} card ${c.s} ${c.total}`);
    if (!/Month total\s*\$974\.00/.test(R.febTot)) fail(w + ' month total ' + R.febTot);
    if (!/Ex GST \$930\.91 · GST \$43\.09 · Total \$974\.00/.test(R.febMonth)) fail(w + ' by-month gst ' + R.febMonth);
    R.sideways = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (R.sideways > 0) fail(w + ' sideways ' + R.sideways);
    await pg.screenshot({ path: `shots/f10-${w}-feb-top.png`, fullPage: false });
    const amy = pg.locator('[data-testid=fee-row][data-student=a]'); await amy.scrollIntoViewIfNeeded();
    await amy.screenshot({ path: `shots/f10-${w}-amy-feb.png` });
    await pg.locator('[data-testid=fee-row][data-student=b]').screenshot({ path: `shots/f10-${w}-ben-feb.png` });
    await pg.locator('[data-testid=fee-row][data-student=c]').screenshot({ path: `shots/f10-${w}-cleo-feb.png` });
    // copy text and the invoice do not mark sent
    await amy.locator('[data-testid=fee-copy]').click(); await pg.waitForTimeout(100);
    let st = await pg.evaluate(() => (CUR.find(s => s.id === 'a').invoices['2027-02'] || {}));
    if (st.sentAt) fail(w + ' copy set sent'); if (st.no !== '27-02-01') fail(w + ' copy no ' + st.no);
    if (w === 1280) {
      const [pop] = await Promise.all([pg.waitForEvent('popup'), amy.locator('[data-testid=fee-print]').click()]);
      await pop.waitForLoadState(); await pop.setViewportSize({ width: 800, height: 900 }); await pop.screenshot({ path: `shots/f10-invoice-amy-feb.png`, fullPage: true });
      R.invA = await pop.evaluate(() => document.body.innerText); await pop.close();
      const bRow = pg.locator('[data-testid=fee-row][data-student=b]');
      const [pop2] = await Promise.all([pg.waitForEvent('popup'), bRow.locator('[data-testid=fee-print]').click()]);
      await pop2.waitForLoadState(); await pop2.setViewportSize({ width: 800, height: 900 }); await pop2.screenshot({ path: `shots/f10-invoice-ben-feb.png`, fullPage: true });
      R.invB = await pop2.evaluate(() => document.body.innerText); await pop2.close();
      const cRow = pg.locator('[data-testid=fee-row][data-student=c]');
      const [pop3] = await Promise.all([pg.waitForEvent('popup'), cRow.locator('[data-testid=fee-print]').click()]);
      await pop3.waitForLoadState(); await pop3.setViewportSize({ width: 800, height: 900 }); await pop3.screenshot({ path: `shots/f10-invoice-cleo-feb.png`, fullPage: true });
      R.invC = await pop3.evaluate(() => document.body.innerText); await pop3.close();
      st = await pg.evaluate(() => (CUR.find(s => s.id === 'a').invoices['2027-02'] || {})); if (st.sentAt) fail('invoice set sent');
    }
    // mark sent, undo sent, paid, undo paid
    await amy.locator('[data-testid=fee-mark-sent]').click(); await pg.waitForTimeout(100);
    st = await pg.evaluate(() => CUR.find(s => s.id === 'a').invoices['2027-02']); if (!st.sentAt || st.total !== 500) fail(w + ' mark sent ' + JSON.stringify(st));
    R.afterSent = (await cards()).find(c => c.s === 'a').status;
    await amy.screenshot({ path: `shots/f10-${w}-amy-sent.png` });
    await amy.locator('[data-testid=fee-unsent]').click(); await pg.waitForTimeout(100);
    st = await pg.evaluate(() => CUR.find(s => s.id === 'a').invoices['2027-02']); if (st.sentAt) fail(w + ' undo sent'); R.afterUndo = (await cards()).find(c => c.s === 'a').status;
    await amy.locator('[data-testid=fee-paid]').click(); await pg.waitForTimeout(100);
    await amy.locator('[data-testid=fee-unpaid-unsent]').click(); await pg.waitForTimeout(100);
    st = await pg.evaluate(() => CUR.find(s => s.id === 'a').invoices['2027-02']); if (st.sentAt || st.paidAt) fail(w + ' undo paid+sent ' + JSON.stringify(st));
    // a second student's number, the month CSV
    await pg.locator('[data-testid=fee-row][data-student=c] [data-testid=fee-mark-sent]').click(); await pg.waitForTimeout(100);
    R.noC = await pg.evaluate(() => CUR.find(s => s.id === 'c').invoices['2027-02'].no); if (R.noC !== (w === 1280 ? '27-02-03' : '27-02-02')) fail(w + ' no C ' + R.noC);   // at 1280 the three invoices opened above fixed 01-03
    await pg.click('[data-testid=fees-csv]'); await pg.waitForTimeout(300); R.csv = await pg.evaluate(() => window.__csv);
    // March: 5 weeks and a holiday and a late start
    await pg.fill('[data-testid=month-pick]', '2027-03'); await pg.waitForTimeout(200);
    R.mar = await cards();
    const expM = { a: '$500.00', b: '$330.00', c: '$350.00', d: '$160.00' };
    for (const c of R.mar) if (expM[c.s] && c.total !== expM[c.s]) fail(`${w} Mar card ${c.s} ${c.total}`);
    await pg.locator('[data-testid=fee-row][data-student=d]').screenshot({ path: `shots/f10-${w}-dan-mar.png` });
    // the term view still there, Ben's old Sent can be undone
    await pg.click('[data-testid=fees-mode-term]'); await pg.waitForTimeout(200);
    R.term = await cards(); R.termTot = await pg.textContent('[data-testid=fees-totals]');
    await pg.screenshot({ path: `shots/f10-${w}-term.png` });
    const bT = pg.locator('[data-testid=fee-row][data-student=b]');
    if (!/Sent/.test(R.term.find(c => c.s === 'b').status)) fail('ben term not sent');
    await bT.locator('[data-testid=fee-unsent]').click(); await pg.waitForTimeout(100);
    st = await pg.evaluate(() => CUR.find(s => s.id === 'b').invoices['2027-T1']); if (st.sentAt || st.no !== '27T1-01') fail('term undo ' + JSON.stringify(st));
    R.sideways2 = await pg.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (R.sideways2 > 0) fail(w + ' sideways term');
    out['w' + w] = R; if (errs.length) fail(w + ' errors ' + errs);
    await ctx.close();
  }
  // 3. Edit student: the GST choice
  {
    const ctx = await b.newContext({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 }); const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto('file://' + __dirname + '/new-test.html');
    await pg.evaluate(() => mountModal(STUDENTS[0])); await pg.waitForSelector('[data-testid=sm-gst]');
    out.modalOld = await pg.inputValue('[data-testid=sm-gst]'); if (out.modalOld !== 'none') fail('existing student default ' + out.modalOld);
    await pg.selectOption('[data-testid=sm-gst]', 'incl');
    await pg.locator('[data-testid=sm-rates]').scrollIntoViewIfNeeded();
    await pg.locator('[data-testid=sm-gst]').screenshot({ path: 'shots/f10-390-modal-gst-field.png' });
    await pg.screenshot({ path: 'shots/f10-390-modal.png' });
    await pg.click('text=Save changes'); out.saved = await pg.evaluate(() => window.SAVED.gstMode); if (out.saved !== 'incl') fail('modal save ' + out.saved);
    // a new student with the studio box on
    await pg.evaluate(() => { window._supabase.auth.getUser = () => Promise.resolve({ data: { user: { user_metadata: { studio: { gst: true } } } } }); document.getElementById('root').remove(); const d = document.createElement('div'); d.id = 'root'; document.body.appendChild(d); mountModal(null); });
    await pg.waitForTimeout(300); out.modalNew = await pg.inputValue('[data-testid=sm-gst]'); if (out.modalNew !== 'add') fail('new student default ' + out.modalNew);
    if (errs.length) fail('modal errors ' + errs); await ctx.close();
  }
  console.log(JSON.stringify(out, null, 1)); await b.close();
})();
