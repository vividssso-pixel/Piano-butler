// Studio M12: Fees' "Invoices not sent yet" = the "Not sent" filter (a family is one invoice; no test students, no
// empty invoices); the Week fits seven days on a phone. Made-up students. node t-m12.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-m12.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  const put = (id, o) => { const s = d.students.find(x => x.id === id); s.extra = JSON.stringify({ ...JSON.parse(s.extra || '{}'), ...o }); };
  put('s1', { famId: 'F1', fee: 40 }); put('s2', { famId: 'F1', fee: 40 });   // Mia R and Mia T: one family, one invoice
  d.students.push({ ...d.students[0], id: 's9', name: 'Test (me)', lesson_time: '17:00', extra: JSON.stringify({ test: true, fee: 40 }) });
  const { p, errs } = await open(b, file, { w: W, h: 900, db: d, studio, now: '2027-03-01T18:00:00', dsf: 1 });
  await p.waitForTimeout(800);
  if (W <= 640) {
    const cols = await p.$$eval('[data-day-head]', x => x.map(e => { const r = e.getBoundingClientRect(); return [r.left, r.right]; })); const innerWidth = await p.evaluate(() => window.innerWidth);
    ok(cols.length === 7 && cols.every(c => c[0] >= 0 && c[1] <= innerWidth + 1), 'phone: all seven days inside the screen ' + JSON.stringify(cols.map(c => Math.round(c[1]))));
    const sw = await p.$eval('[data-testid=week-scroll]', e => e.scrollWidth - e.clientWidth);
    ok(sw <= 1, 'phone: the week does not scroll sideways (' + sw + ')');
  }
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(800);
  const top = +(await p.textContent('[data-testid=fees-notsent]'));
  const chip = await p.textContent('[data-testid=ft-filter-not]').then(t => +(t.match(/(\d+)\s*$/) || [])[1]).catch(() => NaN);
  ok(Number.isFinite(top) && top === chip, 'Fees: "Invoices not sent yet" ' + top + ' = "Not sent" filter ' + chip);
  await p.click('[data-testid=ft-filter-not]').catch(() => {}); await p.waitForTimeout(300);
  const shownTxt = await p.$$eval('[data-testid^=ft-row], [data-ft-row], tbody tr', x => x.map(e => e.textContent));
  ok(!shownTxt.some(t => /Test \(me\)/.test(t)), 'the Not sent list leaves out the test student');
  ok(errs.length === 0, 'no page errors ' + errs.slice(0, 2).join('|'));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
