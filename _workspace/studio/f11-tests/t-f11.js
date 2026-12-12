// Studio F11 checks with made-up students. node t-f11.js <file> <width> [shotdir]
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots/t' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch();
  const { p, errs } = await open(b, file, { db: db(), studio, w: W, h: 900, now: '2027-03-01T09:00:00', dsf: W < 600 ? 2 : 1 });
  const shot = async (n, full) => p.screenshot({ path: `${OUT}/${n}.png`, fullPage: !!full });
  const tab = async (t) => { await p.click(`.pb-tab:has-text("${t}")`); await p.waitForTimeout(500); };
  const slot = (k) => p.locator(`[data-slot][data-override-key="${k}"]`);
  const week = async (n) => { for (let i = 0; i < Math.abs(n); i++) { await p.click(n > 0 ? '[aria-label="Next week"]' : '[aria-label="Previous week"]'); await p.waitForTimeout(250); } };
  const menuOf = async (k) => { const l = slot(k); await l.scrollIntoViewIfNeeded(); await l.click({ position: { x: 20, y: 8 } }); await p.waitForSelector('[data-testid=slot-menu]'); };
  const month = async () => { await tab('Fees'); await p.fill('[data-testid=month-pick]', '2027-03'); await p.waitForTimeout(300);
    return p.$$eval('[data-testid=month-row]', rows => Object.fromEntries(rows.map(r => [r.dataset.student, [r.querySelector('[data-testid=month-lessons]').textContent, r.querySelector('[data-testid=month-amount]').firstChild.textContent]]))); };
  const extra = (id) => p.evaluate(id => JSON.parse(window.__DB.students.find(r => r.id === id).extra || '{}'), id);
  const base = { s1: ['4', '$160.00'], s2: ['4', '$240.00'], s3: ['5', '$247.50'], s4: ['5', '$400.00'], s5: ['4', '$180.00'], s7: ['3', '$120.00'] };

  // 0. chips, Today, office names
  const chips = await p.$$eval('[data-testid=name-chip]', e => e.map(x => x.textContent));
  ok(chips.includes('Mia R3:30 PM') && chips.includes('Mia T4:00 PM'), 'chips tell the two Mias apart: ' + chips.slice(0, 4).join(' | '));
  ok(new Set(chips.map(c => c.replace(/\d.*$/, ''))).size === chips.length, 'no two chips read the same');
  const office = await p.textContent('[data-testid=office]').catch(() => '');
  ok(!/Mia, Mia/.test(office), 'Studio office names apart: ' + office.slice(0, 120));
  await shot('01-today');

  // 1. March by month, baseline (Easter Monday 29 Mar and Good Friday 26 Mar out)
  let m = await month();
  for (const k in base) ok(JSON.stringify(m[k]) === JSON.stringify(base[k]), `baseline ${k} ${m[k]} want ${base[k]}`);
  ok(!m.s6, 'Waiting student not in the month table rows with lessons');
  const nc = await p.textContent('[data-testid=month-notconf-line]');
  ok(/Not confirmed \$180\.00/.test(nc) && /Confirmed \$1,?167\.50/.test(nc), 'not-confirmed subtotal: ' + nc);
  await p.locator('[data-testid=month-totals]').screenshot({ path: `${OUT}/02-month-totals.png` });

  // 2. Schedule, this week (28 Feb - 6 Mar)
  await tab('Schedule'); await shot('03-schedule-week1');
  ok(await slot('2027-03-01/s5/1').getAttribute('data-notconf') === '1', 'Noah not confirmed: dashed');
  // 2a. can't come: Leo Tue 2 Mar
  await menuOf('2027-03-01/s3/1'); await shot('04-menu-leo'); await p.click('[data-testid=sm-cant]'); await p.waitForTimeout(300);
  ok(await slot('2027-03-01/s3/1').getAttribute('data-sx') === 'cant', "Leo can't come: red No lesson");
  ok((await slot('2027-03-01/s3/1').textContent()).includes('No lesson'), 'the word No lesson on the slot');
  // 2b. make-up for Leo Thu 4 Mar 17:30
  await menuOf('2027-03-01/s3/1'); await p.click('[data-testid=sm-makeup]');
  await p.fill('[data-testid=sm-f-date]', '2027-03-04'); await p.fill('[data-testid=sm-f-time]', '17:30'); await p.fill('[data-testid=sm-f-dur]', '30');
  await p.click('[data-testid=sm-form-save]'); await p.waitForTimeout(300);
  const mk = p.locator('[data-slot][data-kind=makeup]'); ok(await mk.count() === 1 && (await mk.getAttribute('data-date')) === '2027-03-04', 'make-up on Thu 4 Mar, green');
  // 2c. length this week only: Mia R 1 Mar 45 min (via the menu's Move or change length)
  await menuOf('2027-03-01/s1/1'); await p.click('[data-testid=sm-move]'); await p.waitForSelector('[data-testid=rs-length]');
  await p.click('[data-testid=rs-dur-45]'); await shot('05-length-popover'); await p.click('[data-testid=rs-save-this]'); await p.waitForTimeout(300);
  ok((await slot('2027-03-01/s1/1').textContent()).includes('45 min') && await slot('2027-03-01/s1/1').getAttribute('data-sx') === '', 'Mia R 45 min this week, not marked moved');
  // 2d. one-off: Zoe (Waiting) Thu 4 Mar 15:00 from an empty time
  const col = p.locator('[data-day-col=Thursday]'); await col.scrollIntoViewIfNeeded(); const cb = await col.boundingBox();
  await p.mouse.click(cb.x + 30, cb.y + 10); await p.waitForTimeout(300);
  await p.selectOption('select:near(:text("Existing student"))', { label: /Zoe/ }).catch(async () => { const sel = p.locator('div[style*="position: fixed"] select').first(); await sel.selectOption({ index: [...await sel.locator('option').allTextContents()].findIndex(t => /Zoe/.test(t)) }); });
  await p.click('button:has-text("One-off lesson (this week only)")'); await p.waitForTimeout(300);
  const one = p.locator('[data-slot][data-kind=oneoff]'); ok(await one.count() === 1, 'one-off for Zoe shown: ' + (await one.count() ? await one.getAttribute('data-date') : 'none'));
  await shot('06-schedule-week1-after');
  // Today shows the length and statuses (Monday 1 Mar)
  await tab('Today'); const t1 = await p.textContent('[data-testid=today-run]'); ok(/3:30 PM\s*Next|45 min/.test(t1), 'Today has Mia R at 45 min');
  await shot('07-today-after');

  // 3. week of 29 Mar: lesson anyway for Mia T (Easter Monday); move Ava Wed 31 Mar to Thu 1 Apr this week only
  await tab('Schedule'); await week(4);
  ok(await slot('2027-03-29/s2/1').getAttribute('data-sx') === 'holiday', 'Mia T 29 Mar: Holiday, greyed');
  await shot('08-schedule-easter');
  await menuOf('2027-03-29/s2/1'); await shot('09-menu-holiday'); await p.click('[data-testid=sm-anyway]'); await p.waitForTimeout(300);
  ok(await slot('2027-03-29/s2/1').getAttribute('data-sx') === 'anyway', 'Mia T 29 Mar: Lesson anyway');
  await menuOf('2027-03-29/s4/1'); await p.click('[data-testid=sm-move]'); await p.waitForSelector('[data-testid=rs-length]');
  const pop = p.locator('div[style*="width: 320px"]'); await pop.locator('button:has(p:text-is("Thu"))').click(); await p.waitForTimeout(100);
  await p.click('[data-testid=rs-save-this]'); await p.waitForTimeout(400);
  ok(await slot('2027-03-29/s4/1').getAttribute('data-sx') === 'moved' && (await slot('2027-03-29/s4/1').getAttribute('data-date')) === '2027-04-01', 'Ava moved to Thu 1 Apr: yellow Moved');
  await shot('10-schedule-easter-after');

  // 4. March after: Leo still 5 (can't come counted, make-up not), Mia R 4 (length only), Zoe 1 one-off, Mia T 5, Ava 4
  m = await month();
  const after = { s1: ['4', '$160.00'], s2: ['5', '$300.00'], s3: ['5', '$247.50'], s4: ['4', '$320.00'], s5: ['4', '$180.00'], s6: ['1', '$50.00'], s7: ['3', '$120.00'] };
  for (const k in after) ok(JSON.stringify(m[k]) === JSON.stringify(after[k]), `after ${k} ${m[k]} want ${after[k]}`);
  // the invoice cards agree
  const cards = await p.$$eval('[data-testid=fee-row]', els => Object.fromEntries(els.map(e => [e.dataset.student, e.querySelector('[data-testid=fee-total]').textContent])));
  ok(cards.s2 === '$300.00' && cards.s4 === '$320.00' && cards.s6 === '$50.00' && cards.s3 === '$247.50', 'invoice cards: ' + JSON.stringify(cards));
  await shot('11-fees-march-after', true);
  // April: Ava's moved lesson lands on 1 Apr
  await p.fill('[data-testid=month-pick]', '2027-04'); await p.waitForTimeout(300);
  const apr = await p.$$eval('[data-testid=month-row]', rows => Object.fromEntries(rows.map(r => [r.dataset.student, r.querySelector('[data-testid=month-lessons]').textContent])));
  ok(apr.s4 === '2', 'April: Ava 1 Apr (moved) + 7 Apr = 2, got ' + apr.s4);

  // 5. stored without a migration
  const ex3 = await extra('s3'), ex6 = await extra('s6'), ex1 = await extra('s1'), ex2 = await extra('s2');
  ok(ex3.sched.w['2027-03-01/1'].st === 'cant' && ex3.sched.add[0].kind === 'makeup', 'Leo extra.sched: cant + makeup');
  ok(ex6.sched.add[0].kind === 'oneoff' && ex6.sched.add[0].date === '2027-03-04', 'Zoe extra.sched: one-off');
  ok(ex1.sched.w['2027-03-01/1'].dur === 45 && ex2.sched.w['2027-03-29/1'].st === 'anyway', 'Mia R length, Mia T anyway');
  const ovs = await p.evaluate(() => window.__DB.lesson_overrides.map(r => [r.week_key, r.student_id, r.day, r.time]));
  ok(ovs.length === 1 && ovs[0][1] === 's4' && ovs[0][2] === 'Thursday', 'lesson_overrides: only the move ' + JSON.stringify(ovs));

  // 6. undo each
  await tab('Schedule'); await week(4);
  await menuOf('2027-03-29/s2/1'); await p.click('[data-testid=sm-undo-anyway]'); await p.waitForTimeout(200);
  await menuOf('2027-03-29/s4/1'); await p.click('[data-testid=sm-undo-move]'); await p.waitForTimeout(400);
  await week(-4);
  await menuOf('2027-03-01/s3/1'); await p.click('[data-testid=sm-undo-cant]'); await p.waitForTimeout(200);
  await p.locator('[data-slot][data-kind=makeup]').click({ position: { x: 20, y: 8 } }); await p.click('[data-testid=sm-remove]'); await p.waitForTimeout(200);
  await p.locator('[data-slot][data-kind=oneoff]').click({ position: { x: 20, y: 8 } }); await p.click('[data-testid=sm-remove]'); await p.waitForTimeout(200);
  await menuOf('2027-03-01/s1/1'); await p.click('[data-testid=sm-undo-length]'); await p.waitForTimeout(200);
  ok((await slot('2027-03-01/s1/1').textContent()).includes('30 min'), 'Mia R back to 30 min');
  m = await month();
  for (const k in base) ok(JSON.stringify(m[k]) === JSON.stringify(base[k]), `after undo ${k} ${m[k]} want ${base[k]}`);
  ok(!m.s6, 'Zoe out of the month again');
  ok((await p.evaluate(() => window.__DB.lesson_overrides.length)) === 0, 'no override left');

  // 7. from now on: Ivy's length 45 from week 8 Mar; fees unchanged; earlier week still 30
  await tab('Schedule'); await week(1);
  await menuOf('2027-03-08/s7/1'); await p.click('[data-testid=sm-move]'); await p.waitForSelector('[data-testid=rs-length]');
  await p.fill('[data-testid=rs-dur-custom]', '40'); await p.click('[data-testid=rs-save-from]'); await p.waitForTimeout(300);
  ok((await slot('2027-03-08/s7/1').textContent()).includes('40 min'), 'Ivy 40 min from 8 Mar');
  await week(-1); ok((await slot('2027-03-01/s7/1').textContent()).includes('30 min'), 'Ivy still 30 min in the week before');
  await week(2); ok((await slot('2027-03-15/s7/1').textContent()).includes('40 min'), 'Ivy 40 min on 15 Mar too');
  await week(1); ok(await slot('2027-03-22/s7/1').getAttribute('data-sx') === 'holiday', 'Ivy on Good Friday 26 Mar: Holiday');

  // 8. student page: when and length at the top, Edit there; Not confirmed by the form; Waiting on Students
  await tab('Students'); ok(await p.isVisible('[data-testid=waiting]'), 'Students: Waiting heading');
  ok(/Zoe/.test(await p.textContent('[data-testid=waiting]')), 'Zoe under Waiting');
  await shot('12-students', true);
  await p.click('[data-testid=name-chip]:has-text("Ivy")'); await p.waitForTimeout(400);
  const when = await p.textContent('[data-testid=detail-when]'); ok(/Fridays 4:00 PM · 30 min/.test(when) && /Edit/.test(when), 'detail top: ' + when);
  await shot('13-student-page');
  await p.click('[data-testid=detail-edit]'); await p.waitForSelector('[data-testid=sm-notconf]'); await p.check('[data-testid=sm-notconf]');
  await p.locator('[data-testid=sm-notconf]').scrollIntoViewIfNeeded(); await shot('14-edit-notconf');
  await p.click('button:has-text("Save")'); await p.waitForTimeout(500);
  ok(/Not confirmed/.test(await p.textContent('[data-testid=detail-when]')), 'Ivy now Not confirmed on her page');
  ok((await extra('s7')).notConfirmed === true, 'notConfirmed in extra');
  // Zoe gets a time: leaves Waiting
  await tab('Students'); await p.locator('[data-testid=waiting] >> text=Zoe Sample').first().click(); await p.waitForTimeout(300);
  ok(/Waiting: no lesson time yet/.test(await p.textContent('[data-testid=detail-when]')), 'Zoe page says Waiting');
  await p.click('[data-testid=detail-edit]'); await p.selectOption('[data-testid=sm-day1]', 'Thursday'); await p.click('button:has-text("Save")'); await p.waitForTimeout(500);
  await tab('Students'); ok(!(await p.isVisible('[data-testid=waiting]')), 'Waiting gone once Zoe has a time');

  // 9. Today menu at 1 Mar: can't come from Today
  await tab('Today'); await p.locator('[data-lesson-row]:has-text("Mia T") [data-testid=today-change]').click(); await p.waitForSelector('[data-testid=slot-menu]');
  await shot('15-today-menu'); await p.click('[data-testid=sm-cant]'); await p.waitForTimeout(300);
  ok(await p.locator('[data-lesson-row]:has-text("Mia T")').getAttribute('data-sx') === 'cant', "Today: Mia T can't come, red");
  ok(!(await p.$$eval('[data-testid=name-chip]', e => e.map(x => x.textContent))).some(t => t.startsWith('Mia T4')), 'chip for Mia T leaves Today');
  await shot('16-today-cant');

  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, 'no sideways scroll ' + sx);
  ok(errs.length === 0, 'no page errors ' + JSON.stringify(errs));
  console.log(fails.length ? 'FAILS ' + fails.length : 'ALL OK'); await b.close();
})();
