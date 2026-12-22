// Studio job 3: age and NSW school year. Made-up students only; fixed clocks.
const { chromium } = require('playwright'); const { open } = require('./harness'); const D = require('./data');
const file = process.argv[2] || 'td-j3.html', W = +(process.argv[3] || 1280), SHOTS = process.argv[4] || '';
const res = []; const ok = (c, m) => res.push((c ? 'OK   ' : 'FAIL ') + m);
const mk = () => {
  const d = D.db(); const S = d.students;
  const ex = (i, o) => { const e = JSON.parse(S[i].extra); Object.assign(e, o); S[i].extra = JSON.stringify(e); };
  ex(0, { birthMonth: 3, birthYear: 2011 });                                       // Mia R: Mar 2011
  ex(1, { birthMonth: 9, birthYear: 2011 });                                       // Mia T: Sep 2011 (birthday after a June clock)
  ex(2, { birthMonth: 7, birthYear: 2016 });                                       // Leo: Jul 2016, cut-off side 1
  ex(3, { birthMonth: 8, birthYear: 2016 });                                       // Ava: Aug 2016, cut-off side 2
  ex(4, { birthMonth: 3, birthYear: 2011, schoolYear: 9, schoolYearFor: 2026 });   // Noah: corrected to Year 9 in 2026
  ex(5, { adult: true, age: 40 });                                                 // Zoe: adult
  ex(6, { age: 9 });                                                               // Ivy: only the old typed age
  S.push(JSON.parse(JSON.stringify(S[0]))); S[7].id = 's8'; S[7].name = 'Eli Sample'; S[7].lesson_day = 'Thursday';
  ex(7, { birthMonth: 3, birthYear: 2006 });                                       // Eli: Mar 2006, after Year 12
  return d;
};
const want = {
  '2026-06-15T09:00:00': { 'Mia R': '15 · Year 10', 'Mia T': '14 · Year 9', 'Leo Sample': '9 · Year 5', 'Ava Sample': '9 · Year 4', 'Noah Sample': '15 · Year 9', 'Zoe Sample': 'Adult', 'Ivy Sample': '9', 'Eli Sample': 'Adult' },
  '2026-12-31T09:00:00': { 'Mia R': '15 · Year 10', 'Mia T': '15 · Year 9', 'Noah Sample': '15 · Year 9', 'Eli Sample': 'Adult' },
  '2027-01-01T09:00:00': { 'Mia R': '15 · Year 11', 'Mia T': '15 · Year 10', 'Leo Sample': '10 · Year 6', 'Ava Sample': '10 · Year 5', 'Noah Sample': '15 · Year 10', 'Zoe Sample': 'Adult', 'Ivy Sample': '9', 'Eli Sample': 'Adult' },
};
(async () => {
  const b = await chromium.launch();
  for (const [now, exp] of Object.entries(want)) {
    const { p, errs } = await open(b, file, { w: W, db: mk(), studio: D.studio, now });
    await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(500);
    const cards = await p.$$eval('p.font-bold', ps => ps.map(x => [x.textContent.trim(), (x.nextElementSibling || {}).textContent || '']));
    for (const [name, label] of Object.entries(exp)) {
      const c = cards.find(r => r[0] === name);
      ok(c && (c[1] === label || c[1].startsWith(label + ' · ')) && !(label === 'Adult' ? /40/.test(c[1]) : false), `${now.slice(0, 10)} card ${name}: "${label}" (got "${c && c[1]}")`);
    }
    if (now.startsWith('2026-06')) {
      if (SHOTS) await p.screenshot({ path: `${SHOTS}-students-${W}.png`, fullPage: false });
      // Today (Monday 15 June 2026): Mia R, Mia T and Noah have Monday lessons
      await p.click('.pb-tab:has-text("Today")'); await p.waitForTimeout(400);
      const meta = await p.$$eval('.pb-meta', els => els.map(e => e.textContent.trim()));
      ok(meta.includes('15 · Year 10') && meta.includes('14 · Year 9'), 'Today shows age and year: ' + JSON.stringify(meta));
      if (SHOTS) await p.screenshot({ path: `${SHOTS}-today-${W}.png` });
      // student page + Edit
      await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(300);
      await p.locator('p.font-bold:text-is("Ivy Sample")').first().click(); await p.waitForTimeout(400);
      ok((await p.textContent('[data-testid=detail-meta]')).startsWith('9'), 'student page: old age 9 shows (no birth date)');
      await p.click('[data-testid=detail-edit]'); await p.waitForSelector('[data-testid=age-school]');
      ok(/Age 9 was typed before/.test(await p.textContent('[data-testid=age-school-note]')), 'Edit: the old age is named');
      await p.selectOption('[data-testid=birth-month]', '10'); await p.selectOption('[data-testid=birth-year]', '2012');
      ok((await p.textContent('[data-testid=age-now]')) === 'Age 13', 'Edit: Oct 2012 on 15 Jun 2026 is Age 13');
      const n1 = await p.textContent('[data-testid=age-school-note]');
      ok(/^Year 8 in 2026, Year 9 from 1 January 2027\./.test(n1), 'Edit: suggested Year 8 in 2026 (Oct 2012 -> Kindergarten 2018): ' + n1.slice(0, 60));
      await p.selectOption('[data-testid=school-year]', '7');
      ok(/^Year 7 in 2026, Year 8 from 1 January 2027/.test(await p.textContent('[data-testid=age-school-note]')), 'Edit: corrected to Year 7 names the year');
      await p.locator('[data-testid=age-school]').scrollIntoViewIfNeeded(); if (SHOTS) await p.screenshot({ path: `${SHOTS}-edit-${W}.png` });
      await p.click('button:has-text("Save")'); await p.waitForTimeout(500);
      ok((await p.textContent('[data-testid=detail-meta]')).startsWith('13 · Year 7'), 'after Save the page shows 13 · Year 7');
      const saved = await p.evaluate(() => { const r = window.__DB.students.find(x => x.id === 's7'); return JSON.parse(r.extra); });
      ok(saved.birthMonth === 10 && saved.birthYear === 2012 && saved.schoolYear === 7 && saved.schoolYearFor === 2026 && saved.age === 9, 'saved in extra (old age kept): ' + JSON.stringify({ m: saved.birthMonth, y: saved.birthYear, sy: saved.schoolYear, f: saved.schoolYearFor, age: saved.age }));
      // Adult switch hides the fields
      await p.click('[data-testid=detail-edit]'); await p.waitForSelector('[data-testid=age-school]');
      await p.check('[data-testid=adult]'); ok(await p.locator('[data-testid=birth-month]').count() === 0, 'Adult hides the birth and school fields');
      await p.click('button:has-text("Cancel")').catch(() => p.keyboard.press('Escape'));
    }
    const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    ok(errs.length === 0, now.slice(0, 10) + ' no page errors ' + errs.slice(0, 2).join(' | '));
    res.push('     sideways ' + sw);
    await p.context().close();
  }
  console.log(res.join('\n')); console.log(res.some(r => r.startsWith('FAIL')) ? 'FAILED' : 'ALL OK'); await b.close();
})();
