const { openPage, pw } = require('./open.js');
const lum = c => { const m = c.match(/[\d.]+/g).map(Number); const f = v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055,2.4); }; return 0.2126*f(m[0])+0.7152*f(m[1])+0.0722*f(m[2]); };
const cr = (a,b) => { const x=lum(a), y=lum(b); return +((Math.max(x,y)+0.05)/(Math.min(x,y)+0.05)).toFixed(2); };
(async () => { const b = await pw.chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const res = {};
 for (const [dir, tag] of [['/home/claude/mw/b0','before'],['/home/claude/mw/b1','after']])
 for (const lang of ['en','ko']) for (const w of [320,390,412,1280]) {
  const init = lang==='ko' ? "try{localStorage.setItem('pb_metro_lang_v1','ko')}catch(e){}" : undefined;
  const { ctx, p, errs } = await openPage(b, dir, w, 1000, { init, dsf: 2, touch: w<500, mobile: w<500 });
  const card = await p.$('[data-testid=md-card]');
  const n = `${tag}-${lang}-${w}`;
  await card.screenshot({ path: `pics/${n}-stopped.png` });
  await p.click('[data-testid=mt-go]'); await p.waitForTimeout(700);
  await card.screenshot({ path: `pics/${n}-playing.png` });
  const info = await p.evaluate(() => { const c = document.querySelector('[data-testid=md-card]'), cs = getComputedStyle(c);
    const face = document.querySelector('[data-testid=md-dial] circle:not([data-testid])'); const btn = getComputedStyle(document.querySelector('[data-testid=mt-tap]'));
    const hint = document.querySelector('[data-testid=md-hint]'); const dl = document.querySelector('.md-dl'); const on = document.querySelector('.md-dot.on');
    return { bg: cs.backgroundColor, border: cs.border, radius: cs.borderRadius, face: [...document.querySelectorAll('[data-testid=md-dial] circle')].map(e=>e.getAttribute('fill')).join(','), btnColor: btn.color, btnBorder: btn.borderTopColor,
      hint: hint ? getComputedStyle(hint).color : null, dl: dl ? getComputedStyle(dl).color : null, dotOn: on ? getComputedStyle(on).backgroundColor : null,
      playing: document.querySelector('[data-testid=mt-go]').getAttribute('aria-pressed'), sideways: document.documentElement.scrollWidth - innerWidth, hintText: hint && hint.textContent }; });
  await p.click('[data-testid=mt-go]');
  info.c_btn = cr(info.btnColor, info.bg); info.c_hint = info.hint && cr(info.hint, info.bg); info.c_dl = info.dl && cr(info.dl, info.bg); info.c_dot = info.dotOn && cr(info.dotOn, info.bg);
  info.errs = errs; res[n] = info; await ctx.close(); }
 for (const k in res) console.log(k, JSON.stringify(res[k])); await b.close(); })();
