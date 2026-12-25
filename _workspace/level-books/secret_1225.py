#!/usr/bin/env python3
"""The Secret word, 25 Dec 2026 (Library window 2; her 20:01 "심플하면서 재미요소 잃지 않게 단순한 구조로").

    python3 secret_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of early_1225.py)

57 True-or-false blocks looked and worked like a test. The same statements are now one small game with one shape on every page:
each line has a letter under TRUE and a letter under FALSE; circle the right one, read down, and a word of the room appears. The
word tells the child that every line is right. Nothing is added; the eight Reviews keep T and F (they are marked). A wrong choice
never spells another word (checked against a word list). The answers pages are set again from answers_1225.json."""
import sys, os, json, re, random, itertools, shutil
import pymupdf as fitz
from wordfreq import zipf_frequency
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T
import fix_1225w as W, fix_1225x as X
from fix_1225w import runs, cut, log
NAVY, CORAL, GREY, LAV = T.rgb(0x26296b), T.rgb(0xe4572e), T.rgb(0x6d6f9c), T.rgb(0x8a8cb0)
WORDS = {(5, 4): 'HAND', (8, 3): 'KEYS', (9, 3): 'HIGH', (11, 3): 'CLEF', (13, 3): 'KEY', (15, 3): 'NOTE', (16, 3): 'LINE', (18, 3): 'TONE', (21, 3): 'STEP',
         (30, 2): 'BEAT', (32, 2): 'STEM', (35, 2): 'DOTS', (37, 3): 'TRIO', (38, 5): 'POP', (47, 4): 'BARS', (48, 3): 'FIVE', (49, 3): 'BEAM', (51, 3): 'SIGN', (52, 2): 'BACK',
         (58, 3): 'LOUD', (60, 2): 'JOIN', (60, 4): 'HOLD', (61, 3): 'SLUR', (63, 3): 'RUN', (64, 3): 'MOOD', (66, 3): 'TOE', (68, 3): 'GEM', (69, 2): 'LEAN',
         (73, 4): 'HOME', (74, 4): 'WET', (75, 4): 'FLAT', (76, 2): 'LAST', (77, 4): 'TWO', (87, 2): 'ROOT', (100, 2): 'PULL', (101, 4): 'LEND', (105, 2): 'BAND', (109, 2): 'BLUE',
         (114, 3): 'SEED', (115, 5): 'ASK', (116, 3): 'TALK', (118, 3): 'DUO', (120, 2): 'AIR', (122, 2): 'NEW', (124, 2): 'MAP', (124, 4): 'FORM', (126, 2): 'ERA',
         (131, 3): 'ONE', (132, 4): 'TRY', (133, 2): 'LOG', (134, 3): 'EYE', (135, 4): 'SEE', (137, 2): 'EAR', (137, 4): 'HEAR', (138, 3): 'SONG', (139, 3): 'BOW', (141, 2): 'STAR'}
XT, XF = 506.0, 538.0
A = X.ANS


def decoys(word, key):
    """One other letter a line, from everyday letters, so that no mix with a wrong choice is a word."""
    rnd = random.Random(f'{key}{word}')
    for _ in range(20000):
        d = [rnd.choice([c for c in 'AEIORSTLNCDMPBGHKUW' if c not in word]) for _ in word]
        if len(set(d)) < len(d): continue
        mixes = [''.join(m) for m in itertools.product(*zip(word, d))]
        if all(zipf_frequency(m.lower(), 'en') < (1.3 if len(word) > 3 else 2.2) for m in mixes if m != word): return d
    best = None                                                             # three letters: nearly every mix is somebody's abbreviation; keep the words a child knows out
    for _ in range(20000):
        d = [rnd.choice([c for c in 'AEIORSTLNCDMPBGHKUW' if c not in word]) for _ in word]
        if len(set(d)) < len(d): continue
        v = max(zipf_frequency(''.join(m).lower(), 'en') for m in itertools.product(*zip(word, d)) if ''.join(m) != word)
        if best is None or v < best[0]: best = (v, d)
    print('  best only', key, word, best); return best[1]


def main(doc):
    done = 0; table = []
    for (n, k), word in WORDS.items():
        p = doc[n - 1]; p.wrap_contents(); R = runs(p); num = sorted(r[0] for r in R if r[1] < 50 and r[4][0]['size'] > 12.5 and r[3].strip().isdigit() and r[4][0]['color'] == 0xe4572e)
        y0 = [r[0] for r in R if r[1] < 50 and r[4][0]['size'] > 12.5 and r[3].strip() == str(k)][0]; y1 = ([y for y in num if y > y0] + [800])[0]
        rows = [r for r in R if y0 < r[0] < y1 and r[1] > 515 and re.fullmatch(r'T\s+F', r[3].strip())]; assert len(rows) == len(word), (n, k, len(rows))
        row = [r for r in A[str(n)] if r[0] == str(k)][0]; key = row[1].split(':')[0].split(); assert len(key) == len(word) and set(key) <= {'T', 'F'}, (n, k, row)
        ttl = [r for r in R if r[0] == y0 and 52 < r[1] < 80][0]; ins = [r for r in R if y0 + 10 < r[0] < rows[0][0] - 10]; assert len(ins) == 1, (n, k, ins)
        for r in rows + [ttl] + ins: cut(p, r)
        s = ttl[4][0]; T.write(p, ttl[1], s['origin'][1], 'Secret word', 'B', s['size'], NAVY)
        m = re.search(r'Not sure\? Read Handbook .* again\.', ins[0][3]); yi = ins[0][4][0]['origin'][1]
        text = 'True or false? Circle the letter. Read down. Write the word.' + ((' ' + m.group(0).replace('Not sure? Read ', '').replace(' again', '')) if m else ''); x = T.write(p, 43.5, yi, text, 'R', 11.25, NAVY)[1]; assert x < 495, (n, text, x)
        for cx, t in ((XT, 'TRUE'), (XF, 'FALSE')): T.write(p, cx, yi + 1.0, t, 'B', 7.0, LAV, align='C')
        dec = decoys(word, n)
        for r, c, d, v in zip(rows, word, dec, key):
            y = r[4][0]['origin'][1]; a, b = (c, d) if v == 'T' else (d, c); T.write(p, XT, y, a, 'B', 11.25, NAVY, align='C'); T.write(p, XF, y, b, 'B', 11.25, NAVY, align='C')
        sh = p.new_shape(); w = 17.0; x0 = 503.0 - len(word) * (w + 3.0)
        for j in range(len(word)): sh.draw_rect(fitz.Rect(x0 + j * (w + 3.0), y0 - 12.6, x0 + j * (w + 3.0) + w, y0 + 3.6))
        sh.finish(color=NAVY, fill=(1, 1, 1), width=0.75); sh.commit()
        row[1] = ' '.join(key) + ': ' + word; done += 1; table.append((n, k, word, ''.join(dec)))
        log(n, f'{ttl[3]}: T or F, {len(word)} lines', f'Secret word: {word}', [42, y0 - 14.5, 553, rows[-1][0] + 5])
    for n, old, new in ((105, 'C and G live in two of the three chords.', 'C and G each live in two of the three chords.'), (109, 'The blues is eight bars long.', 'The basic blues pattern is eight bars long.'),
                        (76, 'One flat on its own is F major.', 'The major key with one flat is F major.'), (76, 'With sharps, the key is one key above', 'With sharps, the major key is one key above'),
                        (68, 'The main note still lands on time.', 'An ornament uses next-door notes.'), (124, 'Ternary has only two sections.', 'Ternary form is A B.'),
                        (51, 'you play the repeats again.', 'you always play the repeats again.'), (134, 'Stop and fix every wrong note.', 'When sight-reading, stop and fix every wrong note.')): W.say(doc, n, old, new)      # one defensible answer each (review 18)
    p = doc[3]; p.wrap_contents(); INK = [r for r in runs(p) if r[3].startswith('Stars')][0][4][0]['color']; x = T.write(p, 43.5, 327.0, 'Secret word.', 'B', 11.25, T.rgb(INK))[1]
    x = T.write(p, x, 327.0, ' In each line circle the letter under TRUE or FALSE. Read down and write the word.', 'R', 11.25, T.rgb(INK))[1]; assert x < 553, x; log(4, '', 'Secret word, how it works', [42, 316, 553, 331])
    X.answers(doc); W.LOG.extend([])
    print(done, 'blocks'); return table


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); w = fitz.open(sys.argv[2]); tab = main(w); shutil.copyfile(sys.argv[1], out + '/hb.pdf')
    w.save(out + '/wb.pdf', garbage=3, deflate=True); L = {json.dumps(e['boxes']) + str(e['page']): e for e in W.LOG}.values(); json.dump(list(L), open(out + '/fix-1225s.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(A, open(out + '/answers.json', 'w'), ensure_ascii=False, indent=0); print(len(L), 'changes on', len({e['page'] for e in L}), 'pages'); print(' '.join(f'{n}.{k} {a}/{d}' for n, k, a, d in tab))
