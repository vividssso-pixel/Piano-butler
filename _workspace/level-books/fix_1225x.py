#!/usr/bin/env python3
"""Whole Workbook, 25 Dec 2026 night: one clear answer to every question (Library window 2; her 18:08
"최대한 딱떨어지게 질문이든 답이든 그리고 쉽게 이해할 수 있게끔이 목적").

    python3 fix_1225x.py <workbook.pdf> <out dir>

1 The open tasks ("Say it", "Explain it") become "Complete it": words to choose from, one right word a space.
2 Questions two answers fitted now have one: pp. 44, 54 (time signatures), 120 (which piece), 138 (which song), and what the
  fresh reviewer found (review 15): pp. 7, 48, 49, 59, 65, 92, 95, 114, 118, 127, 134, 139, 142; boxes too small for the word: 9, 70, 119, 142. p. 53's Remember line with Handbook p. 57's.
3 The answers pages (27, 28, 42, 56, 72, 81, 112, 113, 129, 144) are set again from answers_1225.json: the exercise's
  number in coral, in page order, the worked first answer included, no answer broken over two lines.
"""
import sys, os, json, re
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
import fix_1225w as W
from fix_1225w import runs, cut, find, say, shapes, log, LOG
from fix_1225 import take_out
NAVY, CORAL, GREY = T.rgb(0x26296b), T.rgb(0xe4572e), T.rgb(0x6d6f9c)
HAIR = (0.8863, 0.8667, 0.8157); BLANK = (0.7255, 0.7333, 0.8275)
T.FILES['S'] = 'signs.ttf'; SIGNS = '♯♭♮✓✗→♩'
ANS = json.load(open(os.path.join(HERE, 'answers_1225.json'), encoding='utf-8'))


def pieces(text, key):
    out = []
    for ch in text:
        k = 'S' if ch in SIGNS else key
        if out and out[-1][1] == k: out[-1][0] += ch
        else: out.append([ch, k])
    return out


def wid(text, key, size): return sum(T.width(t, k, size) for t, k in pieces(text, key))


def put(page, x, y, text, key, size, color):
    for t, k in pieces(text, key): x = T.write(page, x, y, t, k, size, color)[1]
    return x


# 1 --- (page, the old title, what to choose from, the sentences: ___ is a blank)
OPEN = [
    (8, 'Say it', 'two · three · left · right', ['Find a group of ___ black keys. F is the white key just to its ___.']),
    (18, 'Say it', 'black · next', ['F is the very ___ key after E.', 'There is no ___ key between them, so E to F is a semitone.']),
    (30, 'Say it', 'beat · tempo', ['The ___ is the steady pulse you tap.', 'The ___ is how fast it goes.']),
    (32, 'Say it', 'semibreve · semiquaver · longer · shorter', ['The longest note on Handbook p. 40 is the ___.', 'The shortest is the ___. Each flag makes a note ___.']),
    (49, 'Say it', 'beat · length', ['Beams show where each ___ begins. They never change a note’s ___.']),
    (68, 'Explain it', 'C · D · E · on · before', ['Upper mordent on D: play D, then ___, then ___, quickly.', 'The first note is played ___ the beat.']),
    (69, 'Say it', 'acciaccatura · appoggiatura', ['With a slash, crushed in as fast as you can: an ___.', 'No slash, leaning for about half the time: an ___.']),
    (100, 'Say it', 'key · sharp', ['A guest is a note that does not belong to the ___.', 'In C major, F♯ is a guest: C major has no ___ in it.']),
    (105, 'Say it', 'main · passing · strong · weak', ['Choose the chord that holds the ___ notes of the bar.', 'If they disagree, trust the note on a ___ beat.']),
    (122, 'Explain it', 'once · cadence · new', ['A sharp or flat that comes only ___ is just passing.', 'If it keeps coming back, then a ___ follows, you are in a ___ key.']),
    (131, 'Explain it', 'same · different · hand', ['Write your fingering in and play it the ___ way every time.', 'Then your ___ learns the piece faster.']),
    (140, 'Explain it', 'beat · back', ['If I slip, I keep the ___ going.', 'I never go ___ to fix it.']),
    (137, 'Explain it', 'top · middle · bright · dark', ['Major and minor chords differ by the ___ note.', 'Major sounds ___. Minor sounds ___.']),
]


def complete(doc, n, title, bank, lines):
    p = doc[n - 1]; t = [r for r in runs(p) if r[3].strip() == title and r[4][0]["size"] > 12.5]; assert len(t) == 1, (n, t); t = t[0]; num = [r for r in runs(p) if r[0] == t[0] and r[1] < 50][0]
    below = sorted(r[0] for r in runs(p) if r[0] > t[0] + 45 and r[1] < 60 and r[4][0]['size'] > 12.5) + [790.0]
    rules = [d for d in p.get_drawings() if d['rect'].width > 500 and d['rect'].height < 1.2 and t[0] + 25 < d['rect'].y0 < (below[0] - 20 if below[0] < 780 else 785)]
    gaps = [rules[0]] if rules else []
    for d in rules[1:]:                                                     # the writing lines only: 20 to 28 pt apart (the next exercise's own rule comes closer)
        if 20 < d['rect'].y0 - gaps[-1]['rect'].y0 < 28: gaps.append(d)
    assert 2 <= len(gaps) <= 3, (n, [d['rect'].y0 for d in rules])
    foot = gaps[-1]['rect'].y1; top = t[0]
    for r in [r for r in runs(p) if top + 5 < r[0] < foot and r[4][0]['size'] < 12]: cut(p, r)
    for d in gaps: take_out(p, [d['rect']], pad=2.0)
    p.wrap_contents(); s = t[4][0]; cut(p, t); T.write(p, t[1], s['origin'][1], 'Complete it', 'B', s['size'], NAVY)
    y = top + 17.25
    x = T.write(p, 43.5, y, 'Write one word in each space. Choose from: ', 'R', 11.25, NAVY)[1]; put(p, x, y, bank + '.', 'B', 11.25, NAVY)
    y += 6.0; sh = p.new_shape(); n_blank = 0
    for ln in lines:
        y += 25.5; x = 43.5
        for k, part in enumerate(ln.split('___')):
            if k: w = 108.0 if n in (32, 69) else 78.0; sh.draw_rect(fitz.Rect(x + 2, y + 2.25, x + 2 + w, y + 3.0)); x += w + 4; n_blank += 1
            x = put(p, x, y, part, 'R', 11.25, NAVY)
        assert x < 552.5, (n, ln, x)
    sh.finish(fill=BLANK, color=None, width=0); sh.commit(); assert y + 4 <= max(foot, 0) + 6, (n, y, foot)
    a = ANS[str(n)]; k = num[3].strip(); mine = [v for q, v in a if q == k]; assert len(mine) == 1 and len(re.split(' · ', mine[0])) == n_blank, (n, mine, n_blank)
    assert all(w in bank.split(' · ') for w in mine[0].split(' · ')), (n, mine, bank)
    log(n, f'{title}: an open question with {len(gaps)} writing lines', 'Complete it: ' + ' / '.join(lines) + f' [{bank}]', [42, top - 11, 553, max(foot, y + 5) + 1])


def reline(doc, n, words, parts):
    """A sentence whose answer had to go in a box 12 mm wide: written again with writing lines (a number = a line that wide)."""
    p = doc[n - 1]; f = find(p, words); y = f[0]; mine = [r for r in runs(p) if r[0] == y]
    for r in mine: cut(p, r)
    B = [d for d in p.get_drawings() if y - 20 < d['rect'].y0 < y and 20 < d['rect'].width < 40 and 18 < d['rect'].height < 26]; assert B, (n, words)
    for d in B:
        if d['type'] == 's': take_out(p, [d['rect'] + (-0.6, -0.6, 0.6, 0.6)], pad=2.0)
    p.wrap_contents(); x = 43.5; sh = p.new_shape()
    for q in parts:
        if isinstance(q, (int, float)): sh.draw_rect(fitz.Rect(x + 3, y + 2.25, x + 3 + q, y + 3.0)); x += q + 6
        else: x = put(p, x, y, q, *(('B', 11.25, CORAL) if q == '[left]' else ('R', 11.25, NAVY)))
    sh.finish(fill=BLANK, color=None, width=0); sh.commit(); assert x < 552.5, (n, x)
    log(n, words + ' [a box 12 mm wide]', 'a writing line', [42, y - 17, 553, y + 8])


def redo(doc, n, words, new, second=None):
    """A whole line written again (it may hold signs)."""
    p = doc[n - 1]; r = find(p, words); cut(p, r); p.wrap_contents(); x = put(p, r[1], r[4][0]['origin'][1], new, 'R', r[4][0]['size'], NAVY); assert x < 552.8, (n, new, x)
    log(n, r[3], new, [r[1] - 1, r[0] - 12, max(x, r[2]) + 1, r[0] + 5])


# 3 ---
def layout_rows(size=10.5, lead=14.25, right=548.0, x0=110.5):
    """page -> its lines, each a list of (x, text, key, colour): exercises follow one another on a line with a clear gap;
    one that would not fit whole starts a new line; an answer never breaks."""
    out = {}
    for n, items in ANS.items():
        lines = [[]]; x = x0
        for q, a in items:
            sep = re.compile(r'( · |; |, (?=[a-z♯♭]{4,}))'); head = 18.0 if q.isdigit() else wid(q, 'B', size) + 5.5; whole = head + wid(a, 'R', size)
            if x > x0 and x + 17 + whole > right: lines.append([]); x = x0
            elif x > x0: x += 17
            lines[-1].append((x, q, 'B', CORAL)); x += head; hang = x
            bits = re.split(r'(?<= ·) |(?<=;) ', a); cur = ''
            for b in bits:
                t = (cur + ' ' + b) if cur else b
                if x + wid(t, 'R', size) > right and cur: lines[-1].append((x, cur, 'R', NAVY)); lines.append([]); x = hang = x0 + head; cur = b
                else: cur = t
            assert x + wid(cur, 'R', size) <= right + 2, (n, q, cur, x + wid(cur, 'R', size))
            lines[-1].append((x, cur, 'R', NAVY)); x += wid(cur, 'R', size)
        out[int(n)] = lines
    return out


PARTS = [((27, 28), 5, 25), ((42,), 29, 40), ((56,), 43, 54), ((72,), 57, 70), ((81,), 73, 79), ((112, 113), 82, 110), ((129,), 114, 127), ((144,), 130, 142)]
NOTE = ('The number on a coral disc is the exercise. The answers follow the order on the page, with the one already done for you. '
        'Tasks to play, to tick, to plan or to find in your own music have no single answer, so they are not here.')


def answers(doc):
    size, lead, pad = 10.5, 14.25, 7.5; rows = layout_rows(size, lead); seen = set()
    for pages, a, b in PARTS:
        mine = [n for n in sorted(rows) if a <= n <= b]; seen |= set(mine); need = {n: len(rows[n]) * lead + pad for n in mine}
        tops = []
        for k, ap in enumerate(pages):
            p = doc[ap - 1]; top = min(d['rect'].y1 for d in p.get_drawings() if d['rect'].width > 400 and d['rect'].height < 1.2 and (110 if k == 0 else 80) < d['rect'].y0)
            old = [r for r in runs(p) if top < r[0] < 800]; D = [d for d in p.get_drawings() if d['type'] == 'f' and d['rect'].height < 1.2 and d['rect'].width > 50 and top + 1 < d['rect'].y0 < 780]
            p.add_redact_annot(fitz.Rect(40, top + 1, 556, 789)); p.apply_redactions(images=0, graphics=0, text=0)
            for d in D: take_out(p, [d['rect']], pad=2.0)
            Q = [d for d in p.get_drawings() if d['type'] == 'f' and 11 < d['rect'].width < 13 and 11 < d['rect'].height < 13 and top < d['rect'].y0 < 789]        # the discs of an earlier setting
            for d in Q: take_out(p, [d['rect']], pad=0.6)
            left = [r[3] for r in runs(p) if top < r[0] < 789]; assert not left, left
            p.wrap_contents(); tops.append(top); log(ap, f'{len([r for r in old if r[1] < 60 and r[3].startswith("p.")])} rows of answers', 'the rows set again by exercise number', [42, top + 0.6, 553.5, 789])
        total = sum(need.values()); half = total / len(pages); k = 0; y = tops[0]; used = 0
        room = [789 - 48 - t for t in tops]
        for n in mine:
            if k + 1 < len(pages) and y - tops[k] + need[n] > min(room[k], max(half, total - room[-1]) + 20): k += 1; y = tops[k]
            p = doc[pages[k] - 1]; T.write(p, 49.5, y + 14.25, f'p. {n}', 'B', size, CORAL)
            for j, ln in enumerate(rows[n]):
                for x, t, key, col in ln:
                    if key == 'B' and t.isdigit():                          # the exercise's number on a disc: told apart from an answer that is a number, in black and white too
                        c = p.new_shape(); c.draw_circle((x + 6.2, y + 14.25 + j * lead - 3.7), 6.0); c.finish(fill=CORAL, color=None, width=0); c.commit(); T.write(p, x + 6.2, y + 14.25 + j * lead - 0.7, t, 'B', 8.5, (1, 1, 1), align='C')
                    else: put(p, x, y + 14.25 + j * lead, t, key, size, col)
            y += need[n]; assert y - tops[k] <= room[k], (pages[k], n, y)
            sh = p.new_shape(); sh.draw_rect(fitz.Rect(43.5, y, 552.0, y + 0.75)); sh.finish(fill=HAIR, color=None, width=0); sh.commit(); y += 0.75
            if n == mine[-1] or (k + 1 < len(pages) and False): pass
            last = y; ends = {**(locals().get('ends') or {}), pages[k]: y}
        for ap in pages:
            y = ends[ap] + 15.0; cur = ''
            for w in NOTE.split():
                if T.width(cur + ' ' + w, 'R', 10.125) > 505: T.write(doc[ap - 1], 43.5, y, cur, 'R', 10.125, GREY); y += 14.0; cur = w
                else: cur = (cur + ' ' + w).strip()
            T.write(doc[ap - 1], 43.5, y, cur, 'R', 10.125, GREY); print('answers p.', ap, 'ends at', round(y))
            assert y < 789
        ends = {}
    assert seen == set(rows), set(rows) - seen


def main(doc):
    # 2 --- one answer each
    say(doc, 44, 'Each line is one full bar. Write a time signature that fits. The first is done.', 'Each line is one full bar, and each note is one beat. Write the time signature. The first is done.')
    say(doc, 54, 'Write a time signature for each bar, then circle the compound ones (one more mark).', 'Each note is one beat. Write each time signature, then circle the compound ones (one more mark).')
    say(doc, 138, 'Write a song that has each interval near its start. The first is done.', 'Write the song that Handbook p. 133 gives for each interval. The first is done.')
    say(doc, 120, 'Listen to a piece by Bach and one by Mozart. Which has two tunes woven together?', 'Listen to Bach’s Invention No. 1 and Mozart’s Sonata K. 545. Which has two tunes woven together?')
    say(doc, 53, 'jump back at the sign, stop at Fine', 'jump back at D.C. or D.S., stop at Fine')
    # after the reviewer (review 15): a second answer was as right, or the question was unclear
    say(doc, 110, 'answers on page 112', 'answers on page 113')
    redo(doc, 48, 'Count 5/4 as 3 + 2', 'Count 5/4 as 3 + 2 and 7/8 as 2 + 2 + 3. Start again at 1 in each group. The first of each is done.')
    redo(doc, 49, 'if the grouping shows the beats', 'Circle ✓ if you can see the middle of the bar, ✗ if a beam hides it. The first is done.')
    say(doc, 59, 'Each mark is drawn under a note. Write its name and how to play it. The first row is done.', 'Each mark is under one note, or two different notes. Write its name and how to play it. The first is done.')
    reline(doc, 65, 'It comes up in bar', ['It comes up for the last time in bar ', 44, '.']); say(doc, 127, 'note.', 'note (key or top).', y=376.5); say(doc, 134, '.', '(up or down).', y=426.8, x=308.1)
    say(doc, 92, 'Play each chord on C and write its word: dreamy, bluesy, mellow, searching or spooky. Use each word', 'Play each chord on C and write its word from Handbook p. 92: dreamy, bluesy, mellow, searching'); say(doc, 92, 'once.', 'or spooky. Use each word once.', y=603.0)
    p = doc[63]; r = find(p, 'restless, agitated'); F = r[4][-1]; assert F['text'].strip() == 'F'; b = F['bbox']; cut(p, [r[0], b[0] + 0.6, b[2] - 0.6, 'F', [F]]); g = find(p, 'gracefully', y=372.0); cut(p, g); p.wrap_contents()
    x = T.write(p, 43.5, 372.0, 'F', 'B', 11.25, NAVY)[1]; T.write(p, x, 372.0, ' gracefully', 'R', 11.25, NAVY); log(64, 'F | gracefully, on two lines', 'F gracefully', [b[0] - 1, 344, b[2] + 1, 359], [42, 361, 115, 376])
    redo(doc, 95, 'Write the 9th, 11th and 13th', 'Keep skipping one letter: write the 9th, 11th and 13th. The first row is done. On F, the 11th is B♭.')
    say(doc, 114, 'higher.', 'higher (step or skip).'); say(doc, 142, 'a song that starts with a perfect 4th', 'the song for a perfect 4th on Handbook p. 133')
    for y, t in ((275.2, 'feel one bar of the beat'), (303.0, 'stand and bow'), (330.8, 'breathe out slowly'), (358.5, 'play the first note')):
        r = min((r for r in runs(doc[138]) if 49 < r[1] < 50 and r[4][0]['size'] < 12), key=lambda r: abs(r[0] - y)); say(doc, 139, r[3].strip(), t, y=r[0], x=r[1])
    say(doc, 7, 'How many of each?', 'How many whole groups of each?'); say(doc, 120, 'tick each one you can do', 'tick a circle each day')
    say(doc, 118, 'Write how each bar relates to the one before. The first is done.', 'Write repetition, sequence or contrast for each bar. The first is done.')
    say(doc, 82, 'Play one, skip one, play one: that is a triad.', 'Play one, skip one, play one, skip one, play one: a triad.')
    reline(doc, 9, 'The last key at the top is', ['The last key at the top is ', 78, '. It comes just after the last group of ', 44, ' black keys.'])
    reline(doc, 70, 'Andante means at a', ['Andante means at a ', 90, ' pace.']); reline(doc, 70, 'A curve over different notes is a', ['A curve over different notes is a ', 90, '.']); reline(doc, 70, 'A trill goes back and forth', ['A trill goes back and forth with the note ', 90, '.'])
    reline(doc, 119, 'The other hand plays', ['The other hand plays ', 90, ' (chords or a tune).']); reline(doc, 142, 'Practise the', ['Practise the ', 90, ' bar first.'])
    for o in OPEN: complete(doc, *o)
    answers(doc)


if __name__ == '__main__':
    doc = fitz.open(sys.argv[1]); os.makedirs(sys.argv[2], exist_ok=True); main(doc)
    doc.save(os.path.join(sys.argv[2], 'wb.pdf'), garbage=3, deflate=True); json.dump(LOG, open(os.path.join(sys.argv[2], 'fix-1225x.json'), 'w'), ensure_ascii=False, indent=1)
    print(len(LOG), 'changes on', len({e['page'] for e in LOG}), 'pages')
