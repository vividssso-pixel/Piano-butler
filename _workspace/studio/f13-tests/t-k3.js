// Studio K3: a student with no lesson time yet gets no parents' lesson-change link (student page, invoice text).
// Made-up students only. node t-k3.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-k3.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const n = (p, sel) => p.locator(sel).count();
// the fake database has no rpc: pb_lesson_info answers, everything else says "not there" (as before a migration)
const rpc = () => { let v; Object.defineProperty(window, 'supabase', { configurable: true, get: () => v, set: (x) => { const c0 = x.createClient;
  v = { ...x, createClient: (...a) => { const c = c0(...a); window.__RPC = []; c.rpc = (name, args) => { window.__RPC.push(name + ':' + JSON.stringify(args || {}));
    return Promise.resolve(name === 'pb_lesson_info' ? { data: { ok: true }, error: null } : { data: null, error: { message: 'not in the fake' } }); }; return c; } }; } }); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();
  d.students = d.students.map(s => { const e = JSON.parse(s.extra); if (s.id === 's1' || s.id === 's6') e.mobile = '0400 000 000'; return { ...s, extra: JSON.stringify(e) }; });
  d.student_links = [ { id: 'l1', student_id: 's1', token: 'tok1aaaa', active: true, display_name: 'Mia' }, { id: 'l6', student_id: 's6', token: 'tok6zzzz', active: true, display_name: 'Zoe' } ];
  const { p, errs } = await open(b, file, { w: W, db: d, studio: { ...studio, drillsOn: true }, init: [rpc] });
  const student = async (name) => {
    await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(500);
    await p.click('button:has-text("All students")').catch(() => {}); await p.waitForTimeout(300);
    await p.locator('text=' + name).first().click(); await p.waitForTimeout(700);
    await p.locator('summary:has-text("More")').first().evaluate(e => { e.parentElement.open = true; e.parentElement.dispatchEvent(new Event('toggle')); }).catch(() => {}); await p.waitForTimeout(400);
    const det = p.locator('[data-testid=more-link]'); if (await det.count()) { await det.evaluate(e => { e.open = true; }); await p.waitForTimeout(700); }
  };
  await student('Zoe Sample');
  ok(await n(p, '[data-testid=lesson-link-notime]') === 1, 'Zoe (no lesson time): the line instead of the link');
  ok(await n(p, '[data-testid=lesson-link-copy], [data-testid=lesson-link-msg]') === 0, 'Zoe: no Copy link / Copy message');
  ok(!(await p.content()).includes('lesson.html#k=tok6zzzz'), 'Zoe: her lesson-change address is nowhere on the page');
  ok(!(await p.evaluate(() => window.__RPC.join(' '))).includes('tok6zzzz'), 'Zoe: pb_lesson_info not asked for her token');
  await p.locator('[data-testid=lesson-link]').scrollIntoViewIfNeeded(); await p.locator('[data-testid=lesson-link]').screenshot({ path: `k3-zoe-${W}.png` });
  const sw1 = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  await student('Mia R');
  ok(await n(p, '[data-testid=lesson-link-copy]') === 1 && await n(p, '[data-testid=lesson-link-notime]') === 0, 'Mia (Monday 3:30 pm): the link and its buttons as before');
  ok(await p.inputValue('[aria-label="Lesson changes link"]').then(v => v.endsWith('lesson.html#k=tok1aaaa')), 'Mia: her address in the box');
  await p.locator('[data-testid=lesson-link]').scrollIntoViewIfNeeded(); await p.locator('[data-testid=lesson-link]').screenshot({ path: `k3-mia-${W}.png` });
  const sw2 = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  // Fees: Mia's invoice text keeps the link
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(600);
  const href = async (sid) => { const a = p.locator(`[data-testid=fee-row][data-student=${sid}] [data-testid=fee-text]`); return (await a.count()) ? decodeURIComponent(await a.first().getAttribute('href')) : null; };
  const hm = await href('s1'); ok(hm && hm.includes('lesson.html#k=tok1aaaa'), "Mia's invoice text: the online-lesson sentence with her link");
  const hz = await href('s6'); ok(hz === null || !hz.includes('lesson.html'), "Zoe's invoice text: no link (" + (hz === null ? 'no invoice to send: no lessons' : 'invoice without link') + ')');
  ok(sw1 <= 0 && sw2 <= 0, 'no sideways scroll (' + sw1 + ', ' + sw2 + ')');
  ok(errs.length === 0, 'no page errors ' + errs.slice(0, 3).join(' | '));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
