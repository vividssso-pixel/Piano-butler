# p32 (her 23 Dec 00:59 "응 다음" to the two calls): no title line above a clap pad, no "Not right / Correct" line under it.
import re, sys
P = 'drills.src.html'
s = open(P, encoding='utf-8').read()
def once(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('count %d for %r' % (c, a[:80]))
    s = s.replace(a, b)
titles = [
 ("else if (q.kind === 'clap') { title = t('Listen twice, then clap it back.', '두 번 듣고, 따라 쳐요.'); body = <LwClapPad", "else if (q.kind === 'clap') { title = null; body = <LwClapPad"),
 ("else if (q.kind === 'clap') { title = t('Listen twice, clap it back, then say two or three.', '두 번 듣고, 따라 치고, 두 박인지 세 박인지 말해요.'); body = <L2ClapPad", "else if (q.kind === 'clap') { title = null; body = <L2ClapPad"),
 ("else if (q.kind === 'clap2') { title = t('Listen twice, then clap it back.', '두 번 듣고, 따라 쳐요.'); body = <L2ClapPad", "else if (q.kind === 'clap2') { title = null; body = <L2ClapPad"),
 ("else { title = t('Listen twice, clap it back, then say two or three.', '두 번 듣고, 따라 치고, 두 박인지 세 박인지 말해요.'); body = <L4ClapPad", "else { title = null; body = <L4ClapPad"),
 ("else { title = t('Listen twice, clap it back, then say two or three.', '두 번 듣고, 따라 치고, 두 박인지 세 박인지 말해요.'); body = <L5ClapPad", "else { title = null; body = <L5ClapPad"),
 ("title = t('Two bars, heard twice: clap them back, then say two or three.', '두 마디를 두 번 듣고, 따라 치고, 두 박인지 세 박인지 말해요.'); body = <L4ClapPad", "title = null; body = <L4ClapPad"),
]
for a, b in titles: once(a, b)
once("function DrillFeedback({ given, isGame, drill, q }) {\n  return given.ok ?",
     "function DrillFeedback({ given, isGame, drill, q }) {\n  if (!isGame && q && q.answer === 'ok' && /^(clap|clap2|cbeat|cstrong|cshort)$/.test(q.kind || '')) return null;   // p32: the pad shows its own result\n  return given.ok ?")
open(P, 'w', encoding='utf-8').write(s)
print('p32 ok')
