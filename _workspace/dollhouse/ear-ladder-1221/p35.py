# p35 (her 23 Dec 10:43 "계속 확인해서 해보기 좋게"): in the ear-training ladder a step shows the question line, then the pad;
# the pad's own explanation paragraph (actNote) and the "· Lesson mode" line are folded away, one "ⓘ How it works" toggle
# brings them back. Every actNote element carries data-act-note (406 places), so the fold works for every pad at once.
import sys, re
P = 'drills.src.html'
s = open(P, encoding='utf-8').read()
def once(a, b):
    global s
    c = s.count(a)
    if c != 1: sys.exit('count %d for %r' % (c, a[:90]))
    s = s.replace(a, b)
if 'data-act-note' in s: sys.exit('already applied')
n1 = s.count('<div style={actNote}'); n2 = s.count('<p style={actNote}'); n3 = s.count('<div style={{...actNote')
if (n1, n2, n3) != (381, 25, 23): sys.exit('counts changed %r' % ((n1, n2, n3),))
s = s.replace('<div style={actNote}', '<div data-act-note="" style={actNote}').replace('<p style={actNote}', '<p data-act-note="" style={actNote}').replace('<div style={{...actNote', '<div data-act-note="" style={{...actNote')
once("""            <div style={{fontSize:13,color:'var(--muted)',fontWeight:700,marginBottom:12}}>
              {lvName(lv.label)} · {mode === 'game'""", """            <div data-drill-mode-line="" style={{fontSize:13,color:'var(--muted)',fontWeight:700,marginBottom:12}}>
              {lvName(lv.label)} · {mode === 'game'""")
HELP = r"""// the ladder's step, lean: the pad's explanation and the mode line folded; one toggle shows them (her 23 Dec 10:43)
const EAR_LEAN_CSS = '[data-ear-lean="1"] [data-act-note],[data-ear-lean] [data-drill-mode-line]{display:none!important}[data-ear-lean]:not(:has([data-act-note])) [data-ear-how]{display:none}';
function EarLean({ children }) {
  const [open, setOpen] = useState(false);
  return <div data-ear-lean={open ? 'open' : '1'}>
    <style>{EAR_LEAN_CSS}</style>
    <div style={{display:'flex',justifyContent:'flex-end',margin:'0 0 4px'}}>
      <button type="button" data-ear-how onClick={() => setOpen(o => !o)} style={{border:'none',background:'none',padding:'4px 2px',font:'inherit',fontSize:13,fontWeight:800,color:'var(--muted)',cursor:'pointer'}}>{open ? t('Hide how it works', '설명 접기') : t('ⓘ How it works', 'ⓘ 설명 보기')}</button>
    </div>
    {children}
  </div>;
}
"""
once("function SkillLadder({ skill, ear, openNext }) {", HELP + "function SkillLadder({ skill, ear, openNext }) {")
once("""          <ConceptView key={key} concept={s.conc} tab="drill" level={s.n} mode="lesson" locked={true} drillOnly={true} onChange={() => {}}/>""",
     """          <EarLean key={'lean' + key}><ConceptView key={key} concept={s.conc} tab="drill" level={s.n} mode="lesson" locked={true} drillOnly={true} onChange={() => {}}/></EarLean>""")
open(P, 'w', encoding='utf-8').write(s)
print('p35 ok')
