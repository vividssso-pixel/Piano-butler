#!/usr/bin/env python3
"""Metronome site view redesign (her 12 Dec 18:58; Director's note 18:59). Exact-once replacements in drills.src.html.
Usage: python3 patch.py <drills.src.html> <metro-site.jsx> [--write]"""
import sys
src, jsx = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read(); new_code = open(jsx, encoding='utf-8').read()
R = [
 # 1. MetronomeDial: the site view returns the new layout (all state, timing and sound code shared and unchanged)
 ("  const [top, bottom] = m.id.split('/');\n  return (\n    <div className=\"try-box\" style={actBox}>\n      {!MT_SOLO && <div style={actTitle}>",
  "  const [top, bottom] = m.id.split('/');\n"
  "  if (MT_SOLO) {   // her 12 Dec 18:58: the site's metronome, redesigned (MetroSiteView); the same handlers as the chips below\n"
  "    const pickMeter = (x) => { if (x.kind === 'compound' && m.kind !== 'compound') { setCmode('q'); setBpm(b => Math.min(240, b * 2)); } if (x.kind !== 'compound' && m.kind === 'compound' && cmode === 'q') setBpm(b => Math.max(30, Math.round(b / 2))); setMid(x.id); setGrp(0); setSub(x.kind === 'compound' && cmode === 'dc' ? 3 : 1); };\n"
  "    const pickCmode = (v) => { if (v !== cmode) { setBpm(b => v === 'dc' ? Math.max(30, Math.round(b / 3)) : Math.min(240, b * 3)); setSub(v === 'dc' ? 3 : 1); } setCmode(v); };\n"
  "    return <MetroSiteView bpm={bpm} setBpm={setBpm} run={run} setRun={setRun} m={m} k={k} grp={grp} setGrp={setGrp} cmode={cmode} subOpts={subOpts} grid={grid} cur={cur} qMode={qMode} tmo={tmo} beatName={beatName} beatNameKo={beatNameKo} tap={tap} pickMeter={pickMeter} pickCmode={pickCmode} setSub={setSub}/>;\n"
  "  }\n"
  "  return (\n    <div className=\"try-box\" style={actBox}>\n      {!MT_SOLO && <div style={actTitle}>"),
 # 2. the new components, right after MetronomeDial
 ("\n// ─── Tap on the right beat: a counting game ─────────────────────────────────────\n",
  "\n" + new_code + "\n// ─── Tap on the right beat: a counting game ─────────────────────────────────────\n"),
 # 3. the sound settings now live in the Sound pill: no \"How it counts\" block under the card
 ("        {metroSite && <MetroSiteCount/>}\n", ""),
 # 4. the head: centred, one short line
 ("  return <div data-testid=\"metro-site-head\" style={{marginBottom:12}}><h1 style={{color:'var(--navy)',fontSize:24,fontWeight:900,margin:'0 0 4px',letterSpacing:'-0.02em'}}>{t('Metronome', '메트로놈')}</h1>\n    <div style={{fontSize:14,color:'#6d6f9c',lineHeight:1.45}}>{t('Any tempo and time signature; counts by click or by voice, even your own.', '어떤 빠르기, 어떤 박자든. 클릭으로, 목소리로, 내 목소리로도 세어 줘요.')}</div></div>;",
  "  return <div data-testid=\"metro-site-head\" style={{marginBottom:18,textAlign:'center'}}><h1 style={{color:'var(--navy)',fontSize:24,fontWeight:900,margin:'0 0 4px',letterSpacing:'-0.02em'}}>{t('Metronome', '메트로놈')}</h1>\n    <div style={{fontSize:14,color:'#6d6f9c',lineHeight:1.45}}>{t('Any tempo and time, by click or by voice.', '어떤 빠르기, 어떤 박자든. 클릭으로, 목소리로.')}</div></div>;"),
 # 5. the recorder's last circle reads \"and\" on the site (the app keeps +, Book rule 12)
 ("{word === 'and' ? '+' : word}</div>", "{word === 'and' ? (MT_SOLO ? t('and', '앤') : '+') : word}</div>"),
 # 6. the first voice's stored name \"My voice\" shows as 내 목소리 in Korean
 ("{st.profiles[id].name} · {Object.keys", "{st.profiles[id].name === 'My voice' ? t('My voice', '내 목소리') : st.profiles[id].name} · {Object.keys"),
 # 7. English first on the site's metronome; Korean only if this visitor switched to it on this page before
 ("  if (lp === 'ko' || lp === 'en') LANG = lp; // explicit language from a link (e.g. the QR codes in the Korean books)\n",
  "  if (lp === 'ko' || lp === 'en') LANG = lp; // explicit language from a link (e.g. the QR codes in the Korean books)\n"
  "  else if (MT_SOLO) { try { LANG = localStorage.getItem('pb_metro_lang_v1') === 'ko' ? 'ko' : 'en'; } catch (e) { LANG = 'en'; } }   // her 12 Dec 18:58: English by default\n"),
 ("  function toggleLang() { const next = lang === 'ko' ? 'en' : 'ko'; setLang(next); }",
  "  function toggleLang() { const next = lang === 'ko' ? 'en' : 'ko'; setLang(next); if (MT_SOLO) { try { localStorage.setItem('pb_metro_lang_v1', next); } catch (e) {} } }"),
 # 8. the address keeps site=1 when the page rewrites it (before, switching language on the site's metronome dropped it, so a reload opened the whole app)
 ("      if (lang === 'ko') p.set('lang', 'ko');\n      history.replaceState(",
  "      if (MT_SOLO) p.set('site', '1');   // her 12 Dec: the site's metronome stays on its own after a reload\n      if (lang === 'ko') p.set('lang', 'ko');\n      history.replaceState("),
]
for a, b in R:
    n = s.count(a)
    assert n == 1, (n, a[:80])
    s = s.replace(a, b)
assert 'MetroSiteCount/>' not in s
if '--write' in sys.argv: open(src, 'w', encoding='utf-8').write(s)
print('ok', len(R), 'replacements', '(written)' if '--write' in sys.argv else '(dry run)')
