// Studio K2: "Practice and drills" off by default hides the drills-linked parts; on shows them again. Made-up students only.
//   node t-k2.js <file> <width>
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
const file = process.argv[2] || 'td-k2.html', W = +(process.argv[3] || 1280);
const fails = [], ok = (c, m) => { if (!c) fails.push(m); console.log((c ? 'OK   ' : 'FAIL ') + m); };
const n = (p, sel) => p.locator(sel).count();
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d = db();   // no student link: the linked panels call RPCs the fake database does not have
  const { p, errs } = await open(b, file, { w: W, db: d, studio });
  const check = async (on, tag) => {
    await p.click('.pb-tab:has-text("Today")'); await p.waitForTimeout(500);
    ok((await n(p, '.pb-mat:visible, .pb-mat-m:visible')) === (on ? 1 : 0), tag + ' Lesson materials link ' + (on ? 'shown' : 'hidden'));
    await p.click('.pb-tab:has-text("Students")'); await p.waitForTimeout(500);
    await p.click('button:has-text("All students")').catch(() => {}); await p.waitForTimeout(300);
    ok((await n(p, '[data-testid=card-last]')) >= 7, tag + ' cards keep the last lesson');
    ok((await n(p, '[data-testid=card-days], [data-testid=card-nolink], [data-testid=card-hw]')) === (on ? 7 : 0), tag + ' practice / homework / "no student link" tiles ' + (on ? 'shown' : 'hidden'));
    const sw1 = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    if (!on) await p.screenshot({ path: `k2-students-off-${W}.png` });
    await p.locator('text=Mia R').first().click(); await p.waitForTimeout(700); await p.screenshot({ path: 'k2-dbg-' + (on?'on':'off') + '.png' });
    ok((await n(p, '[data-testid=detail-log]')) >= 1, tag + ' student page: + Log lesson');
    ok((await n(p, '[data-testid=start-lesson]')) === (on ? 1 : 0), tag + ' Start lesson with the materials ' + (on ? 'shown' : 'hidden'));
    ok((await n(p, '[data-testid=link-strip-copy], [data-testid=link-strip-make]')) === (on ? 1 : 0), tag + ' Copy link / Make a link ' + (on ? 'shown' : 'hidden'));
    ok((await n(p, '[data-testid=more-link]')) === (on ? 1 : 0), tag + ' Student link settings ' + (on ? 'shown' : 'hidden'));
    ok((await n(p, '[data-testid=more-practice], [data-testid=more-drills], [data-testid=more-checks]')) === 0, tag + ' practice, drill progress, chapter checks not shown (no link)');
    ok((await n(p, '[data-testid=last-lesson]')) === 1 && (await n(p, '[data-testid=detail-fees]')) === 1, tag + ' last lesson and fees card stay');
    if (!on) await p.screenshot({ path: `k2-detail-off-${W}.png`, fullPage: true });
    const sw2 = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    ok(sw1 <= 0 && sw2 <= 0, tag + ' no sideways scroll (' + sw1 + ', ' + sw2 + ')');
  };
  await check(false, 'OFF (default):');
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(500);
  await p.click('[data-testid=fees-tab-settings]'); await p.waitForTimeout(500);
  ok((await n(p, '[data-testid=drills-switch]')) === 1 && !(await p.isChecked('[data-testid=drills-on]')), 'Settings: the switch, off');
  await p.locator('[data-testid=drills-switch]').scrollIntoViewIfNeeded(); await p.screenshot({ path: `k2-switch-${W}.png` });
  await p.click('[data-testid=drills-on]'); await p.waitForTimeout(500);
  ok(await p.evaluate(() => window.__STUDIO && window.__STUDIO.drillsOn === true) && await p.isChecked('[data-testid=drills-on]'), 'switch on: saved in the account settings');
  ok(await p.evaluate(() => window.__STUDIO.business === 'Sample Studio' && window.__STUDIO.bsb === '000-000'), 'switch on: the studio details are kept');
  await check(true, 'ON:');
  // saving the studio details after the switch keeps it on
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(400); await p.click('[data-testid=fees-tab-settings]'); await p.waitForTimeout(400);
  const saveBtn = p.locator('[data-testid=studio-details] button:has-text("Save")').first();
  if (await saveBtn.count()) { await saveBtn.click(); await p.waitForTimeout(400); }
  ok(await p.evaluate(() => window.__STUDIO.drillsOn === true), 'Save in Studio details keeps the switch on');
  await p.click('.pb-tab:has-text("Fees")'); await p.waitForTimeout(400); await p.click('[data-testid=fees-tab-settings]'); await p.waitForTimeout(400);
  await p.click('[data-testid=drills-on]'); await p.waitForTimeout(500);
  ok(await p.evaluate(() => window.__STUDIO.drillsOn === false), 'switch off again: saved');
  await check(false, 'OFF again:');
  // another device / a new visit: the account already holds drillsOn true
  const o2 = await open(b, file, { w: W, db: db(), studio: { ...studio, drillsOn: true } });
  const p0 = p; await (async (p) => { await p.waitForTimeout(600); ok((await n(p, '.pb-mat:visible, .pb-mat-m:visible')) === 1, 'saved ON on a new visit: Lesson materials shown');
    await p.click('[data-testid=fees-tab-settings]').catch(() => {}); })(o2.p);
  ok(o2.errs.length === 0, 'new visit: no page errors ' + o2.errs.slice(0, 2).join(' | '));
  ok(errs.length === 0, 'no page errors ' + errs.slice(0, 3).join(' | '));
  console.log(fails.length ? 'FAILED ' + fails.length : 'ALL OK'); await b.close();
})();
