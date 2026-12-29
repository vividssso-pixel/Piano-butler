#!/usr/bin/env python3
"""p89 (29 Dec 2026, her 22:22 yes to layout B): on a phone Practise for today is wide on top and the other two stand under it; what comes next is said inside the card that starts it; no numbers
in the corners (they read as an order). On a computer the three upright cards stay. Run after p88, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'data-ear-home="8"' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:110]))
    s = s.replace(a, b)
i = s.index("const EAR_DECK_CSS = "); j = s.index("\n", i)
css = (".ear-deck{display:grid;grid-template-columns:repeat(3,224px);justify-content:center;gap:24px;margin:0 auto}"
 ".ear-card{position:relative;display:flex;flex-direction:column;align-items:center;min-width:0;aspect-ratio:5/7;margin:0;padding:44px 22px 24px;border-radius:14px;background:#fffdf8;border:1px solid #d9d5c7;box-shadow:0 1px 2px rgba(38,41,107,.1),0 10px 22px rgba(38,41,107,.13);color:#26296b;cursor:pointer;font:inherit;text-align:center;transition:transform .18s,box-shadow .18s}"
 ".ear-card:before{content:'';position:absolute;inset:9px;border:1.5px solid currentColor;border-radius:8px;opacity:.85;pointer-events:none}.ear-card:after{content:'';position:absolute;inset:13px;border:.75px solid currentColor;border-radius:6px;opacity:.35;pointer-events:none}"
 ".ear-card[data-main='1']{background:#26296b;border-color:#26296b;color:#fff}.ear-card:hover,.ear-card:focus-visible{transform:translateY(-6px)}"
 ".ear-card svg{flex:none;width:104px;height:auto}.ear-card .tx{display:block;width:100%;margin-top:26px}.ear-card .nm{display:block;font-family:'Playfair Display',Georgia,serif;font-size:23px;font-weight:900;line-height:1.14;text-wrap:balance}.ear-card .ds{display:block;margin-top:10px;font-size:15.5px;line-height:1.35;font-weight:600;text-wrap:balance}.ear-card:not([data-main='1']) .ds{color:#4a4d86}.ear-card .ds b{font-weight:900}.ear-card .ds i{display:block;font-style:normal}.ear-card .sm{display:none}"
 "@media(max-width:760px){.ear-deck{gap:16px;grid-template-columns:repeat(3,minmax(0,224px))}}"
 "@media(max-width:640px){.ear-deck{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.ear-card{aspect-ratio:auto;padding:16px 24px 14px}.ear-card:before{inset:5px}.ear-card:after{inset:8px}.ear-card svg{width:48px}.ear-card .tx{margin-top:6px}.ear-card .nm{font-size:17px}.ear-card .ds{margin-top:4px;font-size:14px}.ear-card .lg{display:none}.ear-card .sm{display:inline}"
 ".ear-card[data-main='1']{grid-column:1/-1;flex-direction:row;gap:20px;padding:20px 22px 20px 26px;text-align:left}.ear-card[data-main='1'] svg{width:78px}.ear-card[data-main='1'] .tx{margin:0;min-width:0;flex:1}.ear-card[data-main='1'] .nm{font-size:22px}.ear-card[data-main='1'] .ds{font-size:15.5px}.ear-card[data-main='1'] .lg{display:inline}.ear-card[data-main='1'] .sm{display:none}}"
 "@media(max-width:350px){.ear-card{padding:16px 14px 14px}.ear-card .nm{font-size:16px}.ear-card[data-main='1']{gap:14px;padding:18px 14px 18px 18px}.ear-card[data-main='1'] svg{width:64px}.ear-card[data-main='1'] .nm{font-size:20px}}"
 "@media(prefers-reduced-motion:reduce){.ear-card{transition:none}.ear-card:hover,.ear-card:focus-visible{transform:none}}")
s = s[:i] + 'const EAR_DECK_CSS = "' + css + '";' + s[j:]
sub("// p87: three upright cards side by side, the site's own first page; on a phone each card has its name and a word", "// p87, p89: three upright cards, the site's own first page; on a phone the main one is wide on top and the other two, with a word each, stand under it")
i = s.index("const EarDeck = ({ cards }) =>"); j = s.index("\nconst EarDo = ", i)
s = s[:i] + """const EarDeck = ({ cards }) => <div className="ear-deck"><style>{EAR_DECK_CSS}</style>{cards.map((c) => <button key={c.id} type="button" className="ear-card" data-ear-do={c.id} data-main={c.main ? '1' : '0'} {...(c.attr || {})} onClick={c.go}>
  <EarCardPic id={c.id} done={c.done}/><span className="tx"><span className="nm">{c.title}</span><span className="ds"><span className="lg">{c.line}</span><span className="sm">{c.word}</span></span></span></button>)}</div>;""" + s[j:]
sub('<div data-ear-home="7"', '<div data-ear-home="8"')
sub("line: !plan.next.length ? t('Done for today ✓', '오늘은 끝 ✓') : plan.done.length ? t(left + ' to go', left + '개 남았어요') : t('Three short rounds, chosen for you.', '골라 드리는 짧은 세 판.'), word: !plan.next.length ? t('Done ✓', '끝 ✓') : plan.done.length ? t(left + ' to go', left + '개 남음') : t('3 rounds', '세 판'), go:",
    "attr: { 'data-ear-next': plan.next.length ? plan.next[0].x.id : '' }, line: !plan.next.length ? t('Done for today ✓', '오늘은 끝 ✓') : <>{t('Next: ', '다음: ')}<b>{t(plan.next[0].x.en, plan.next[0].x.ko)}</b><i>{plan.done.length ? t(left + ' to go', left + '개 남았어요') : t('3 short rounds', '짧은 세 판')}</i></>, go:")
sub("line('tomorrow', t('Tomorrow: ', '내일: '), tmr) : nxt ? line('next', t('Next: ', '다음: '), [nxt.x]) : null}", "line('tomorrow', t('Tomorrow: ', '내일: '), tmr) : null}")
sub("<div data-ear-way=\"\" style={{textAlign:'center',margin:'28px auto 0',maxWidth:520}}>", "<div data-ear-way=\"\" style={{textAlign:'center',margin:'clamp(18px, 3vw, 28px) auto 0',maxWidth:520}}>")
sub("line: t('Not sure? 14 questions at most.', '잘 모르겠다면, 많아야 14문제.'), word: t('Not sure?', '잘 모르겠다면'), go:", "line: <>{t('Not sure? Start here.', '모르겠다면 여기부터')}<i>{t('14 questions at most', '많아야 14문제')}</i></>, go:")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p89')
