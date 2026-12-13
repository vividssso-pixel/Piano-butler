const { openPage, pw } = require('./open.js');
(async () => { const b = await pw.chromium.launch(); const P = '/home/claude/m/t/pics/';
 const card = async (p, f) => { const e = await p.$('[data-testid=md-card]'); await e.screenshot({ path: P + f }); };
 for (const [dir, tag] of [['/home/claude/m/b0','before'],['/home/claude/m/b1','after']]) {
   const { ctx, p } = await openPage(b, dir, 412, 915, { dsf: 2, touch: true }); await card(p, `01-412-${tag}.png`); await ctx.close(); }
 { const { ctx, p } = await openPage(b, '/home/claude/m/b1', 412, 915, { dsf: 2 }); const r = await (await p.$('[data-testid=md-dial]')).boundingBox();
   await p.mouse.move(r.x+r.width/2, r.y+r.height/2); await p.mouse.down(); for (let i=1;i<=12;i++) await p.mouse.move(r.x+r.width/2, r.y+r.height/2 - i*6);
   await card(p, '02-412-after-while-dragging-up.png'); await p.mouse.up(); await p.waitForTimeout(100); await card(p, '03-412-after-first-drag-line-gone.png'); await ctx.close(); }
 { const { ctx, p } = await openPage(b, '/home/claude/m/b1', 412, 915, { dsf: 2, init: "try{localStorage.setItem('pb_metro_lang_v1','ko')}catch(e){}" }); await card(p, '04-412-after-korean.png'); await ctx.close(); }
 for (const w of [320, 360, 390]) { const { ctx, p } = await openPage(b, '/home/claude/m/b1', w, 800, { dsf: 2 }); await card(p, `05-${w}-after.png`); await ctx.close(); }
 { const { ctx, p } = await openPage(b, '/home/claude/m/b1', 1280, 900, { dsf: 1 }); await p.screenshot({ path: P + '06-1280-after.png' }); await ctx.close(); }
 { const { ctx, p } = await openPage(b, '/home/claude/m/b0', 360, 800, { dsf: 2 }); await card(p, '05-360-before.png'); await ctx.close(); }
 await b.close(); })();
