// Studio F12 checks (fitting times, part A) with made-up students. node t-f12.js <file> <width> [shotdir]
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots12/t' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
function data() {
  const d = db();
  const set = (id, avail) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); e.avail = avail; r.extra = JSON.stringify(e); };
  const cells = (day, a, b) => { const o = []; for (let m = a; m < b; m += 30) o.push(day + ' ' + String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0')); return o; };
  // Zoe (Waiting, 45 min): Tue 4-6 pm, Thu 3-5 pm; 1st Thu 3:00, 2nd Tue 5:00 (Leo has Tue 5:00-5:30)
  set('s6', { cells: [...cells('Tuesday', 960, 1080), ...cells('Thursday', 900, 1020)], pref: [{ day: 'Thursday', time: '15:00' }, { day: 'Tuesday', time: '17:00' }], note: 'Not Fridays', at: '2027-02-20' });
  // Noah (Not confirmed, Mon 5:00 30 min): Mon 5-6 pm, Wed 4-5:30 pm (Ava has Wed 4:30-5:30); 1st Mon 5:00 (his own lesson)
  set('s5', { cells: [...cells('Monday', 1020, 1080), ...cells('Wednesday', 960, 1050)], pref: [{ day: 'Monday', time: '17:00' }], note: '', at: '2027-02-20' });
  return d;
}
(async () => {
  const b = await chromium.launch();
  const { p, errs } = await open(b, file, { db: data(), studio, w: W, h: 900, now: '2027-03-01T09:00:00', dsf: W < 600 ? 2 : 1 });
  const shot = async (n, full) => p.screenshot({ path: `${OUT}/${n}.png`, fullPage: !!full });
  const tab = async (t) => { await p.click(`.pb-tab:has-text("${t}")`); await p.waitForTimeout(500); };
  const extra = (id) => p.evaluate(id => JSON.parse(window.__DB.students.find(r => r.id === id).extra || '{}'), id);
  const segs = (id, day) => p.$$eval(`[data-day-col=${day}] [data-fit-seg=${id}]`, e => e.map(x => x.dataset.from + '-' + x.dataset.to + ':' + x.dataset.free));
  const clickAt = async (day, sel, plusMin = 0) => { // click the column at the top of a known overlay element (overlay lets clicks through)
    const col = p.locator(`[data-day-col=${day}]`); await col.scrollIntoViewIfNeeded();
    await p.evaluate(d => { const box = document.querySelector('[data-testid=week-scroll]'), c = document.querySelector(`[data-day-col=${d}]`); box.scrollLeft += c.getBoundingClientRect().left - box.getBoundingClientRect().left - 52; }, day);
    const cb = await col.boundingBox(), eb = await p.locator(sel).first().boundingBox();
    await p.mouse.click(cb.x + 8, eb.y + 6 + plusMin * 80 / 60); await p.waitForTimeout(300); };

  await tab('Schedule');
  ok(await p.locator('[data-fit-seg]').count() === 0, 'no overlay until Fitting times is on');
  await p.click('[data-testid=fit-toggle]'); await p.waitForTimeout(300);
  ok(await p.locator('[data-testid=fit-panel]').count() === 1, 'Fitting times panel opens');
  const pressed = await p.$$eval('[data-testid=fit-chip][aria-pressed=true]', e => e.map(x => x.dataset.student).sort());
  ok(JSON.stringify(pressed) === '["s5","s6"]', 'opens with the Waiting and Not confirmed people who have times: ' + pressed);
  const order = await p.$$eval('[data-testid=fit-chip]', e => e.map(x => x.dataset.student));
  ok(order[0] === 's6' && order[1] === 's5', 'chips: Waiting first, then Not confirmed: ' + order.join(','));
  // overlay
  ok(JSON.stringify(await segs('s6', 'Tuesday')) === '["16:00-17:00:1","17:00-17:30:0","17:30-18:00:1"]', 'Zoe Tue: free 4-5, Leo 5-5:30 pale, free 5:30-6: ' + await segs('s6', 'Tuesday'));
  ok(JSON.stringify(await segs('s6', 'Thursday')) === '["15:00-17:00:1"]', 'Zoe Thu 3-5 free');
  ok(JSON.stringify(await segs('s5', 'Monday')) === '["17:00-18:00:1"]', "Noah Mon 5-6 free (his own lesson does not count against him)");
  ok(JSON.stringify(await segs('s5', 'Wednesday')) === '["16:00-16:30:1","16:30-17:30:0"]', 'Noah Wed: free 4-4:30, Ava 4:30-5:30 pale: ' + await segs('s5', 'Wednesday'));
  ok(await p.locator('[data-day-col=Thursday] [data-fit-pref=s6][data-rank="1"]').count() === 1 && await p.locator('[data-day-col=Tuesday] [data-fit-pref=s6][data-rank="2"]').count() === 1, "Zoe's 1st and 2nd choice numbers on Thu and Tue");
  const rowTxt = await p.textContent('[data-testid=fit-row][data-student=s6]');
  ok(/Tue 4:00 PM to 6:00 PM/.test(rowTxt) && /1st Thu 3:00 PM · 2nd Tue 5:00 PM/.test(rowTxt) && /Not Fridays/.test(rowTxt), 'panel row: ' + rowTxt);
  // lanes: two people side by side, not on top of each other
  const l1 = await p.locator('[data-day-col=Monday] [data-fit-seg=s5]').first().boundingBox(), cm = await p.locator('[data-day-col=Monday]').boundingBox();
  ok(l1.x > cm.x + cm.width / 2 - 2, "Noah's lane is the right half (Zoe, Waiting, is first)");
  await shot('01-schedule-fitting');

  // who could take Thu 3:00 (Zoe, 1st choice); Tue 5:00 (Zoe, clashes with Leo); Fri 3:00 (no one)
  await clickAt('Thursday', '[data-day-col=Thursday] [data-fit-seg=s6]');
  ok(await p.locator('[data-testid=fit-pick]').count() === 1, 'tap an empty time while fitting opens the list');
  let rows = await p.$$eval('[data-testid=fit-pick-row]', e => e.map(x => [x.dataset.student, x.dataset.rank, x.dataset.clash]));
  ok(JSON.stringify(rows) === '[["s6","1","0"]]', 'Thu 3:00 PM: Zoe, 1st choice, no clash: ' + JSON.stringify(rows));
  ok(/Thursday 3:00 PM/.test(await p.textContent('[data-testid=fit-pick]')), 'the list names the time');
  await shot('02-who-thu-3pm');
  await p.click('[data-testid=fit-pick] button:has-text("Close")'); await p.waitForTimeout(200);
  await clickAt('Tuesday', '[data-day-col=Tuesday] [data-fit-seg=s6]', 30);
  rows = await p.$$eval('[data-testid=fit-pick-row]', e => e.map(x => [x.dataset.student, x.dataset.rank, x.dataset.clash]));
  ok(JSON.stringify(rows) === '[["s6","0","1"]]', 'Tue 4:30 PM: Zoe (45 min) could come but runs into Leo: ' + JSON.stringify(rows));
  const pt = await p.textContent('[data-testid=fit-pick]');
  ok(/Tuesday 4:30 PM/.test(pt) && /Clashes with Leo 5:00 PM/.test(pt), 'names the lesson it runs into');
  await shot('02b-who-tue-430pm');
  await p.click('[data-testid=fit-pick] button:has-text("Close")'); await p.waitForTimeout(200);
  await clickAt('Tuesday', '[data-day-col=Tuesday] [data-fit-seg=s6]', 15);
  rows = await p.$$eval('[data-testid=fit-pick-row]', e => e.map(x => [x.dataset.student, x.dataset.rank, x.dataset.clash]));
  ok(JSON.stringify(rows) === '[["s6","0","0"]]', 'Tue 4:15 PM: Zoe fits (4:15-5:00): ' + JSON.stringify(rows));
  await p.click('[data-testid=fit-pick] button:has-text("Close")'); await p.waitForTimeout(200);
  await clickAt('Friday', '[data-day-col=Thursday] [data-fit-seg=s6]');
  ok(await p.locator('[data-testid=fit-pick-none]').count() === 1, 'Fri 3:00 PM: no one has marked it');
  // Add a lesson here → the usual new-lesson box at that time
  await p.click('[data-testid=fit-pick-add]'); await p.waitForTimeout(300);
  ok(await p.locator('button:has-text("One-off lesson")').count() >= 1 && await p.locator('[data-testid=fit-pick]').count() === 0, '"Add a lesson here" opens the usual new-lesson box');
  await p.mouse.click(4, 4); await p.waitForTimeout(250);

  // edit Zoe's times from the panel: drag Wed 9:00-10:00, 3rd choice Wed 9:00
  await p.click('[data-testid=fit-row][data-student=s6] [data-testid=fit-edit]'); await p.waitForSelector('[data-testid=avail-editor]');
  ok(await p.locator('[data-av][data-on="1"]').count() === 8, 'editor shows her 8 marked half-hours');
  await shot('03-editor');
  const c1 = await p.locator('[data-av="Wednesday 09:00"]').boundingBox(), c2 = await p.locator('[data-av="Wednesday 09:30"]').boundingBox();
  await p.mouse.move(c1.x + c1.width / 2, c1.y + c1.height / 2); await p.mouse.down();
  await p.mouse.move(c2.x + c2.width / 2, c2.y + c2.height / 2, { steps: 4 }); await p.mouse.up(); await p.waitForTimeout(100);
  ok(await p.locator('[data-av="Wednesday 09:00"][data-on="1"]').count() === 1 && await p.locator('[data-av="Wednesday 09:30"][data-on="1"]').count() === 1, 'drag paints two half-hours');
  await p.selectOption('[data-testid=av-pref-day-2]', 'Wednesday'); await p.selectOption('[data-testid=av-pref-time-2]', '09:00');
  await p.click('[data-testid=av-save]'); await p.waitForTimeout(400);
  let e6 = await extra('s6');
  ok(e6.avail.cells.length === 10 && e6.avail.cells.includes('Wednesday 09:00') && e6.avail.cells.includes('Wednesday 09:30'), 'saved in students.extra.avail (10 cells)');
  ok(e6.avail.pref.length === 3 && e6.avail.pref[2].day === 'Wednesday' && e6.avail.pref[2].time === '09:00' && e6.avail.note === 'Not Fridays', 'three choices and the note saved');
  ok(JSON.stringify(await segs('s6', 'Wednesday')) === '["09:00-10:00:1"]', 'the week now shows Zoe Wed 9-10 (grid grows to 9 am)');
  // tap a cell off, then Cancel: nothing saved
  await p.click('[data-testid=fit-row][data-student=s6] [data-testid=fit-edit]'); await p.waitForSelector('[data-testid=avail-editor]');
  await p.click('[data-av="Wednesday 09:30"]'); ok(await p.locator('[data-av="Wednesday 09:30"][data-on="0"]').count() === 1, 'a tap takes a half-hour off');
  await p.click('[data-testid=av-cancel]'); await p.waitForTimeout(200);
  ok((await extra('s6')).avail.cells.length === 10, 'Cancel keeps what was saved');
  // choosing and un-choosing people
  await p.click('[data-testid=fit-chip][data-student=s5]'); await p.waitForTimeout(200);
  ok(await p.locator('[data-fit-seg=s5]').count() === 0, 'un-choosing Noah takes his lane away');
  await p.click('[data-testid=fit-chip][data-student=s4]'); await p.waitForTimeout(200);
  ok(/No times yet/.test(await p.textContent('[data-testid=fit-row][data-student=s4]')), 'a chosen student with no times says so');
  // turning it off: an empty time is the usual new-lesson box again
  await p.click('[data-testid=fit-toggle]'); await p.waitForTimeout(200);
  ok(await p.locator('[data-fit-seg]').count() === 0 && await p.locator('[data-testid=fit-panel]').count() === 0, 'Close fitting times: overlay and panel gone');
  const col = p.locator('[data-day-col=Saturday]'); await col.scrollIntoViewIfNeeded(); const sb = await col.boundingBox();
  await p.mouse.click(sb.x + 20, sb.y + 30); await p.waitForTimeout(300);
  ok(await p.locator('[data-testid=fit-pick]').count() === 0 && await p.locator('button:has-text("One-off lesson")').count() >= 1, 'off: an empty time opens the usual new-lesson box');
  await p.mouse.click(4, 4); await p.waitForTimeout(250);

  // the student page
  await p.click('[data-testid=fit-toggle]'); await p.waitForTimeout(200);
  await clickAt('Thursday', '[data-day-col=Thursday] [data-fit-seg=s6]');
  await p.click('[data-testid=fit-pick-row][data-student=s6] button:has-text("Open")', { timeout: 5000 }); await p.waitForTimeout(500);
  const dt = await p.textContent('[data-testid=detail-avail]');
  ok(/Available: Sun|Available: .*Tue 4:00 PM to 6:00 PM/.test(dt) && /1st Thu 3:00 PM · 2nd Tue 5:00 PM · 3rd Wed 9:00 AM/.test(dt), 'student page: ' + dt);
  await p.locator('[data-testid=detail-avail]').scrollIntoViewIfNeeded(); await shot('04-student-page');
  await p.click('button:has-text("All students")'); await p.waitForTimeout(300);
  await p.click('button:has-text("Open") >> nth=1'); await p.waitForTimeout(400);   // Ivy (cards sorted by name: Ava, Ivy, ...)
  const nm = await p.textContent('h2');
  ok(/not marked/.test(await p.textContent('[data-testid=detail-avail]')), nm + ': "Available times: not marked"');
  await p.click('[data-testid=detail-avail-edit]'); await p.waitForSelector('[data-testid=avail-editor]');
  await p.click('[data-av="Saturday 10:00"]'); await p.click('[data-testid=av-save]'); await p.waitForTimeout(400);
  ok(/Available: Sat 10:00 AM to 10:30 AM/.test(await p.textContent('[data-testid=detail-avail]')), 'marked from the student page: ' + await p.textContent('[data-testid=detail-avail]'));
  const iv = await p.evaluate(() => window.__DB.students.find(r => r.name === 'Ivy Sample').extra);
  ok(JSON.parse(iv).avail.cells.join() === 'Saturday 10:00' && JSON.parse(iv).fee === 40, "Ivy's extra keeps her fee and gains the one cell");

  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  console.log('sideways scroll px:', sw);
  ok(errs.length === 0, 'no page errors ' + errs.join(' | '));
  console.log(fails.length ? `${fails.length} FAILED` : 'ALL OK'); await b.close(); process.exit(fails.length ? 1 : 0);
})();
