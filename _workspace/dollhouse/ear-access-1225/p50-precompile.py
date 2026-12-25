#!/usr/bin/env python3
"""tools/precompile.js writes /ear-training/ open or held by tools/ear-open.json ({"open": true}; no file = held).
/ear-training/grade-4/ stays noindex either way: it is the same page opened at one grade."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'tools/precompile.js'
s = io.open(F, encoding='utf-8', newline='').read()
if 'ear-open.json' in s: sys.exit('already applied')
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep("  const earPage = (dir, ear, title, desc, url) => {", "  // opened and closed by _workspace/dollhouse/ear-access-1225/open.py; the flag keeps every later build as she left it\n  let earOpen = false; try { earOpen = JSON.parse(fs.readFileSync(path.join(__dirname, 'ear-open.json'), 'utf8')).open === true; } catch (e) {}\n  const earPage = (dir, ear, title, desc, url) => {\n    const robots = earOpen && dir === 'ear-training' ? 'index, follow' : 'noindex, nofollow';")
rep("'<meta name=\"robots\" content=\"noindex, nofollow\">');", "'<meta name=\"robots\" content=\"' + robots + '\">');")
rep("if (!/noindex, nofollow/.test(e)) throw new Error('ear page not held');", "if (!e.includes('<meta name=\"robots\" content=\"' + robots + '\">')) throw new Error('ear page robots line');")
rep("' (ear training, held)');", "' (ear training, ' + (robots === 'index, follow' ? 'OPEN' : 'held') + ')');")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p50-precompile applied to', F)
