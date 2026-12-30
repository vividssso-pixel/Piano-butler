#!/usr/bin/env python3
"""p90 (30 Dec 2026, her 16:52 "무슨뜻이지. 프랙티싱애즈 테스트 그리고 아래 써있는것들"): the small words of the ear home say what they mean. "Practising as Mina" is "Hello, Mina"; the line "Then: ..." is gone (the card says what is next, its page lists the three); "Work on" is "Needs practice"; "My level" is "My ear level". Run after p89, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'data-ear-hello' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:110]))
    s = s.replace(a, b)
sub("{!focus && sl && sl.link && sl.link.name ? <div style={{fontSize:13,color:'var(--muted)',margin:'0 0 8px'}}>{t('Practising as ' + sl.link.name, sl.link.name + '(으)로 연습 중')}</div> : null}",
    "{!focus && !small && sl && sl.link && sl.link.name ? <div data-ear-hello=\"\" style={{fontSize:15.5,fontWeight:600,color:'#4a4d86',textAlign:'center',lineHeight:1.4,margin:'0 0 12px'}}>{t('Hello, ' + sl.link.name, sl.link.name + ', 안녕!')}</div> : null}")
sub("{tmr.length ? null : work.length ? line('work', t('Work on: ', '보충할 것: '), work) : then.length ? line('then', t('Then: ', '그다음: '), then) : null}", "{!tmr.length && work.length ? line('work', t('Needs practice: ', '더 연습할 것: '), work) : null}")
sub(" then = plan.next.slice(1, 3).map(c => c.x),", "")
sub("{'Work on: '}<b style={{color:'#c0431f'}}>", "{'Needs practice: '}<b style={{color:'#c0431f'}}>")
sub("L0 < 0 ? t('My level: the start', '내 단계: 시작') : t('My level: about ' + EAR_GRADES[L0], '내 단계: ' + earGradeName(EAR_GRADES[L0]) + '쯤')}", "L0 < 0 ? t('My ear level: the start', '내 청음 단계: 시작') : t('My ear level: about ' + EAR_GRADES[L0], '내 청음 단계: ' + earGradeName(EAR_GRADES[L0]) + '쯤')}")
sub("style={{minHeight:50,padding:'8px 26px',marginTop:known ? 14 : 8,fontSize:17,", "style={{minHeight:50,padding:'8px clamp(14px, 5vw, 26px)',marginTop:known ? 14 : 8,fontSize:17,")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p90')
