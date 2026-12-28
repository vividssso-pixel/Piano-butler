#!/usr/bin/env python3
"""p71 (28 Dec 2026, her 14:40 "더 보완할건"): sound on a silenced iPhone, sound after a call, and a closed step says where it is free.
Run after p70, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'earPlayback' in s: sys.exit('already applied')
def sub(a, b):
    global s
    if s.count(a) != 1: sys.exit('STOP, nothing written: expected 1, found %d: %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
sub("function getAudio() {\n  try {\n",
    "// iPhone: with the phone on silent, Safari mutes Web Audio unless the page says it is playback (Safari 16.4 on). Ear training pages only:\n"
    "// it also stops another app's music, which the drills' metronome must not do\n"
    "function earPlayback() { try { if (window.PB_EAR && navigator.audioSession && navigator.audioSession.type === 'auto') navigator.audioSession.type = 'playback'; } catch (e) {} }\n"
    "function getAudio() {\n  try {\n    earPlayback();\n")
sub("    if (_audioCtx.state === 'suspended') _audioCtx.resume();\n    window.__pbAudio",
    "    if (_audioCtx.state === 'suspended' || _audioCtx.state === 'interrupted') _audioCtx.resume();   // interrupted: Safari after a phone call or a locked screen\n    window.__pbAudio")
sub("function EarSoon({ what }) {", "const earFreeAt = (d, n) => EAR_GRADES.find(g => ((earGradeTests(g)[0] || {}).path || []).some(q => q.d === d && q.n === n));   // the grade whose first test has this step\nfunction EarSoon({ what, at }) {")
sub("  return <div data-ear-soon={what} style={{border:'1.5px solid var(--navy-line)',borderRadius:12,background:'#fff',padding:'14px 16px',margin:'0 0 10px',color:'var(--navy)'}}>\n",
    "  if (at) return <div data-ear-soon={what} data-free-at={at} style={{border:'1.5px solid var(--navy-line)',borderRadius:12,background:'#fff',padding:'14px 16px',margin:'0 0 10px',color:'var(--navy)'}}>\n"
    "    <div style={{fontSize:17,fontWeight:900}}>{t('Free in ' + at + ', test 1', at + ' 1번 시험에서 무료')}</div>\n"
    "    <div style={{fontSize:14.5,lineHeight:1.5,marginTop:5}}>{t('Choose ' + at + ' under “For your exam”.', '“시험 준비”에서 ' + at + '을(를) 골라요.')}</div>\n  </div>;\n"
    "  return <div data-ear-soon={what} style={{border:'1.5px solid var(--navy-line)',borderRadius:12,background:'#fff',padding:'14px 16px',margin:'0 0 10px',color:'var(--navy)'}}>\n")
sub("<EarSoon what={'step ' + key}/>", "<EarSoon what={'step ' + key} at={earFreeAt(s.d, s.n)}/>")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p71')
