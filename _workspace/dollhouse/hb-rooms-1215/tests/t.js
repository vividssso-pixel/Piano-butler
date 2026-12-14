// Dollhouse 15 Dec: house rooms (Read & listen frame height; part / number labels; the Rhythm and Bars and time floors). Before = site, after = b1.
const pw = require('playwright'); const { route } = require('./serve');
const DIRS = { before: '/home/claude/k/site', after: process.argv[2] || '/home/claude/k/b1' };
const EXP = { 'hbr-T1': 'Rhythm · 1', 'hbr-T2': 'Rhythm · 2', 'hbr-T2-s2': 'Rhythm · 3', 'hbr-T3': 'Rhythm · 4', 'hbr-n-T4': 'Rhythm · 5', 'hbr-n-T11': 'Rhythm · 6', 'hbr-T7': 'Rhythm · 7',
  'hbr-n-B1': 'Bars and time · 1', 'hbr-T4': 'Bars and time · 2', 'hbr-T5': 'Bars and time · 3', 'hbr-n-T8': 'Bars and time · 4', 'hbr-T6': 'Bars and time · 5', 'hbr-n-T10': 'Bars and time · 6', 'hbr-T8': 'Bars and time · 7', 'hbr-n-B3': 'Bars and time · 8' };
const KO = { 'hbr-T2': 'Part II · 리듬 · 2', 'hbr-T4': 'Part III · 마디와 박자 · 2', 'hbr-T8': 'Part III · 마디와 박자 · 7', 'hbr-T7': 'Part II · 리듬 · 7' };
let bad = 0; const ok = (c, m) => { console.log((c ? 'OK  ' : 'BAD ') + m); if (!c) bad++; };
(async () => { const b = await pw.chromium.launch();
 const open = async (dir, w, url) => { const ctx = await b.newContext({ viewport: { width: w, height: 900 } }); await route(ctx, dir); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto('http://pb.test/' + url); await p.waitForTimeout(3000); return { ctx, p, errs }; };
 const kicker = (p) => p.evaluate(() => { const d = [...document.querySelectorAll('div')].find(d => /^Part [IVX]+ · /.test(d.textContent) && d.children.length === 0); return d ? d.textContent : null; });
 const sw = (p) => p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
 for (const tag of ['before', 'after']) { const dir = DIRS[tag];
  // 1. the frame height, sampled for 15 s
  for (const [w, room] of [[1024, 'hbr-T2'], [390, 'hbr-T2'], [1280, 'hbr-S1'], [390, 'hbr-n-B3']]) { const { ctx, p, errs } = await open(dir, w, 'drills.html?drill=' + room);
   await p.waitForTimeout(3000); const hs = [];
   for (let i = 0; i < 6; i++) { hs.push(await p.evaluate(() => { const f = document.querySelector('iframe'); const d = f.contentDocument; const body = d && d.querySelector('body'); return [Math.round(f.getBoundingClientRect().height), f.clientHeight, d ? d.documentElement.scrollHeight : -1, body ? Math.round(body.getBoundingClientRect().height) : -1]; })); await p.waitForTimeout(3000); }
   const grew = hs[5][0] - hs[0][0], inner = hs[5][2] - hs[5][1];
   console.log(tag, w, room, 'frame h / inner / doc scrollH / body h:', hs.map(x => x.join('/')).join('  '));
   if (tag === 'after') { ok(grew === 0, `${tag} ${w} ${room}: frame steady over 15 s (grew ${grew} px)`); ok(inner <= 1, `${tag} ${w} ${room}: no scroll inside the frame (content ${hs[5][3]} px in ${hs[5][1]} px)`); ok(hs[5][1] - hs[5][3] < 40, `${tag} ${w} ${room}: no big blank under the book (inside ${hs[5][1]}, content ${hs[5][3]})`); }
   else console.log(`     before grew ${grew} px in 15 s`);
   ok(!errs.length && (await sw(p)) <= 0, `${tag} ${w} ${room}: no page errors (${errs.join('|')}), no sideways scroll`);
   if (room === 'hbr-T2') await p.screenshot({ path: `${tag}-frame-${w}.png`, fullPage: true });
   await ctx.close(); }
  // 2. the 15 rooms' kickers (EN), 4 in KO
  for (const [room, exp] of Object.entries(EXP)) { const { ctx, p, errs } = await open(dir, 390, 'drills.html?drill=' + room); const k = await kicker(p);
   if (tag === 'after') ok(k && k.replace(/^Part [IVX]+ · /, '') === exp && !errs.length, `${tag} ${room}: "${k}"`); else console.log('     before', room, k); await ctx.close(); }
  for (const [room, exp] of Object.entries(KO)) { const { ctx, p } = await open(dir, 390, 'drills.html?lang=ko&drill=' + room); const k = await kicker(p);
   if (tag === 'after') ok(k === exp, `${tag} KO ${room}: "${k}"`); else console.log('     before KO', room, k); await ctx.close(); }
  // 3. the house floors and the room picker
  for (const w of [390, 1280]) for (const lang of ['en', 'ko']) { const { ctx, p, errs } = await open(dir, w, 'drills.html' + (lang === 'ko' ? '?lang=ko' : ''));
   const txt = await p.evaluate(() => document.body.innerText); const fl = txt.split('\n').map((s, i, a) => /^\d+\/\d+ ▸$/.test(s) ? a[i - 1] + ' ' + s : null).filter(Boolean);
   console.log(tag, w, lang, 'floors:', fl.join(' | '));
   if (tag === 'after') { if (lang === 'en') ok(fl.includes('RHYTHM 0/7 ▸') && fl.includes('BARS AND TIME 0/8 ▸') && fl.length === 11, `${tag} ${w} house floors RHYTHM 0/7, BARS AND TIME 0/8, 11 floors`); else ok(fl.includes('RHYTHM 0/7 ▸') && fl.includes('BARS AND TIME 0/8 ▸'), `${tag} ${w} ko house floors (caps in English, as before) RHYTHM 0/7, BARS AND TIME 0/8`); }
   ok(!errs.length && (await sw(p)) <= 0, `${tag} ${w} ${lang} house: no page errors, no sideways scroll`);
   await p.screenshot({ path: `${tag}-house-${w}-${lang}.png` }); await ctx.close(); }
  { const { ctx, p } = await open(dir, 1280, 'drills.html?drill=hbr-T4'); const og = await p.evaluate(() => { const s = document.querySelector('[data-testid=room-picker]'); return s ? [...s.querySelectorAll('optgroup')].filter(g => /Rhythm|Time|Bars/.test(g.label)).map(g => g.label + ': ' + [...g.querySelectorAll('option')].map(o => o.textContent).join(', ')) : null; });
   console.log(tag, 'picker', JSON.stringify(og));
   if (tag === 'after') ok(og && og.length === 2 && og[0] === 'Rhythm: 1 · Pulse and tempo, 2 · Notes, 3 · Rests, 4 · Dotted notes, 5 · Ties, 6 · Triplets, 7 · Rhythm: off the beat' && og[1].startsWith('Bars and time: 1 · Bar lines, 2 · Time signatures, 3 · Compound time, 4 · Irregular time, 5 · Groups and beams, 6 · Upbeats (anacrusis), 7 · Repeats, 8 · Road signs'), `${tag} room picker: Rhythm 1-7, Bars and time 1-8 in book order`);
   await p.screenshot({ path: `${tag}-room-T4-1280.png` }); await ctx.close(); }
 }
 if (true) { const { ctx, p } = await open(DIRS.after, 390, 'drills.html?lang=ko&drill=hbr-T4'); const og = await p.evaluate(() => [...document.querySelectorAll('[data-testid=room-picker] optgroup')].map(g => g.label)); ok(og.includes('리듬') && og.includes('마디와 박자') && !og.includes('박과 리듬'), 'after KO room picker groups: ' + og.join(', ')); await ctx.close(); }
 console.log(bad ? bad + ' BAD' : 'ALL OK'); await b.close(); })();
