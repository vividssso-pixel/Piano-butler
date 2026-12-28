#!/usr/bin/env python3
"""p72 (28 Dec 2026, her 14:55 "너가 이런거 자잘한거 알아서 체크해서 보완했어야지"): what a new visitor's phone does.
1 the first sound is the real piano (decoded before the first Play); 2 the page is not white while the code comes, and says so if it cannot come;
3 a phone on its side shows the rhythm and the pad together; 4 the shared link has a picture and true words; 5 a forgotten phrase (Grades 7 and 8) can be shown, and the round goes on.
Run after p71 from the project folder: python3 p72.py drills.src.html tools/precompile.js, then precompile."""
import io, sys
f, g = sys.argv[1], sys.argv[2]
s = io.open(f, encoding='utf-8', newline='').read(); q = io.open(g, encoding='utf-8', newline='').read()
if 'pianoAhead' in s or 'data-ear-loading' in q: sys.exit('already applied')
def sub(x, a, b):
    if x.count(a) != 1: sys.exit('STOP, nothing written: expected 1, found %d: %s' % (x.count(a), a[:90]))
    return x.replace(a, b)
s = sub(s, "try { if (SOUND.piano) setTimeout(prefetchPiano, 400); } catch (e) {}\n",
"""try { if (SOUND.piano) setTimeout(prefetchPiano, 400); } catch (e) {}
// p72: ear training pages: the files are also decoded before the first Play (decoding needs no tap when it is done offline); before this the
// first question sounded on the stand-in tone, because its notes were set going in the same moment the decoding began
function pianoAhead() {
  const C = window.OfflineAudioContext || window.webkitOfflineAudioContext; if (!C) return;
  prefetchPiano(); let oc; try { oc = new C(1, 44100, 44100); } catch (e) { return; }
  PIANO_FILES.reduce((p, f) => p.then(() => _pianoAB[f.name]).then(ab => { if (!ab || _piano.buf[f.midi] || !ab.byteLength) return; return new Promise((res) => { try { const r = oc.decodeAudioData(ab.slice(0), (b) => { if (!_piano.buf[f.midi]) { _piano.on[f.midi] = onsetOf(b, 0.05); _piano.buf[f.midi] = b; } res(); }, () => res()); if (r && r.catch) r.catch(() => res()); } catch (e) { res(); } }); }).catch(() => {}), Promise.resolve());
}
try { if (SOUND.piano && window.PB_EAR) setTimeout(pianoAhead, 500); } catch (e) {}
""")
s = sub(s, "      .then(ab => new Promise((res, rej) => ctx.decodeAudioData(ab, res, rej)))\n      .then(b => { _piano.on",
           "      .then(ab => _piano.buf[f.midi] || new Promise((res, rej) => ctx.decodeAudioData(ab.slice(0), res, rej)))\n      .then(b => { _piano.on")
# a phone on its side: the words and the staff on the left, the pad on the right
s = sub(s, "const EAR_PLAY_CSS = [\n", "const EAR_PLAY_CSS = [\n  '" + '@media (orientation: landscape) and (max-height: 500px) { [data-rr] { max-width: none !important; } [data-rr-side], [data-ebk] { display: grid !important; grid-template-columns: minmax(0, 1fr) auto; column-gap: 28px; align-items: center; } [data-rr-side] > *, [data-ebk] > * { grid-column: 1; } [data-rr-side] > [data-pad-drum], [data-ebk] > [data-pad-drum] { grid-column: 2; grid-row: 1 / span 6; } [data-rr-side] > [data-rr-hear], [data-ebk] > [data-ebk-hear] { margin-top: 0 !important; } [data-ebk] > [data-pad-drum] { width: 190px !important; height: 190px !important; } }' + "',   // p72: a phone on its side\n")
s = sub(s, "<EarStage turn={lv + ':' + k}><div style={{textAlign:'center'}}>\n      <div style={{fontSize:23", "<EarStage turn={lv + ':' + k}><div data-rr-side=\"\" style={{textAlign:'center'}}>\n      <div style={{fontSize:23")
s = sub(s, "<div style={{visibility:busy || (res && res.ok) ? 'hidden' : 'visible',marginTop:8}}><button type=\"button\" data-rr-listen", "<div data-rr-hear=\"\" style={{visibility:busy || (res && res.ok) ? 'hidden' : 'visible',marginTop:8}}><button type=\"button\" data-rr-listen")
s = sub(s, "<div style={{textAlign:'center',marginTop:18,visibility:busy || res ? 'hidden' : 'visible'}}>\n      <button type=\"button\" data-beat-listen", "<div data-ebk-hear=\"\" style={{textAlign:'center',marginTop:18,visibility:busy || res ? 'hidden' : 'visible'}}>\n      <button type=\"button\" data-beat-listen")
# 5 Remember the phrase (Grades 7 and 8): the one page with no way on for a child who has forgotten the notes
s = sub(s, "miss === 0 ? t('All ' + N + ' notes from memory ✓'", "got < N ? t('Look at the shape, and hear it once more.', '모양을 보고, 한 번 더 들어요.') : miss === 0 ? t('All ' + N + ' notes from memory ✓'")
s = sub(s, "        {phase === 'done' && <button className=\"ghost-btn\" style={spBtn} onClick={() => memPlay(P, 80)}>",
  "        {phase === 'play' && miss > 0 && fixed && <button className=\"ghost-btn\" data-mem-show=\"\" style={spBtn} onClick={() => { setPhase('done'); setWrong(null); if (onResult) onResult({ ok: false }); }}>{t('Show me the notes', '음 보여 주기')}</button>}\n"
  "        {phase === 'done' && <button className=\"ghost-btn\" style={spBtn} onClick={() => memPlay(P, 80)}>")
q = sub(q, "    if (!e.includes('<meta name=\"robots\" content=\"' + robots + '\">')) throw",
"""    // p72: a picture for a shared link; and the page's own top while the code comes (2 MB on a phone), with a plain word if it cannot come
    e = one(e, '<meta property="og:type" content="website">', '<meta property="og:type" content="website">\\n  <meta property="og:image" content="https://thepianobutler.com/og-image.png">');
    e = one(e, '<div id="root"></div>', `<div id="root"><div data-ear-loading><header class="pbh"><div class="pbh-in"><a class="pbh-logo" href="/"><svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a><nav class="pbh-nav" aria-label="Site"><a href="/">Find pieces</a><a class="on" href="/practise.html">Learn &amp; Practise</a><a href="/printables.html">Books &amp; Sheets</a></nav></div></header><div style="max-width:760px;margin:0 auto;padding:30px 16px 40px"><h1 style="font-size:clamp(38px, 6vw, 58px);font-weight:900;line-height:1.04;margin:0;color:#26296b">Ear training</h1><div id="ear-wait" role="status" style="font-size:17px;color:#4a4d86;margin:10px 0 0">Loading…</div><noscript><p style="font-size:17px">Ear training needs JavaScript turned on.</p></noscript></div></div></div>
<script>(function(){function w(){var d=document.getElementById('ear-wait');if(d)d.innerHTML='This page did not load. Check your connection, then <a href="" style="color:#26296b;font-weight:800">try again</a>.';}window.addEventListener('error',function(e){var t=e.target;if(t&&t.tagName==='SCRIPT'&&!/googletagmanager/.test(t.src||''))w();},true);if(!window.React||!window.ReactDOM)w();setTimeout(function(){var d=document.getElementById('ear-wait');if(d&&d.textContent==='Loading\\u2026')d.textContent='Still loading\\u2026 a slow connection can take a minute.';},12000);})();</script>`);
    if (!e.includes('<meta name="robots" content="' + robots + '">')) throw""")
q = sub(q, "'Practise the listening tests of every grade, out loud.'", "'A free ear check, a little practice every day, and the listening tests of every grade, one small step at a time.'")
io.open(f, 'w', encoding='utf-8', newline='').write(s); io.open(g, 'w', encoding='utf-8', newline='').write(q); print('applied p72')
