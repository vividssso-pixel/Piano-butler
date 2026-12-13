const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
(async () => { const b = await chromium.launch();
  for (const W of [320, 390]) for (const f of ['base.html', 'new.html']) {
    const d = db(); const r = d.students.find(x => x.id === 's1'); const e = JSON.parse(r.extra); e.visit = true; e.visitFee = 20; r.extra = JSON.stringify(e);
    const { p } = await open(b, f, { db: d, studio, w: W, h: 800 }); const out = [];
    for (const t of ['Today', 'Schedule', 'Students', 'Fees']) { await p.click(`.pb-tab:has-text("${t}")`).catch(()=>{}); await p.waitForTimeout(500);
      if (t === 'Fees') { await p.fill('[data-testid=month-pick]', '2027-03').catch(()=>{}); await p.waitForTimeout(300); }
      out.push(t + ' ' + await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)); }
    console.log(W, f, out.join(', ')); }
  await b.close(); })();
