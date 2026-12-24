#!/usr/bin/env python3
"""p47 (Dollhouse, 25 Dec 2026): the placement check follows the house's new room order.

Run AFTER `python3 _workspace/level-books/house_order_1224.py --go` (Library window 2's one-line patch to HB_GRADE_FLOORS;
her yes 23 Dec 23:11 and 24 Dec 18:31).

PLACE_PAPER (her 30 Nov: "every question from a drill of that level's own Handbook rooms"; paper and online, the same
questions; six a level, 5 or 6 right climbs):
  - "Until the bar line" (accidentals 4) is Sharps, flats and naturals' question. That room is now on the Prelim floor, so
    the question goes to Prelim's six with it. Prelim's easiest question gives way: "How many beats in a bar?"
    (time-signatures 1; "Dotted crotchets & single quavers" in the same six already needs the beats of a bar).
  - Grade 1's free place goes to the room that moved in, Finding the key: "Major key from sharps: name the key"
    (key-signatures 13, that room's own first drill).
Without this, a child who does not know sharps and flats can pass Prelim's six, miss the question in Grade 1's six and
be sent to the Grade 1 floor, where the room that teaches it no longer is.

    python3 p47.py [drills.src.html]
"""
import sys
PATH = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(PATH, encoding='utf-8').read(); n0 = len(s)
def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count: raise SystemExit('p47: expected %d of %r, found %d' % (count, old[:70], c))
    s = s.replace(old, new)
if '"hbr-n-B1", "hbr-L1", "hbr-E1"' not in s: raise SystemExit('p47: run house_order_1224.py --go first (the floors are still in the old order)')
rep("  ['Prelim', [['reading-steps', 2], ['note-values', 7], ['time-signatures', 1], ['signs', 3], ['scales', 9], ['chords', 1]]],",
    "  ['Prelim', [['reading-steps', 2], ['note-values', 7], ['signs', 3], ['accidentals', 4], ['scales', 9], ['chords', 1]]],   // p47: Sharps, flats and naturals is a Prelim room now; its question came down with it")
rep("  ['Grade 1', [['ledger-lines', 3], ['accidentals', 4], ['intervals', 1], ['key-signatures', 2], ['six-eight', 3], ['chords', 3]]],",
    "  ['Grade 1', [['ledger-lines', 3], ['intervals', 1], ['key-signatures', 2], ['key-signatures', 13], ['six-eight', 3], ['chords', 3]]],   // p47: Finding the key is a Grade 1 room now")
open(PATH, 'w', encoding='utf-8').write(s)
print('p47 ok: %d -> %d chars' % (n0, len(s)))
