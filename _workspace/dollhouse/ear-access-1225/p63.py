#!/usr/bin/env python3
"""p63: "Play with the music" (Ode to Joy) is out of ear training (her 26 Dec 2026 20:45 "오투조이 너무 뜬금 없나", 20:46 "난 오투조이 별론데"). On p62.
The home's row, its page and its code (PM_*, PlayMusic) go; the code stays in git (a0a47e8). Other pages that use the tune are not touched."""
import io, re, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'function PlayMusic()' not in s: sys.exit('already applied')
def cut(a, b, keep=''):
    global s
    if s.count(a) != 1: sys.exit('expected 1, found %d: %r' % (s.count(a), a[:80]))
    i = s.index(a); j = s.index(b, i); s = s[:i] + keep + s[j:]
cut("// ─── Play with the music (her 22 Dec", "// the ladder's step, lean:")
i = s.index("  if (mode === 'play') return <div data-ear-play-page>"); j = s.index("  </div>;\n", i) + len("  </div>;\n"); s = s[:i] + s[j:]
i = s.index('    <button type="button" data-ear-play onClick='); j = s.index("</button>", i) + len("</button>"); j = s.index("\n", j) + 1; s = s[:i] + s[j:]
s = s.replace("Rhythm reading levels 1-2, Ode to Joy. The rest", "Rhythm reading levels 1-2. The rest")
left = re.findall(r"\bPM(?:_[A-Z]+)?\b|\bpmBack\b|\bpmShuffle\b|\bPlayMusic\b|data-ear-play\b(?!-)", s)
print('left:', sorted(set(left)))
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p63 applied to', F)
