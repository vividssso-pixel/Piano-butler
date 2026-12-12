#!/usr/bin/env python3
"""The Butler's Metronome (her 12 Dec 20:53-21:02; Director's note 21:48), on the dial of 5c08df4 / 1d6623e. Was: the site's metronome as a dial (her 12 Dec 18:58-19:06; Director's notes 18:59, 19:25). Exact-once replacements in drills.src.html:
the 18:59 run's patch (9c53172) with step 1 pointing at MetroDialSite. Usage: python3 patch.py <drills.src.html> <metro-dial-all.jsx> [--write]"""
import sys
src, jsx = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read(); new_code = open(jsx, encoding='utf-8').read()
R = [
 # 1. MetronomeDial: the site view is the dial (MetroDialSite: its own state and scheduler; the app's metronome below is unchanged)
 ("  const [top, bottom] = m.id.split('/');\n  return (\n    <div className=\"try-box\" style={actBox}>\n      {!MT_SOLO && <div style={actTitle}>",
  "  const [top, bottom] = m.id.split('/');\n"
  "  if (MT_SOLO) return <MetroDialSite/>;   // her 12 Dec 18:58-21:02: the site's metronome, The Butler's Metronome (MetroDialSite)\n"
  "  return (\n    <div className=\"try-box\" style={actBox}>\n      {!MT_SOLO && <div style={actTitle}>"),
 # 2. the new components, right after MetronomeDial
 ("\n// ─── Tap on the right beat: a counting game ─────────────────────────────────────\n",
  "\n" + new_code + "\n// ─── Tap on the right beat: a counting game ─────────────────────────────────────\n"),
 # 3. the sound settings now live in the Sound pill: no \"How it counts\" block under the card
 ("        {metroSite && <MetroSiteCount/>}\n", ""),
 # 4. the head: centred, one short line
 ("  return <div data-testid=\"metro-site-head\" style={{marginBottom:12}}><h1 style={{color:'var(--navy)',fontSize:24,fontWeight:900,margin:'0 0 4px',letterSpacing:'-0.02em'}}>{t('Metronome', '메트로놈')}</h1>\n    <div style={{fontSize:14,color:'#6d6f9c',lineHeight:1.45}}>{t('Any tempo and time signature; counts by click or by voice, even your own.', '어떤 빠르기, 어떤 박자든. 클릭으로, 목소리로, 내 목소리로도 세어 줘요.')}</div></div>;",
  "  return <div data-testid=\"metro-site-head\" style={{marginBottom:18,textAlign:'center'}}><h1 style={{color:'var(--navy)',fontFamily:\"'Playfair Display',Georgia,serif\",fontSize:28,fontWeight:900,margin:'0 0 4px',letterSpacing:'-0.01em'}}>{t(\"The Butler's Metronome\", '버틀러의 메트로놈')}</h1>\n    <div style={{fontSize:14,color:'#4a4d86',lineHeight:1.45}}>{t('Any tempo and time, by click or by voice.', '어떤 빠르기, 어떤 박자든. 클릭으로, 목소리로.')}</div></div>;"),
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
