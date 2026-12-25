// a contact sheet of the baked book pictures of the posture chapter, as they are in a build
const pw = require('playwright'); const { mk } = require('../lad.js');
(async () => { const b = await pw.chromium.launch(); const { ctx, p, errs } = await mk(b, 1280); await p.goto('http://pb.test/drills.html'); await p.waitForTimeout(3500);
  const html = await p.evaluate(() => { const names = Object.keys(PB_ART).filter(k => !/^rabbit|^tune-|^keys-hand/.test(k)); return names.map(k => `<div style="display:inline-block;margin:3px;width:200px;vertical-align:top;font:11px sans-serif"><div>${k}</div><div style="background:#f6f6fb;height:150px;display:flex;align-items:center;justify-content:center">${PB_ART[k].replace('<svg ', '<svg style="max-width:196px;max-height:146px" ')}</div></div>`).join(''); });
  await p.setContent('<html><body style="margin:6px;background:#fff">' + html + '</body></html>'); await p.waitForTimeout(500);
  await p.screenshot({ path: `pen/art-${process.env.DIR}.png`, fullPage: true }); await ctx.close(); await b.close(); })();
