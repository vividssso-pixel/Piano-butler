// Studio M13: the school holidays are lessons. Week in the Autumn holidays 2027 (between Term 1 and Term 2): the band,
// no greyed lessons, "Who is away?" ticks a student off (one skip per week, closed days left alone) and back; the
// month's invoice counts the holiday lessons unless the student is away. Made-up students. node t-m13.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-m13.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  // a Sunday student; Ava moved for the week of 19 Apr; Leo off on 13 Apr already (not by the band); Ivy stopped from 12 Apr
  d.students.push({ ...d.students[0], id: 's8', name: 'Sun Sample', lesson_day: 'Sunday', lesson_time: '10:00', extra: JSON.stringify({ startDate: '2026-11-01', fee: 50, payBy: 'transfer', lessonsPerWeek: 1 }) });
  d.lesson_overrides.push({ id: 'o1', user_id: 'u1', student_id: 's4', week_key: '2027-04-19', from_week: null, slot_idx: 1, day: 'Thursday', time: '16:30' },
    { id: 'o2', user_id: 'u1', student_id: 's3', week_key: '2027-04-12', from_week: null, slot_idx: 1, day: '__skip__', time: null },
    { id: 'o3', user_id: 'u1', student_id: 's7', week_key: null, from_week: '2027-04-12', slot_idx: 1, day: '__skip__', time: null });
  const { p, errs } = await open(b, file, { w: W, h: 900, db: d, studio, now: '2027-04-14T09:00:00', dsf: 1 });
  await p.waitForTimeout(800);
  const band = await p.textContent('[data-testid=hol-band]').catch(() => '');
  ok(/Autumn school holidays/.test(band) && /Sat,? 10 Apr to Wed,? 28 Apr/.test(band) && /lessons go ahead/.test(band), 'band: ' + band.replace(/\s+/g, ' ').slice(0, 90));
  const grid = await p.textContent('[data-testid=week-scroll]');
  ok(/Mia R/.test(grid) && /Ava/.test(grid) && /Sun Sample/.test(grid), 'the holiday week shows the lessons');
  const counts = await p.$$eval('.wk-count', x => x.map(e => e.textContent));
  ok(!counts.some(t => /Holiday/.test(t)), 'no day says Holiday ' + JSON.stringify(counts));
  await p.click('[data-testid=hol-who]'); await p.waitForTimeout(300);
  const rows = await p.$$eval('[data-testid=hol-row]', x => x.map(e => e.textContent.replace(/\s+/g, ' ')));
  console.log(rows.join('\n'));
  const mia = rows.find(t => /^Mia R/.test(t.trim()));
  ok(mia && /2 lessons: Mon 12 Apr, Mon 19 Apr/.test(mia), 'Mia R: 2 lessons (26 Apr is a public holiday, left out)');
  ok(!rows.some(t => /Zoe/.test(t)), 'a student with no time is not listed');
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sw <= 0, 'no sideways scroll (' + sw + ')');
  await p.screenshot({ path: `m13-band-${W}.png`, clip: { x: 0, y: 0, width: W, height: 900 } });
  // April invoice for Mia R before
  const feeRow = async () => { await p.click('.pb-tab:has-text("Fees")'); await p.waitForSelector('[data-testid=ft-row]'); await p.waitForTimeout(500); const t = await p.$$eval('[data-testid=ft-row]', x => x.map(e => e.textContent.replace(/\s+/g, ' ')).filter(t => /Mia R/.test(t)));
    await p.click('.pb-tab:has-text("Schedule")'); await p.waitForTimeout(600); return t[0] || ''; };
  const f0 = await feeRow(); console.log('fees before:', f0.slice(0, 160)); await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(700); console.log(await p.$$eval('[data-testid=ft-row]', x => x.map(e => e.textContent.replace(/\s+/g,' ')).join('\n'))); await p.click('.pb-tab:has-text("Schedule")'); await p.waitForTimeout(600);
  ok(/\$120\.00/.test(f0), 'April: Mia R billed 3 lessons ($120: 5, 12, 19 Apr; 26 Apr a public holiday)');
  await p.click('[data-testid=hol-who]').catch(() => {}); await p.waitForTimeout(300);
  const tick = async (name) => { const rs = await p.$$('[data-testid=hol-row]'); for (const r of rs) if (/^\s*Mia R/.test(await r.textContent())) { await (await r.$('[data-testid=hol-tick]')).click(); break; } await p.waitForTimeout(700); };
  await tick('Mia R');
  let ovs = await p.evaluate(() => window.__DB.lesson_overrides.filter(o => o.student_id === 's1').map(o => [o.week_key, o.from_week, o.slot_idx, o.day]));
  ok(JSON.stringify(ovs) === JSON.stringify([['2027-04-12', null, 1, '__skip__'], ['2027-04-19', null, 1, '__skip__']]), 'ticked: two one-week skips ' + JSON.stringify(ovs));
  ok((await p.textContent('[data-testid=hol-away-n]')) === '1', 'band: 1 away');
  const grid2 = await p.textContent('[data-testid=week-scroll]');
  const f1 = await feeRow(); console.log('fees away:', f1.slice(0, 160));
  ok(/\$40\.00/.test(f1), 'April: Mia R away, billed 1 lesson ($40)');
  await p.click('[data-testid=hol-who]').catch(() => {}); await p.waitForTimeout(300);
  await tick('Mia R');
  ovs = await p.evaluate(() => window.__DB.lesson_overrides.filter(o => o.student_id === 's1').length);
  ok(ovs === 0, 'unticked: the skips are gone (' + ovs + ')');
  ok((await p.textContent('[data-testid=hol-away-n]')) === '0', 'band: 0 away');
  // Sunday student: April before (Sundays 4, 11, 18, 25 Apr = $200), away (only 4 Apr), May unchanged (2, 9, 16, 23, 30 = $250)
  const sunRow = async (m) => { await p.click('.pb-tab:has-text("Fees")'); await p.waitForSelector('[data-testid=ft-row]'); await p.fill('[data-testid=month-pick]', m); await p.waitForTimeout(500);
    const t = await p.$$eval('[data-testid=ft-row]', x => x.map(e => e.textContent.replace(/\s+/g, ' ')).filter(t => /Sun Sample/.test(t))); await p.click('.pb-tab:has-text("Schedule")'); await p.waitForTimeout(600); return t[0] || ''; };
  ok(/\$200\.00/.test(await sunRow('2027-04')), 'Sunday student: April 4 lessons');
  await p.click('[data-testid=hol-who]'); await p.waitForTimeout(300);
  const tickN = async (re) => { const rs = await p.$$('[data-testid=hol-row]'); for (const r of rs) if (re.test(await r.textContent())) { await (await r.$('[data-testid=hol-tick]')).click(); break; } await p.waitForTimeout(800); };
  const rowsT = await p.$$eval('[data-testid=hol-row]', x => x.map(e => e.textContent.replace(/\s+/g, ' ')));
  ok(!rowsT.some(t => /Ivy/.test(t)), 'a student taken off from a week on is not listed');
  ok(rowsT.some(t => /Ava Sample.*Thu 22 Apr \(moved\)/.test(t)), 'Ava: the moved week shown as moved ' + (rowsT.find(t => /Ava/.test(t)) || ''));
  ok(rowsT.some(t => /Leo Sample.*Tue 13 Apr \(off\)/.test(t)), 'Leo: the week already off shown as off');
  ok(rowsT.some(t => /Sun Sample · 3 lessons: Sun 11 Apr, Sun 18 Apr, Sun 25 Apr/.test(t)), 'Sunday student: Sun 11, 18, 25 Apr');
  await tickN(/Sun Sample/); await tickN(/Ava Sample/); await tickN(/Leo Sample/);
  let all = await p.evaluate(() => window.__DB.lesson_overrides.map(o => [o.student_id, o.week_key, o.day, o.time]));
  ok(JSON.stringify(all.filter(o => o[0] === 's8')) === JSON.stringify([['s8', '2027-04-12', '__skip__', 'away'], ['s8', '2027-04-19', '__skip__', 'away'], ['s8', '2027-04-26', '__skip__', 'away']]), 'Sunday student: three marked skips ' + JSON.stringify(all.filter(o => o[0] === 's8')));
  ok(all.some(o => o[0] === 's4' && o[1] === '2027-04-19' && o[2] === 'Thursday'), 'Ava: the moved week left as it is');
  ok(all.filter(o => o[0] === 's3').length === 3, 'Leo: two new skips beside the old one');
  ok((await p.textContent('[data-testid=hol-away-n]')) === '3', 'band: 3 away');
  ok(/\$50\.00/.test(await sunRow('2027-04')), 'Sunday student away: April only 4 Apr');
  ok(/\$250\.00/.test(await sunRow('2027-05')), 'Sunday student: May untouched (5 Sundays)');
  await p.click('[data-testid=hol-who]'); await p.waitForTimeout(300);
  await tickN(/Sun Sample/); await tickN(/Ava Sample/); await tickN(/Leo Sample/);
  all = await p.evaluate(() => window.__DB.lesson_overrides.map(o => [o.id, o.student_id, o.week_key, o.day]));
  ok(JSON.stringify(all.map(o => o[0]).sort()) === JSON.stringify(['o1', 'o2', 'o3']), 'unticked: only the band\'s skips gone; the move, the old skip and the stop stay ' + JSON.stringify(all));
  // a week in term has no band
  await p.click('[aria-label="Next week"]'); await p.click('[aria-label="Next week"]'); await p.waitForTimeout(500);   // 25 Apr to 1 May: holidays end Wed 28
  ok(await p.$('[data-testid=hol-band]') !== null, 'the week of 25 Apr still has the band (holidays end 28 Apr)');
  await p.click('[aria-label="Next week"]'); await p.waitForTimeout(500);
  ok(await p.$('[data-testid=hol-band]') === null, 'a week in term has no band');
  ok(errs.length === 0, 'no page errors ' + errs.slice(0, 2).join('|'));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
