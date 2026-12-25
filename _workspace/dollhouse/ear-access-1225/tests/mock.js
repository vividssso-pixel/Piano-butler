const pw = require('playwright'); const {mk} = require('../lad.js'); const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const GR = (process.env.GR || 'Prelim,Grade 1,Grade 2,Grade 3,Grade 4,Grade 5,Grade 6,Grade 7,Grade 8').split(','); const W = +(process.env.W || 390);
const bad = []; const ck = (ok, msg) => { if (!ok) { bad.push(msg); console.log('BAD ' + msg); } };
(async () => { const b = await pw.chromium.launch(); const { p, errs } = await mk(b, W); await p.setViewportSize({width:W,height:760}); await p.addInitScript(()=>{localStorage.setItem('pb_link_token_v1','a'.repeat(40));localStorage.setItem('pb_link_name_v1','Test')});
  await p.goto('http://pb.test/ear-training/'); await p.waitForSelector('[data-ear-home]', { timeout: 60000 }); await sleep(500);
  const M = '[data-aural="mock"] ', NX = '[data-mock-next]';
  const logOf = async (g) => p.evaluate((g) => { const o = JSON.parse(localStorage.getItem('pb_aural_v1') || '{}'); return (o[g] && o[g].tests) || {}; }, g);
  const tapRun = async (goSel) => { await p.evaluate(() => { PL_LIVE = null; }); await p.click(M + goSel); await sleep(300);
    const info = await p.evaluate(() => PL_LIVE && PL_LIVE.want ? { want: PL_LIVE.want } : null); if (!info) return 'no run';
    for (const w of info.want) { const wait = (w - (await p.evaluate(() => PL_LIVE ? PL_LIVE.now() : 0))) * 1000; if (wait > 0) await sleep(wait); await p.keyboard.press('Space'); }
    for (let i = 0; i < 30 && !(await p.$(NX)); i++) await sleep(300); return (await p.$eval(M + '[data-big-pad]', e => e.innerText.replace(/\n/g, ' '))); };
  let turn = 0;
  for (const g of GR) { const e0 = errs.length; await p.click(`[data-ear-grade="${g}"]`); await sleep(600); await p.click('[data-aural="mock-start"]'); await sleep(600); const log = []; let forcedR = 0, forcedW = 0, n = 0;
    for (let k = 0; k < 6; k++) { if (await p.$('[data-aural="mock-done"]')) break; n++; const before = await logOf(g);
      const head = (await p.$eval('[data-aural="mock"]', e => e.innerText.split('\n').filter(x => x.trim()).slice(0, 2).join(' / '))).slice(0, 62); let how = '', want = null;
      const keysBefore = await p.$$eval(M + 'rect[data-key]', x => x.length);
      if (await p.$(M + '[data-ebk]')) how = 'beat tap: ' + (await tapRun('[data-beat-go]')).slice(0, 30);
      else if (await p.$(M + '[data-which-pad]')) { want = (turn++ % 2) === 0; ck(keysBefore === 0, g + ' t' + (k + 1) + ': a keyboard on a choosing page');
        ck(!(await p.$(M + '[data-wp-opt]')), g + ' t' + (k + 1) + ': rhythms shown before Play'); await p.click(M + '[data-wp-play]'); await p.waitForSelector(M + '[data-wp-m], ' + M + '[data-wp-opt]', { timeout: 45000 });
        const right = +(await p.$eval(M + '[data-which-pad]', e => e.getAttribute('data-wp-right'))), metre = await p.$eval(M + '[data-which-pad]', e => e.getAttribute('data-wp-metre'));
        if (metre) { ck(!(await p.$(M + '[data-wp-opt]')), g + ' t' + (k + 1) + ': rhythms shown before two or three'); await p.click(M + `[data-wp-m="${metre}"]`); await sleep(200); }
        const no = (await p.$$(M + '[data-wp-opt]')).length; await p.click(M + `[data-wp-opt="${want ? right : (right + 1) % 3}"]`); await sleep(300);
        how = 'which rhythm (' + no + (metre ? ', metre first' : '') + ') ' + (want ? 'right' : 'wrong') + ' → ' + (await p.$eval(M + '[data-which-pad]', e => e.getAttribute('data-which-pad'))); }
      else if (await p.$(M + '[data-hear-pick]')) { want = (turn++ % 2) === 0; ck(keysBefore === 0, g + ' t' + (k + 1) + ': a keyboard on a choosing page');
        ck(!(await p.$(M + '[data-hp-opt]')), g + ' t' + (k + 1) + ': sounds offered before Play'); await p.click(M + '[data-hp-play]'); await p.waitForSelector(M + '[data-hp-opt]', { timeout: 45000 });
        const right = +(await p.$eval(M + '[data-hear-pick]', e => e.getAttribute('data-hp-right'))), no = (await p.$$(M + '[data-hp-opt]')).length;
        await p.click(M + `[data-hp-opt="${want ? right : (right + 1) % 3}"]`); await sleep(120); await p.click(M + '[data-hp-sure]'); await sleep(350);
        how = 'three sounds (' + no + ') ' + (want ? 'right' : 'wrong') + ' → ' + (await p.$eval(M + '[data-hear-pick]', e => e.getAttribute('data-hear-pick'))); }
      else { const plays = await p.$$eval(M + 'button', bs => bs.map((b, i) => [i, b.innerText.trim(), b.disabled]).filter(x => /▶/.test(x[1]) && !x[2])); if (plays.length) { const bs = await p.$$(M + 'button'); await bs[plays[0][0]].click(); await sleep(900); how = 'play'; }
        const hide = await p.$(M + 'button:has-text("I have it: hide it")'); if (hide) { await hide.click(); await sleep(300); how += '+hide'; }
        if (await p.$(M + '[data-l6="pos"]')) { const bs = await p.$$(M + '[data-l6="pos"] button.choice-btn'); if (bs.length > 3) { await bs[0].click(); await sleep(250); } const b2 = await p.$$(M + '[data-l6="pos"] button.choice-btn'); await b2[b2.length - 3].click(); await sleep(400); how += ' kind+position'; }
        for (let i = 0; i < 60 && !(await p.$(NX)); i++) { const ch = await p.$(M + 'button.choice-btn:not([disabled]):not(.good):not(.bad):not(.active)');
          if (ch) { await ch.click(); how += ' pick'; await sleep(350); continue; }
          const nk = await p.$$eval(M + 'rect[data-key]', x => x.length); if (nk) { how += ' sweep'; for (let j = 0; j < nk; j++) { const ks = await p.$$(M + 'rect[data-key]'); if (!ks[j]) break; await ks[j].click({ force: true }).catch(() => {}); await sleep(35); if (await p.$(NX)) break; } } else await sleep(400); }
        how = how.replace(/( sweep)+/g, ' keys').replace(/( pick)+/g, (m) => ' pick×' + (m.split('pick').length - 1)); }
      const nx = await p.$(NX); const after = await logOf(g); const id = Object.keys(after).find(x => (after[x] || []).length !== (before[x] || []).length || JSON.stringify(after[x]) !== JSON.stringify(before[x])); const rec = id ? after[id][after[id].length - 1] : null;
      const txt = await p.$eval('[data-aural="mock"]', e => e.innerText); const lines = (txt.match(/Right ✓|Not right[^\n]*|Yes[^\n]*/g) || []);
      if (want != null) { want ? forcedR++ : forcedW++; ck(rec === (want ? 1 : 0), g + ' t' + (k + 1) + ': answered ' + (want ? 'right' : 'wrong') + ' but the mock recorded ' + rec + ' (' + id + ')'); ck(lines.length === 1, g + ' t' + (k + 1) + ': result lines ' + JSON.stringify(lines)); }
      ck((await p.evaluate(() => document.documentElement.scrollWidth - innerWidth)) === 0, g + ' t' + (k + 1) + ': sideways scroll');
      if (process.env.SHOT && want != null) await p.screenshot({ path: `ea/mk-${g.replace(' ', '')}-${k + 1}-${W}.png` });
      log.push(head + ' → ' + how + ' | ' + (id || '?') + '=' + rec + ' | ' + JSON.stringify(lines).slice(0, 70) + (nx ? '' : ' NO NEXT')); if (!nx) { ck(false, g + ' t' + (k + 1) + ': no Next'); break; } await nx.click(); await sleep(500); }
    const done = await p.$('[data-aural="mock-done"]'); const score = done ? (await p.getAttribute('[data-mock-score]','data-mock-score')).replace('/',' / ') : 'NOT FINISHED'; if (process.env.SHOT) await p.screenshot({ path: `ea/mk-${g.replace(' ','')}-end-${W}.png` }); const sc = done ? +(score.match(/(\d+) \/ \d+/) || [])[1] : -1;
    ck(!!done && sc >= forcedR && sc <= n - forcedW, g + ': score ' + score + ' with ' + forcedR + ' right and ' + forcedW + ' wrong of ' + n);
    if (done) { const lab = await p.innerText('[data-mock-go]'); await p.click('[data-mock-go]'); await sleep(600); const at = await p.evaluate(() => (document.querySelector('[data-ear-grade-page]')||{getAttribute(){}}).getAttribute('data-ear-grade-mode')); ck(sc === n ? at === 'home' : at === 'test' && !!(await p.$('[data-ep-back]')), g + ': the big button "' + lab + '" went to ' + at); console.log('   ' + lab + ' → ' + at); await p.goto('http://pb.test/ear-training/'); await sleep(2500); }
    console.log('== ' + g + '\n   ' + log.join('\n   ') + '\n   score: ' + score + (errs.length > e0 ? ' | ERR ' + errs.slice(e0).join('|').slice(0, 200) : ''));
    if (await p.$('[data-ear-home]')) {} else { await p.goto('http://pb.test/ear-training/'); await sleep(3500); } await sleep(400); }
  console.log('errors', errs.length, errs.slice(0, 3)); ck(errs.length === 0, 'no errors'); console.log(bad.length ? 'FAILED ' + bad.length : 'ALL OK'); await b.close(); })();
