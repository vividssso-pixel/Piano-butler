#!/usr/bin/env python3
"""Nightly rooms run, 24 Dec 2026 (Dollhouse; board: "note-names level 1 gives its answer away by position").

Her 23 Dec 22:28: the seven letter buttons sit right under the seven white keys, in the keys' order (C D E F G A B),
so the button under the lit key is the answer. The Library decided (her 23:15 "너가 생각해서 해줘"): the letters in the
order A B C D E F G, in a row that stands apart from the keys. This puts that into the drill itself
(NoteNameQuestion, "name the key" on white-key levels: note-names levels 1 and 3), so the open learn/p1.html,
learn/p2.html, the house and every other place that opens the drill get it, not only the Library's sample page.

The row: at most 420 px wide, centred, 26 px under the keys; under 440 px of screen it is two rows (4 + 3), as the
Library's sample page does. Black-key levels (12 names, 4 columns) are unchanged. Nothing else changes.

Usage (from the repo root):  python3 _workspace/night-1224/nightly/p-nn-letters.py [drills.src.html]
then: NODE_OPTIONS=--max-old-space-size=3000 node --stack-size=8000 tools/precompile.js
Stops without writing if the source is not as expected (each old text must occur exactly once).
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(p, encoding='utf-8').read()
EDITS = [
 ("  const choices = level.black ? PC_INFO : PC_INFO.filter(p => p.white);\n  const promptStyle = pixel",
  "  // her 23 Dec 22:28: the letters must not sit under their keys in the keys' order (the button under the lit key was the answer):\n"
  "  // white-key names go in the order A B C D E F G, in a shorter centred row apart from the keys (night run 24 Dec)\n"
  "  const choices = level.black ? PC_INFO : PC_INFO.filter(p => p.white).slice().sort((a, b) => 'ABCDEFG'.indexOf(a.names[0]) - 'ABCDEFG'.indexOf(b.names[0]));\n"
  "  const promptStyle = pixel"),
 ("        <TapKeyboard octaves={level.octaves} marks={marks} pixel={pixel} />\n        <div style={{display:'grid',gridTemplateColumns:'repeat(' + (level.black ? 4 : 7) + ',1fr)',gap:6,marginTop:14}}>",
  "        <TapKeyboard octaves={level.octaves} marks={marks} pixel={pixel} />\n"
  "        {!level.black && <style>{'.nn-letters{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;max-width:420px;margin:26px auto 0}.nn-letters>button{min-height:48px}@media (max-width:440px){.nn-letters{grid-template-columns:repeat(4,minmax(0,1fr))}}'}</style>}\n"
  "        <div className={level.black ? undefined : 'nn-letters'} style={level.black ? {display:'grid',gridTemplateColumns:'repeat(4,1fr)',gap:6,marginTop:14} : undefined}>"),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1: sys.exit('STOP: expected 1 occurrence, found %d of: %r' % (n, old[:80]))
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('patched', p)
