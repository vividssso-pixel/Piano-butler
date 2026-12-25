#!/usr/bin/env python3
"""p59: ear training (her 26 Dec 2026 00:11 "1,2 응"). On p58. Patches drills.src.html AND tools/precompile.js.
  menu       the ear pages wear the site's own header (lib/pb-header.css, the same markup as every other page): one line on a phone.
             They still had the header of before 23 Dec; every other page was already right.
  remember   Grades 7-8 "Remember the phrase", one thing at a time (ear pages only): the button; the music and the clock; the boxes and the
             keys; the result with the music. Before, the empty boxes and the keyboard stood there from the start."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
P = sys.argv[2] if len(sys.argv) > 2 else 'tools/precompile.js'
s = io.open(F, encoding='utf-8', newline='').read(); q = io.open(P, encoding='utf-8', newline='').read()
if 'pbh-nav' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
i = s.index("  const navA = (href, label, on) => <a href={href}"); j = s.index("\n", i) + 1; s = s[:i] + s[j:]
i = s.index("    <header data-ear-sign style={{display:focus ?"); j = s.index("    </header>\n", i) + len("    </header>\n")
s = s[:i] + """    <header className="pbh" data-ear-sign style={focus ? {display:'none'} : undefined}><div className="pbh-in">
      <a className="pbh-logo" href="/"><svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" strokeWidth="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" strokeWidth="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a>
      <nav className="pbh-nav" aria-label="Site"><a href="/">Find pieces</a><a className="on" href="/practise.html">Learn &amp; Practise</a><a href="/printables.html">Books &amp; Sheets</a></nav>
    </div></header>
""" + s[j:]
a = """    e = one(e, '<script id="app-js"', '<script>window.PB_EAR"""
if q.count(a) != 1: sys.exit('precompile: %d' % q.count(a))
q = q.replace(a, """    e = one(e, '<meta name="robots" content="' + robots + '">', '<meta name="robots" content="' + robots + '">\\n  <link rel="stylesheet" href="/lib/pb-header.css?v=1223b">');   // the site's one header (p59)
""" + a)
# ── Remember the phrase ──
i = s.index("function L7MemPad({"); j = s.index("\n}\n", i); b = s[i:j]
def br(a, c):
    global b
    if b.count(a) != 1: sys.exit('mem: expected 1, found %d: %r' % (b.count(a), a[:80]))
    b = b.replace(a, c)
br("  const show = phase === 'look' ||", "  const onEar = !!React.useContext(EarPlayCx);   // one thing at a time there\n  const show = phase === 'look' ||")
br("      <div style={{minHeight:96,display:'flex'", "      {!(onEar && phase === 'ready') && <div style={{minHeight:96,display:'flex'")
br("phase === 'play' ? '?' : '·'}</span>)}</div>}</div>", "phase === 'play' ? '?' : '·'}</span>)}</div>}</div>}")
br("      <SpKb lo={lo} hi={hi} W={18}", "      {(!onEar || phase === 'play') && <SpKb lo={lo} hi={hi} W={18}")
br("label={t('Play it back', '쳐서 돌려주기')}/>", "label={t('Play it back', '쳐서 돌려주기')}/>}")
br("""<button className="ghost-btn" style={spBtn} onClick={ready}>""", """<button className="ghost-btn" data-first="1" style={spBtn} onClick={ready}>""")
s = s[:i] + b + s[j:]
io.open(F, 'w', encoding='utf-8', newline='').write(s); io.open(P, 'w', encoding='utf-8', newline='').write(q); print('p59 applied to', F, 'and', P)
