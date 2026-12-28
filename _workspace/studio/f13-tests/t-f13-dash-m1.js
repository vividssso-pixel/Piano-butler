// Studio F13 checks on the dashboard (the families' own times from student_avail), made-up students. node t-f13-dash.js <file> <width> [shotdir]
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js'); const fs = require('fs');
const file = process.argv[2] || 'new.html', W = +(process.argv[3] || 1280), OUT = process.argv[4] || 'shots13/d' + W; fs.mkdirSync(OUT, { recursive: true });
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
function data(withTable) {
  const d = db();
  const set = (id, avail) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); e.avail = avail; r.extra = JSON.stringify(e); };
  set('s6', { cells: ['Tuesday 16:00', 'Tuesday 16:30'], pref: [], note: 'teacher note', at: '2027-02-20' });               // hers, older
  set('s5', { cells: ['Monday 17:00', 'Monday 17:30'], pref: [], note: '', at: '2027-02-28T09:00:00.000Z' });             // hers, newer
  if (withTable) d.student_avail = [
    { student_id: 's6', avail: { cells: ['Friday 16:30', 'Friday 17:00', 'Friday 17:30'], pref: [{ day: 'Friday', time: '16:30' }], note: 'After school only' }, updated_at: '2027-02-25T03:00:00.123+00:00' },
    { student_id: 's5', avail: { cells: ['Saturday 10:00'], pref: [], note: '' }, updated_at: '2027-02-25T03:00:00+00:00' },
    { student_id: 's7', avail: { cells: ['Thursday 18:00'], pref: [], note: '' }, updated_at: '2027-02-26T01:00:00+00:00' },   // Ivy: never marked by her
    { student_id: 'zz', avail: { cells: ['Monday 07:00'], pref: [], note: '' }, updated_at: '2027-02-26T01:00:00+00:00' },     // not on her list
  ];
  return d;
}
const studentPage = async (p, name) => {
  await p.click('.pb-tab:has-text("Students")').catch(() => {}); await p.waitForTimeout(300);
  await p.click('button:has-text("All students")').catch(() => {}); await p.waitForTimeout(300);
  const card = p.locator(`text=${name}`).first(); await card.click(); await p.waitForTimeout(400);
};
(async () => {
  const b = await chromium.launch({executablePath:'/usr/bin/google-chrome'});
  for (const withTable of [true, false]) {
    const { p, errs } = await open(b, file, { db: data(withTable), studio, w: W, h: 900, now: '2027-03-01T09:00:00', dsf: 1 });
    const studentsNow = () => p.evaluate(() => 1);
    await p.click('.pb-tab:has-text("Schedule")'); await p.waitForTimeout(400);
    await p.click('[data-testid=sched-part-times]'); await p.waitForTimeout(400);   // Studio M1: fitting times are the New times part
    const chip = async id => p.locator(`[data-testid=fit-chip][data-student=${id}]`).getAttribute('aria-pressed');
    if (withTable) {
      // Zoe (s6, Waiting): the family's newer save is used
      ok(await p.locator('[data-day-col=Friday] [data-fit-seg=s6]').count() >= 1 && await p.locator('[data-day-col=Tuesday] [data-fit-seg=s6]').count() === 0, 'Zoe: the family\'s Friday times, not her older Tuesday marking');
      // Noah (s5): her own marking is newer -> kept
      ok(await p.locator('[data-day-col=Monday] [data-fit-seg=s5]').count() >= 1 && await p.locator('[data-day-col=Saturday] [data-fit-seg=s5]').count() === 0, 'Noah: her newer marking kept over the family\'s older save');
      // Ivy: had no times; now has the family's
      ok(!/no times/.test(await p.textContent('[data-testid=fit-chip][data-student=s7]')), 'Ivy: the family\'s times count (chip no longer says "no times")');
    } else {
      ok(await p.locator('[data-day-col=Tuesday] [data-fit-seg=s6]').count() >= 1, 'no table: Zoe keeps her own marking (as before F13)');
      await p.click('[data-testid=fit-more]').catch(() => {}); await p.waitForTimeout(200);   // M4: families without times behind "+ N without times"
      ok(/no times/.test(await p.textContent('[data-testid=fit-chip][data-student=s7]')), 'no table: Ivy has no times (as before)');
    }
    await p.click('[data-testid=sched-part-week]'); await p.waitForTimeout(200);
    // the student page
    await p.click('[data-testid=sched-part-times]'); await p.waitForTimeout(300);
    await p.locator('[data-testid=fit-chip][data-student=s6]').first().scrollIntoViewIfNeeded();
    const edit = p.locator('[data-testid=fit-panel] button:has-text("Edit times")');
    if (withTable) {
      // open Zoe's page through the "who could take this time" list on Friday 4 pm
      const col = p.locator('[data-day-col=Friday]'); await col.scrollIntoViewIfNeeded();
      await p.evaluate(() => { const box = document.querySelector('[data-testid=week-scroll]'), c = document.querySelector('[data-day-col=Friday]'); if (box) box.scrollLeft += c.getBoundingClientRect().left - box.getBoundingClientRect().left - 40; });
      const cb = await col.boundingBox(), eb = await p.locator('[data-day-col=Friday] [data-fit-seg=s6]').first().boundingBox();
      await p.mouse.click(cb.x + 8, eb.y + 6); await p.waitForTimeout(300);
      ok(await p.locator('[data-testid=fit-pick-row][data-student=s6]').count() === 1, 'Fri 4:30 pm: Zoe listed as who could take it');
      await p.click('[data-testid=fit-pick-row][data-student=s6] button:has-text("Open")'); await p.waitForTimeout(500);
      const dt = await p.textContent('[data-testid=detail-avail]');
      ok(/Fri 4:30 PM to 6:00 PM/.test(dt) && /1st Fri 4:30 PM/.test(dt) && /from the family's page, 25 Feb/.test(dt) && /After school only/.test(dt), 'student page: ' + dt);
      await p.locator('[data-testid=detail-avail]').scrollIntoViewIfNeeded(); await p.screenshot({ path: `${OUT}/01-student-page-family.png` });
      // she edits: her save wins and is stored with the time of day
      await p.click('[data-testid=detail-avail-edit]'); await p.waitForSelector('[data-testid=avail-editor]');
      ok(await p.locator('[data-av][data-on="1"]').count() === 3 && await p.locator('[data-av="Friday 16:30"][data-on="1"]').count() === 1, 'editor opens with the family\'s cells');
      await p.click('[data-av="Saturday 10:00"]'); await p.click('[data-testid=av-save]'); await p.waitForTimeout(400);
      const e = await p.evaluate(() => JSON.parse(window.__DB.students.find(r => r.id === 's6').extra));
      ok(e.avail && e.avail.cells.length === 4 && /^\d{4}-\d\d-\d\dT/.test(e.avail.at) && !e.avail.from && e.fee === 50, 'her save: extra.avail with ISO time, not marked family, fee kept: ' + JSON.stringify(e.avail));
      ok(await p.locator('[data-testid=detail-avail-family]').count() === 0, 'after her edit: no "from the family\'s page"');
      ok(JSON.stringify(window_ = await p.evaluate(() => window.__DB.student_avail.map(r => r.student_id))) === '["s6","s5","s7","zz"]', 'the dashboard never writes student_avail');
    }
    ok(errs.length === 0, (withTable ? 'with' : 'without') + ' the table: no page errors ' + errs.join(' | '));
    const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); console.log('sideways', sw);
    await p.context().close();
  }
  await b.close();
  console.log(fails.length ? 'FAILED: ' + fails.length : 'ALL OK');
})();
