// Studio M6: Schedule › Confirm, the next term family by family. Made-up students. node t-m6.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-m6.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const n = (p, sel) => p.locator(sel).count();
const clip = () => { window.__CLIP = []; Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: (t) => { window.__CLIP.push(t); return Promise.resolve(); } } }); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  const ex = (id) => JSON.parse(d.students.find(s => s.id === id).extra), put = (id, o) => { const s = d.students.find(x => x.id === id); s.extra = JSON.stringify({ ...JSON.parse(s.extra), ...o }); };
  d.students.push({ ...d.students[0], id: 's9', name: 'Test (me)', lesson_time: '00:00', lesson_dur: 30, extra: JSON.stringify({ test: true, startDate: '2026-11-01' }) });
  put('s1', { mobile: '0400 000 001', payer: 'Parent R' });
  put('s7', { confirm: { '2027-T1': { st: 'move', at: '2027-01-02', asked: '2027-01-02' } }, notConfirmed: true,
              avail: { cells: ['Thursday 16:00', 'Thursday 16:30'], pref: [], note: '', at: '2027-01-04T02:00:00Z', from: 'family' } });
  put('s4', { confirm: { '2027-T1': { st: 'move', at: '2027-01-01', asked: '2027-01-01' } }, notConfirmed: true });
  d.lesson_overrides = [{ id: 'v1', user_id: 'u1', student_id: 's7', slot_idx: 1, week_key: null, from_week: '2027-01-25', day: 'Thursday', time: '16:00' }];
  d.student_links = ['s1', 's2', 's3', 's4', 's5', 's7'].map((id, i) => ({ student_id: id, token: 'tok' + i + 'x'.repeat(30), active: true }));
  d.time_offers = [
    { id: 'o1', student_id: 's3', teacher_id: 'u1', day: 'Tuesday', time: '17:30', minutes: 30, from_date: '2027-01-28', status: 'sent', done: false, created_at: '2027-01-03T00:00:00Z' },
    { id: 'o2', student_id: 's4', teacher_id: 'u1', day: 'Thursday', time: '17:00', minutes: 60, from_date: '2027-01-28', status: 'yes', done: false, answered_at: '2027-01-04T00:00:00Z', created_at: '2027-01-03T00:00:00Z' }];
  const { p, errs } = await open(b, file, { w: W, h: 900, db: d, studio, now: '2027-01-05T09:00:00', dsf: 1, init: [clip] });
  await p.waitForTimeout(700);
  await p.click('text=Schedule >> nth=0').catch(() => {}); await p.waitForTimeout(400);
  await p.click('[data-testid=sched-part-confirm]'); await p.waitForTimeout(700);
  ok(await n(p, '[data-testid=confirm]') === 1 && await n(p, '.pb-week, [data-testid=fit-list]') === 0, 'Confirm shows its own view, not the Week');
  const def = W >= 640 ? 'cal' : 'list';
  ok(await p.getAttribute('[data-testid=cf-view-' + def + ']', 'aria-selected') === 'true', 'opens on ' + def + ' at ' + W);
  if (def === 'list') await p.click('[data-testid=cf-view-cal]'), await p.waitForTimeout(400);
  const blocks = await p.$$eval('[data-testid=cf-cal-block]', x => x.map(e => [e.dataset.student, e.dataset.group, e.closest('[data-testid=cf-cal] > div > div') ? 1 : 0]));
  ok(blocks.length === 6 && !blocks.some(b => b[0] === 's6') && await n(p, '[data-testid=cf-notime-chip]') === 2, 'calendar: 6 lessons; Zoe (no time) and the test student as chips below ' + JSON.stringify(blocks));
  const ivyDay = await p.evaluate(() => { const b = document.querySelector('[data-testid=cf-cal-block][data-student=s7]'); const col = b.parentElement, cols = [...col.parentElement.children]; const i = cols.indexOf(col); const ndays = cols.length / 2 - 1; return cols[i - ndays - 1] ? cols[i - ndays - 1].textContent : ''; });
  ok(ivyDay === 'Thu', 'Ivy sits on Thursday (her move from the term\'s first week): ' + ivyDay);
  ok(!/12am/.test(await p.textContent('[data-testid=cf-cal]')), 'the test student at 12 am does not stretch the day');
  const cg = await p.$$eval('[data-testid=cf-cal-block]', x => Object.fromEntries(x.map(e => [e.dataset.student, e.dataset.group])));
  ok(cg.s4 === 'set' && cg.s3 === 'wait' && cg.s1 === 'check', 'blocks coloured by group ' + JSON.stringify(cg));
  await p.click('[data-testid=cf-cal-block][data-student=s1]'); await p.waitForTimeout(300);
  ok(await n(p, '[data-testid=cf-picked] [data-testid=cf-row][data-student=s1]') === 1, 'tap a lesson: its row opens with the buttons');
  await p.screenshot({ path: `m6-cal-${W}.png`, fullPage: true });
  await p.click('[data-testid=cf-picked] [data-testid=cf-keep]'); await p.waitForTimeout(500);
  ok(await p.getAttribute('[data-testid=cf-cal-block][data-student=s1]', 'data-group') === 'ok', 'Keeps time from the calendar: the block turns Confirmed');
  await p.click('[data-testid=cf-picked] [data-testid=cf-undo]'); await p.waitForTimeout(500);
  ok(await p.getAttribute('[data-testid=cf-cal-block][data-student=s1]', 'data-group') === 'check', 'Undo: back to To check');
  const swc = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(swc <= 0, 'calendar: no sideways scroll of the page (it scrolls inside its card)');
  await p.click('[data-testid=cf-view-list]'); await p.waitForTimeout(400);
  ok(/Term 1, 2027 · starts Thursday 28 January/.test(await p.textContent('[data-testid=cf-title]')), 'title: Term 1, 2027 · starts Thursday 28 January');
  const grp = async () => p.$$eval('[data-testid=cf-row]', x => Object.fromEntries(x.map(e => [e.dataset.student, e.dataset.group])));
  let g = await grp();
  ok(g.s6 === 'contact' && g.s4 === 'set' && g.s7 === 'set' && g.s1 === 'check' && g.s2 === 'check' && g.s5 === 'check' && g.s3 === 'wait', 'start: Zoe contact; Ava, Ivy ready; Mia R, Mia T, Noah to check; Leo waiting ' + JSON.stringify(g));
  ok(/0 of 7/.test(await p.textContent('[data-testid=cf-progress]')), 'progress 0 of 7');
  const line = async (id) => p.textContent(`[data-testid=cf-row][data-student=${id}] [data-testid=cf-line]`);
  ok(/Offered Tuesdays 5:30 pm: waiting/.test(await line('s3')), 'Leo: "Offered Tuesdays 5:30 pm: waiting for their answer"');
  ok(/Said yes to Thursdays 5 pm from 28 Jan/.test(await line('s4')), 'Ava: "Said yes to Thursdays 5 pm from 28 Jan"');
  ok(/Must move · their free times are in \(4 Jan\)/.test(await line('s7')), 'Ivy: must move, her free times are in (4 Jan)');
  ok(/Thu 4 pm/.test(await p.textContent('[data-testid=cf-row][data-student=s7] [data-testid=cf-time]')), 'Ivy: shows Thu 4 pm, her time from the term\'s first week (a from-this-week move)');
  ok(/Marked not confirmed/.test(await line('s5')), 'Noah: marked not confirmed');
  ok(/Parent R · 0400 000 001/.test(await p.textContent('[data-testid=cf-row][data-student=s1]')), 'Mia R: contact shown');
  const kHref = await p.getAttribute('[data-testid=cf-row][data-student=s1] [data-testid=cf-text-keep]', 'href');
  ok(kHref && /^sms:0400000001\?&body=/.test(kHref) && /stays%20on%20Mondays%20at%203%3A30%20pm/.test(kHref) && /%26times/.test(kHref), 'Mia R: "Text to ask" says her time stays and carries the times link');
  await p.screenshot({ path: `m6-confirm-${W}.png`, fullPage: true });
  // Mia R keeps her time
  await p.click('[data-testid=cf-row][data-student=s1] [data-testid=cf-keep]'); await p.waitForTimeout(500);
  ok(ex2(await p.evaluate(() => window.__DB.students.find(x => x.id === 's1').extra)).confirm['2027-T1'].st === 'keep', 'Keeps time: saved for Term 1');
  g = await grp(); ok(g.s1 === undefined, 'Confirmed is folded: Mia R out of sight');
  ok(/1 of 7/.test(await p.textContent('[data-testid=cf-progress]')), 'progress 1 of 7');
  await p.click('[data-testid=cf-ok-toggle]'); await p.waitForTimeout(300); g = await grp();
  ok(g.s1 === 'ok', 'Show: Mia R confirmed');
  // Mia T must move -> contact -> copy -> waiting
  await p.click('[data-testid=cf-row][data-student=s2] [data-testid=cf-move]'); await p.waitForTimeout(500);
  let x2 = ex2(await p.evaluate(() => window.__DB.students.find(x => x.id === 's2').extra));
  g = await grp(); ok(g.s2 === 'contact' && x2.notConfirmed === true && x2.confirm['2027-T1'].st === 'move', 'Must move: Contact, and not confirmed (dashed on the Week)');
  await p.click('[data-testid=cf-row][data-student=s2] [data-testid=cf-copy-times]'); await p.waitForTimeout(500);
  const c = await p.evaluate(() => window.__CLIP);
  ok(c.length && /lesson\.html#k=tok1x+&times/.test(c[0]) && /needs a new time/.test(c[0]) && /Term 1, 2027/.test(c[0]), 'Copy message: says the time must change, with her link');
  
  g = await grp(); ok(g.s2 === 'contact', 'copying alone does not mark her asked');
  await p.click('[data-testid=cf-row][data-student=s2] [data-testid=cf-asked]'); await p.waitForTimeout(500);
  g = await grp(); ok(g.s2 === 'wait' && /asked for free times on 5 Jan/.test(await line('s2')), 'Asked ✓: Waiting, "asked for free times on 5 Jan"');
  await p.click('[data-testid=cf-row][data-student=s5] [data-testid=cf-keep]'); await p.waitForTimeout(400);
  ok(ex2(await p.evaluate(() => window.__DB.students.find(x => x.id === 's5').extra)).notConfirmed !== true, 'Noah keeps: not confirmed off');
  await p.click('[data-testid=cf-row][data-student=s5] [data-testid=cf-undo]'); await p.waitForTimeout(400);
  ok(ex2(await p.evaluate(() => window.__DB.students.find(x => x.id === 's5').extra)).notConfirmed === true, 'Undo Keeps time: "not confirmed" back on');
  // Zoe: no link -> make it -> copy
  await p.click('[data-testid=cf-row][data-student=s6] [data-testid=cf-make]'); await p.waitForTimeout(600);
  ok(await n(p, '[data-testid=cf-row][data-student=s6] [data-testid=cf-copy-times]') === 1, 'Zoe: link made, message ready');
  // Ava: open New times
  await p.click('[data-testid=cf-row][data-student=s4] [data-testid=cf-go-times]'); await p.waitForTimeout(600);
  ok(await p.getAttribute('[data-testid=sched-part-times]', 'aria-selected') === 'true', 'Open New times › goes to New times');
  await p.click('[data-testid=offers-inbox-apply]'); await p.waitForTimeout(700);
  await p.click('[data-testid=sched-part-confirm]'); await p.waitForTimeout(700);
  await p.click('[data-testid=cf-ok-toggle]').catch(() => {}); await p.waitForTimeout(300);
  g = await grp(); ok(g.s4 === 'ok' && /Moved to Thursdays 5 pm from 28 Jan/.test(await line('s4')), 'Ava: after setting her Yes, Confirmed "Moved to Thursdays 5 pm from 28 Jan"');
  await p.click('[data-testid=sched-part-times]'); await p.waitForTimeout(500);
  // phone: the four parts fit
  const parts = await p.$$eval('[data-testid=sched-parts] button', x => x.map(e => e.scrollWidth - e.clientWidth));
  ok(parts.length === 4 && parts.every(v => v <= 1), 'four parts, none cut ' + parts.join(','));
  await p.click('[data-testid=sched-part-confirm]'); await p.waitForTimeout(500);
  const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw <= 0 && errs.length === 0, 'no sideways scroll, no page errors ' + errs.slice(0, 2).join('|'));
  await p.screenshot({ path: `m6-confirm2-${W}.png`, fullPage: true });
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
function ex2(s) { return JSON.parse(s || '{}'); }
