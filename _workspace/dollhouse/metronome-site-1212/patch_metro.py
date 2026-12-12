#!/usr/bin/env python3
# Dollhouse: the metronome on its own for the site (her 12 Dec 18:12-18:29, Director's note 18:31).
#   drills.html?tool=metronome&site=1 : only the metronome page, the site's head (as the Scale finder's), no app shell;
#   under the dial, right there (not in a menu): Count = Click (woodblock / tick / beep) or Voice (Female US / Female UK /
#   Male / My voice); My voice opens the recorder inline (record 1-8 and "and", play back, keep or redo), with the line that
#   recordings stay on this device and are never uploaded. Same stores (pb_sound_v1, the My voice store): a voice recorded
#   in the app is there in the site view and back. English and Korean as the app.
# python3 patch_metro.py <drills.src.html>   (every replacement exactly once, or it stops)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def one(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)

# 1. the switch, beside the Scale finder's
one("const SF_SOLO = (() => { try { return new URLSearchParams(location.search).get('tool') === 'scale-finder'; } catch (e) { return false; } })();\n",
    "const SF_SOLO = (() => { try { return new URLSearchParams(location.search).get('tool') === 'scale-finder'; } catch (e) { return false; } })();\n"
    "// her 12 Dec 18:12-18:29: the metronome stands on its own from the site (Learn & Practise): ?tool=metronome&site=1\n"
    "const MT_SOLO = (() => { try { const q = new URLSearchParams(location.search); return q.get('tool') === 'metronome' && q.get('site') === '1'; } catch (e) { return false; } })();\n"
    "function MetroSiteHead() {\n"
    "  return <div data-testid=\"metro-site-head\" style={{marginBottom:12}}><h1 style={{color:'var(--navy)',fontSize:24,fontWeight:900,margin:'0 0 4px',letterSpacing:'-0.02em'}}>{t('Metronome', '메트로놈')}</h1>\n"
    "    <div style={{fontSize:14,color:'#6d6f9c',lineHeight:1.45}}>{t('Any tempo and time signature; counts by click or by voice, even your own.', '어떤 빠르기, 어떤 박자든. 클릭으로, 목소리로, 내 목소리로도 세어 줘요.')}</div></div>;\n"
    "}\n"
    "function MetroSiteCount() {\n"
    "  return <div data-testid=\"metro-count\" style={{borderTop:'1px solid var(--border)',marginTop:14,paddingTop:12}}>\n"
    "    <div style={{fontSize:12,fontWeight:900,color:'var(--muted)',letterSpacing:'0.06em',textTransform:'uppercase',marginBottom:8}}>{t('How it counts', '세는 소리')}</div>\n"
    "    <SoundSettings menu metro/></div>;\n"
    "}\n")

# 2. the app's frame: the metronome site view is a solo view (site head, no tabs, no lesson bar); its sound choices sit on the page instead
one("  const solo = (SF_SOLO && st.tool === 'scale-finder') || earSolo;",
    "  const solo = (SF_SOLO && st.tool === 'scale-finder') || (MT_SOLO && st.tool === 'metronome') || earSolo;")
one("        {(solo || !(T && !st.lock)) && <SoundSettings/>}",
    "        {(solo || !(T && !st.lock)) && !(MT_SOLO && st.tool === 'metronome') && <SoundSettings/>}")

# 3. ToolView: no back button, kicker or chapter row in either site view; the metronome gets its title and the count panel
one("  function copy() { try { navigator.clipboard.writeText(link).then(() => { setCopied(true); setTimeout(() => setCopied(false), 1500); }, () => {}); } catch (e) {} }\n  return (\n    <div className=\"fade-up\">\n      {!(SF_SOLO && t.id === 'scale-finder') && (!locked",
    "  function copy() { try { navigator.clipboard.writeText(link).then(() => { setCopied(true); setTimeout(() => setCopied(false), 1500); }, () => {}); } catch (e) {} }\n"
    "  const bare = (SF_SOLO && t.id === 'scale-finder') || (MT_SOLO && t.id === 'metronome'), metroSite = MT_SOLO && t.id === 'metronome';\n"
    "  return (\n    <div className=\"fade-up\">\n      {!bare && (!locked")
one("        {!(SF_SOLO && t.id === 'scale-finder') && <div style={{fontSize:12,fontWeight:800,",
    "        {metroSite && <MetroSiteHead/>}\n        {!bare && <div style={{fontSize:12,fontWeight:800,")
one("        <t.C onChapter={onChapter}/>\n        {!locked && !(SF_SOLO && t.id === 'scale-finder') && (",
    "        <t.C onChapter={onChapter}/>\n        {metroSite && <MetroSiteCount/>}\n        {!locked && !bare && (")

# 4. SoundSettings menu form with `metro`: no Piano / Simple row (the metronome plays no piano), labels for the two rows,
#    and the device-only line under My voice
one("function SoundSettings({ menu }) {", "function SoundSettings({ menu, metro }) {")
one("      <div style={{display:'flex',flexWrap:'wrap',gap:5}}>{chip(p.piano, t('Piano', '피아노'), () => set({ piano: true }))}{chip(!p.piano, t('Simple', '심플'), () => set({ piano: false }))}</div>\n"
    "      <div style={{display:'flex',flexWrap:'wrap',gap:5,alignItems:'center'}}><span>{t('Count', '카운트')}</span>",
    "      {!metro && <div style={{display:'flex',flexWrap:'wrap',gap:5}}>{chip(p.piano, t('Piano', '피아노'), () => set({ piano: true }))}{chip(!p.piano, t('Simple', '심플'), () => set({ piano: false }))}</div>}\n"
    "      <div style={{display:'flex',flexWrap:'wrap',gap:5,alignItems:'center'}}><span>{t('Count', '카운트')}</span>")
one("        : [['heart', t('Female (US)', '여성 (US)')], ['emma', t('Female (UK)', '여성 (UK)')], ['michael', t('Male', '남성')], ['myvoice', t('My voice', '내 목소리')]].map(([k, l]) => <React.Fragment key={k}>{chip((p.voice || 'heart') === k, l, () => set({ voice: k }))}</React.Fragment>)}</div>\n"
    "      {p.count === 'voice' && p.voice === 'myvoice' && <MyVoiceRecorder/>}\n    </div>\n  );",
    "        : [['heart', t('Female (US)', '여성 (US)')], ['emma', t('Female (UK)', '여성 (UK)')], ['michael', t('Male', '남성')], ['myvoice', t('My voice', '내 목소리')]].map(([k, l]) => <React.Fragment key={k}>{chip((p.voice || 'heart') === k, l, () => set({ voice: k }))}</React.Fragment>)}</div>\n"
    "      {p.count === 'voice' && p.voice === 'myvoice' && <MyVoiceRecorder/>}\n"
    "      {metro && p.count === 'voice' && p.voice === 'myvoice' && <div data-testid=\"metro-private\" style={{fontSize:12.5,fontWeight:600,color:'#6d6f9c',lineHeight:1.5}}>{t('Your recordings stay on this device only and are never uploaded. The browser asks for the microphone the first time you record.', '녹음은 이 기기에만 저장되고 어디에도 올라가지 않아요. 처음 녹음할 때 브라우저가 마이크 사용을 물어봐요.')}</div>}\n"
    "    </div>\n  );")

# 5. MetronomeDial: in the site view its own collapsed Sound line and its small title give way to the page's (the count panel sits under the dial)
one("      <div style={actTitle}>{t('The metronome', '메트로놈')}</div>\n      <SoundSettings/>\n",
    "      {!MT_SOLO && <div style={actTitle}>{t('The metronome', '메트로놈')}</div>}\n      {!MT_SOLO && <SoundSettings/>}\n")
open(p, 'w', encoding='utf-8').write(s); print('ok')
