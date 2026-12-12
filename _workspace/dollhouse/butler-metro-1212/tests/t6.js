// The Butler's Metronome: balance inside the dial (her "비피엠, 숫자, 안단테, 초상화 발란스", Director's note 21:48). In the dial's own
// units (viewBox 300 wide, centre 150,150): the number's INK box (canvas glyph metrics in the loaded Playfair Display) against the
// centre; the gaps cameo / BPM / number / tempo word; the room left to the top and bottom ticks; cameo size in CSS px. node t6.js
const { openPage, chromium } = require('./t1.js');
(async () => { const b = await chromium.launch(); let bad = 0;
  for (const [w, h, tag] of [[390, 844, 'phone'], [1280, 1000, 'desktop']]) for (const bpm of [88, 120, 40, 208]) {
    const { ctx, p } = await openPage(b, w, h, { dsf: 2 });
    if (bpm !== 88) { for (let i = 0; i < Math.abs(bpm - 88); i++) await p.click(bpm > 88 ? '[data-testid=mt-plus]' : '[data-testid=mt-minus]'); await p.waitForTimeout(200); }
    const g = await p.evaluate(() => { const svg = document.querySelector('[data-testid=md-dial]'); const sc = svg.getBoundingClientRect().width / 300;
      const ink = (el) => { const cs = getComputedStyle(el); const c = document.createElement('canvas').getContext('2d');
        c.font = `${cs.fontStyle} ${cs.fontWeight} ${el.getAttribute('font-size')}px ${cs.fontFamily}`; const m = c.measureText(el.dataset.testid === 'md-bpm' ? el.textContent.replace(/\d/g, '8') : el.textContent);   // canvas ignores lining-nums (the page draws lining figures, all cap height): measure as 8s
        const y = +el.getAttribute('y'); return { top: y - m.actualBoundingBoxAscent, bot: y + m.actualBoundingBoxDescent, w: m.actualBoundingBoxLeft + m.actualBoundingBoxRight, fam: cs.fontFamily }; };
      const T = [...svg.querySelectorAll('text')]; const bpmL = ink(T[0]), num = ink(T[1]), term = T[2] ? ink(T[2]) : null;
      const cam = svg.querySelector('[data-testid=md-cameo]'); const camTop = +cam.getAttribute('y'), camBot = camTop + +cam.getAttribute('height');
      return { sc, cameoPx: +cam.getAttribute('width') * sc, numMid: (num.top + num.bot) / 2, numFam: num.fam, termFam: term && term.fam, numW: num.w,
        gapTopTick: camTop - (150 - 110), gapCamBpm: bpmL.top - camBot, gapBpmNum: num.top - bpmL.bot, gapNumTerm: term ? term.top - num.bot : null, gapTermBottomTick: term ? (150 + 110) - term.bot : (150 + 110) - num.bot }; });
    const ok = Math.abs(g.numMid - 150) <= 1.5 && g.gapTopTick >= 5 && g.gapCamBpm >= 4 && g.gapBpmNum >= 6 && (g.gapNumTerm === null || g.gapNumTerm >= 8) && g.gapTermBottomTick >= 30 && g.numW <= 200 && /Playfair/.test(g.numFam);
    if (!ok) bad++;
    console.log((ok ? 'OK   ' : 'FAIL ') + `${tag} ${bpm}: number ink centre ${g.numMid.toFixed(1)} (dial centre 150), width ${g.numW.toFixed(0)}; gaps: top ticks-cameo ${g.gapTopTick.toFixed(1)}, cameo-BPM ${g.gapCamBpm.toFixed(1)}, BPM-number ${g.gapBpmNum.toFixed(1)}, number-word ${g.gapNumTerm === null ? '-' : g.gapNumTerm.toFixed(1)}, word-bottom ticks ${g.gapTermBottomTick.toFixed(1)}; cameo ${g.cameoPx.toFixed(1)} px wide; fonts ${g.numFam} / ${g.termFam}`);
    if (bpm === 208 || bpm === 40 || bpm === 120) await p.screenshot({ path: `pics6-${tag}-${bpm}.png`, clip: await p.locator('[data-testid=md-dial]').boundingBox() });
    await ctx.close(); }
  console.log(bad ? 'SOME FAILED' : 'ALL OK'); await b.close(); })();
