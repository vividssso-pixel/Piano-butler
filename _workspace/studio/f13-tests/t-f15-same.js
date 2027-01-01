// Fees totals and every card's total, F14 file against F15 file, with the family data (By month Jan-Jun 2027, By term 1-4)
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
function data() { const d = db(); const ex = (id, f) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); f(e); r.extra = JSON.stringify(e); };
  ex('s1', e => { e.family = 'Sample'; e.visit = true; e.visitFee = 20; }); ex('s3', e => { e.family = 'sample'; }); ex('s4', e => { e.family = 'Other'; }); ex('s7', e => { e.family = 'other'; }); return d; }
(async () => { const b = await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const res = {};
  for (const f of ['base.html', 'new.html']) { const { p, errs } = await open(b, f, { db: data(), studio }); await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(500); const o = [];
    for (const m of ['2027-01','2027-02','2027-03','2027-04','2027-05','2027-06']) { await p.fill('[data-testid=month-pick]', m); await p.waitForTimeout(250); o.push(m + ' ' + (await p.textContent('[data-testid=fees-totals]')).replace(/\s+/g,' ').replace(/Download.*/,'')); }
    if (!(await p.locator('[data-testid=fees-mode-term]').count())) { await p.click('[data-testid=fees-tab-settings]'); await p.waitForTimeout(300); }   // Studio M11: the switch lives in Settings
    await p.click('[data-testid=fees-mode-term]'); await p.waitForTimeout(300);
    for (const t of await p.$$eval('[data-testid^=term-]', a => a.map(x => x.getAttribute('data-testid')))) { await p.click(`[data-testid=${t}]`); await p.waitForTimeout(250); o.push(t + ' ' + (await p.textContent('[data-testid=fees-totals]')).replace(/\s+/g,' ').replace(/Download.*/,'')); }
    res[f] = o; console.log(f, errs.length ? errs : 'no errors'); }
  const same = JSON.stringify(res['base.html']) === JSON.stringify(res['new.html']); res['new.html'].forEach((x, i) => console.log((x === res['base.html'][i] ? 'same ' : 'DIFF ') + x + (x === res['base.html'][i] ? '' : '   | was ' + res['base.html'][i].split(' ').slice(1, 4).join(' ')))); console.log(same ? 'TOTALS IDENTICAL' : 'TOTALS DIFFER'); await b.close(); })();
