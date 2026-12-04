# Key dialogues, review fixes (her yes 4 Dec: "전부, 헷갈릴 만한 건 다 부연설명, 유머 잃지 않고"). Page text only; no audio.
# Updates DIALOG in learn-dialog-1203.py and the dialogue block in the generated learn-preview pages.
import runpy, html, re, os, sys
R = os.path.dirname(os.path.abspath(__file__)); DP = R + '/learn-dialog-1203.py'; LP = R + '/../learn-preview/'
NEW = {
 'P2': (None, "The one nearest the middle: Middle C, your home. From one C to the next is an octave: eight white keys, counting both Cs."),
 'P5': (None, "Not at all. Line to the very next space is a step; line to the very next line is a skip. Read the distance, not every name."),
 'P7': (None, "A semitone: the very next key, black or white. Two semitones make a tone. E to F and B to C have no black key between, so they are semitones already."),
 'P8': (None, "The same key under another name, Miss Clara; a fine disguise. A sharp lifts a note one semitone, a flat lowers it one, and a natural sends it home."),
 'P9': (None, "On the calendar, yes. In music we count both ends: Monday, Tuesday, Wednesday, three. So C to E is a third, and C to G a fifth."),
 'P10': (None, "Very nearly. Measured up from the key note of a major scale, fourths, fifths and octaves are perfect and the rest are major. Make a major one a semitone smaller and it is minor."),
 'T1': (None, "With the crotchet as the beat: semibreve four, minim two, crotchet one, quaver a half. Each note lasts half as long as the one before."),
 'T2': ("Four beats of nothing. That was the hard part.", "Silence takes practice, Miss Clara. A rest is a silence you still count, and every note has a rest of the same length."),
 'T3': (None, "A dot adds half of the note again. So a dotted minim is two plus one: three crotchet beats. A dotted crotchet is one and a half."),
 'T12': ("It jumped over beat two!", "It did, and that is syncopation: the accent lands off the beat. Keep your count steady and every note arrives on time."),
 'B1': (None, "Bar lines fence the beats into equal bars, and beat one of each bar is the strong one. And a long note keeps counting through every beat it holds."),
 'T6': (None, "More like a train ticket. The bottom number names the kind of note; the top says how many of them fill each bar. Four-four: four crotchets a bar."),
 'T10': (None, "A very small one: the upbeat before the first full bar. The last bar is usually short by the same amount, politely giving those beats back."),
 'B2': (None, "And paper. Two dots by a double bar mean: go back to the matching dots, or to the start, and play it again. First- and second-time bars show the way out."),
}
D = runpy.run_path(DP)['DIALOG']; src = open(DP, encoding='utf-8').read(); n = 0
def find1(hay, text):
    for v in (html.escape(text), html.escape(text, quote=False), text):
        if hay.count(v) == 1: return v
    raise SystemExit('not found once: ' + text[:50])
for k, (c, b) in NEW.items():
    (_, oc), (_, ob) = D[k]; page = LP + k.lower() + '.html'; h = open(page, encoding='utf-8').read()
    i = h.index('class="dlg"'); j = h.index('</div>', i); blk = h[i:j]
    for old, new in ((oc, c), (ob, b)):
        if new is None or new == old: continue
        v = find1(blk, old); blk = blk.replace(v, html.escape(new, quote=('&#x27;' in v or '&quot;' in v)))
        r = '"' + old + '"'; assert src.count(r) == 1, (k, r); assert '"' not in new; src = src.replace(r, '"' + new + '"'); n += 1
    open(page, 'w', encoding='utf-8').write(h[:i] + blk + h[j:])
open(DP, 'w', encoding='utf-8').write(src); print('lines changed', n)
