// No needle (her 12 Dec 20:27): the number and the word centred in the ring; pictures stopped / playing in English and Korean.
const { openPage, chromium } = require('./t1.js'); const fs = require('fs'); const OUT = process.argv[2] || 'pics5'; fs.mkdirSync(OUT, { recursive: true });
(async () => { const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  for (const [w, h, tag] of [[390, 844, 'phone'], [1280, 1000, 'desktop']]) {
    const { ctx, p } = await openPage(b, w, h, { dsf: 2 });
    for (const lang of ['en', 'ko']) {
      if (lang === 'ko') { await p.click('text=한국어'); await p.waitForTimeout(300); }
      const g = await p.evaluate(() => { const svg = document.querySelector('[data-testid=md-dial]'); const ring = svg.querySelector('[data-testid=md-ring]').getBoundingClientRect();
        const bx = s => { const r = svg.querySelector(s).getBoundingClientRect(); return { cx: r.x + r.width / 2, top: r.top, bottom: r.bottom }; };
        const texts = [...svg.querySelectorAll('text')].map(t => t.getBoundingClientRect());
        const top = Math.min(...texts.map(r => r.top)), bot = Math.max(...texts.map(r => r.bottom));
        return { rcx: ring.x + ring.width / 2, rcy: ring.y + ring.height / 2, rr: ring.width / 2, n: bx('[data-testid=md-bpm]'), term: svg.querySelector('[data-testid=md-term]') ? bx('[data-testid=md-term]') : null, top, bot, shapes: svg.querySelectorAll('line,rect,g,path,polygon').length, circles: svg.querySelectorAll('circle').length }; });
      const off = (g.top + g.bot) / 2 - g.rcy;
      console.log(tag, lang, 'number off centre x', (g.n.cx - g.rcx).toFixed(1), 'term x', g.term && (g.term.cx - g.rcx).toFixed(1), 'text block centre vs ring centre y', off.toFixed(1), 'of radius', g.rr.toFixed(0), 'other shapes', g.shapes, 'circles', g.circles);
      await p.screenshot({ path: `${OUT}/${tag}-${lang}-1-stopped.png` });
      await p.click('[data-testid=mt-go]'); for (let i = 0; i < 80; i++) { if (await p.evaluate(() => document.querySelectorAll('.md-dot.on').length === 1)) break; await p.waitForTimeout(15); }
      await p.waitForTimeout(30); await p.screenshot({ path: `${OUT}/${tag}-${lang}-2-playing.png` });
      // watch the dots for 3 s at 88: lit dot index sequence
      const seq = await p.evaluate(async () => { const s = []; for (let i = 0; i < 60; i++) { const on = [...document.querySelectorAll('.md-dot')].findIndex(d => d.classList.contains('on')); if (s[s.length - 1] !== on) s.push(on); await new Promise(r => setTimeout(r, 50)); } return s; });
      console.log(tag, lang, 'lit dot sequence over 3 s', seq.join(' '));
      await p.click('[data-testid=mt-go]'); await p.waitForTimeout(200);
      if (lang === 'en') { await p.click('[data-testid=mt-pill-beat]'); await p.waitForTimeout(250); await p.screenshot({ path: `${OUT}/${tag}-en-3-menu-beat.png` }); await p.keyboard.press('Escape'); await p.waitForTimeout(150); }
    }
    await ctx.close(); }
  await b.close(); })();
