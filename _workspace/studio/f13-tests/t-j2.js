// Studio job 2: no default grade. Made-up students only.
const { chromium } = require('playwright'); const { open } = require('./harness'); const D = require('./data');
const file = process.argv[2] || 'td-j2.html', W = +(process.argv[3] || 1280);
const res = []; const ok = (c, m) => { res.push((c ? 'OK   ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch();
  const d = D.db();
  d.students[0].level = 'Elementary';                       // imported student: level left, grade cleared
  d.students[1].grade = 'Grade 2';
  d.students[4].exam_date = '2027-03-10';                    // no grade, exam soon (Today row starts with the exam)
  const { p, errs } = await open(b, file, { w: W, db: d, studio: D.studio });
  const meta = await p.$$eval('.pb-meta', els => els.map(e => e.textContent.trim()));
  ok(meta.length > 0, 'Today rows found (' + meta.length + ')');
  ok(meta.every(t => !/^[,·]/.test(t)), 'Today: no row meta starts with a comma or dot: ' + JSON.stringify(meta));
  ok(meta.some(t => /^exam in \d+ days?/.test(t)), 'Today: a student with no grade shows "exam in N days" alone');
  ok(meta.some(t => /^Grade 2 · in progress/.test(t)), 'Today: Grade 2 still shows');
  await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(600);
  const body = await p.evaluate(() => document.body.innerText);
  ok(!/\bGeneral\b/.test(body.replace(/General track|general/g, '')) , 'Students: no "General" shown for a missing grade');
  ok(!/Elementary/.test(body), 'Students: no level "Elementary" shown');
  ok(!/·\s*·/.test(body) && !/\n\s*·/.test(body), 'Students: no stray " · "');
  const opts = await p.$$eval('select option', os => os.map(o => o.value));
  ok(opts.includes('__none'), 'filter has "No grade"');
  const sel = await p.$('select:has(option[value="__none"])');
  if (sel) await sel.selectOption('__none'); await p.waitForTimeout(400);
  const t2 = await p.$$eval('button', bs => bs.filter(x => /Log lesson/.test(x.textContent)).map(x => x.closest('div[class*="rounded"], .pb-card, article')?.innerText || '').join('|'));
  const cards = await p.evaluate(() => [...document.querySelectorAll('p.font-bold')].map(e => e.textContent.trim()));
  ok(!cards.includes('Mia T') && cards.includes('Mia R'), 'filter No grade: shows no-grade students, hides Grade 2 ' + JSON.stringify(cards) + ' ' +  'filter No grade: shows no-grade students, hides Grade 2');
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  await p.screenshot({ path: `j2-students-${W}.png` });
  ok(errs.length === 0, 'no page errors ' + errs.slice(0, 2).join(' | '));
  console.log(res.join('\n')); console.log('sideways', sw); console.log(res.some(r => r.startsWith('FAIL')) ? 'FAILED' : 'ALL OK');
  await b.close();
})();
