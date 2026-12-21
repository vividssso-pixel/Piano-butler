#!/usr/bin/env python3
"""Rondo, job 2 (her 21 Dec 19:14 / 19:18): "Check yourself" becomes "Do you know this piece?".
Questions to the reader, warm, not exam-like; short model answers a child can say; the eight areas of
general knowledge, each question marked with the Level from which it is asked (our Level names only).
Also (her 19:16 "너의 추천에 따를게"): the score window's "Read about piece N" link points up or down
to where that piece really is. Exact-once replacements; a second run stops."""
import os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def patch(path, pairs):
    p = os.path.join(HERE, path); s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        if s.count(a) != 1: sys.exit(f'{path}: expected once, found {s.count(a)}: {a[:70]!r}')
        s = s.replace(a, b, 1)
    open(p, 'w', encoding='utf-8').write(s); print('patched', path)

# 1. cite.py: the Mozarteum's Köchel Catalogue online (three pages)
patch('cite.py', [
 (" 'M9': ('our reading of the 1878 edition', None),",
  " 'M9': ('our reading of the 1878 edition', None),\n"
  " 'KV': ('Köchel Catalogue online', 'Köchel Catalogue online, Internationale Stiftung Mozarteum, Salzburg: KV 545, Sonata in C for clavier (kv.mozarteum.at/en/work/sonata-in-c-for-clavier-6255): Vienna, 26 June 1788; movements Allegro, Andante, Allegretto; first print 1805.'),\n"
  " 'KVS': ('Köchel Catalogue online', 'Köchel Catalogue online, Internationale Stiftung Mozarteum: Symphony in G minor, KV 550 (kv.mozarteum.at/en/work/symphony-in-g-minor-6309): the symphony as the most important orchestral genre of the Classical period; the three symphonies of summer 1788, among them the Jupiter Symphony, KV 551.'),\n"
  " 'KVQ': ('Köchel Catalogue online', 'Köchel Catalogue online, Internationale Stiftung Mozarteum: string quartets (kv.mozarteum.at/en/work/5855): Mozart dedicated six string quartets, his Opus 10, to Haydn; Quartet in E flat, KV 428 (kv.mozarteum.at/en/work/quartet-in-e-flat-for-2-violins-viola-and-violoncello-5183): for 2 violins, viola and violoncello.'),"),
 ("CODE = r'(?:D[0-9]|AMA|MB|M[0-9]+b?|WH|SG|OR|KP|FT|RW|PE)'",
  "CODE = r'(?:D[0-9]|AMA|MB|M[0-9]+b?|KV[SQ]?|WH|SG|OR|KP|FT|RW|PE)'"),
 ("for k in ('M6', 'M7', 'M7b', 'M8'): SRC[k] = SRC['AMA']",
  "for k in ('M6', 'M7', 'M7b', 'M8', 'M10'): SRC[k] = SRC['AMA']"),
])

# 2. model_page.py: the questions
OLD_Q = """    qs = [('What is a rondo? Show it in this piece.', ['One tune keeps coming home, with other music in between.', 'Here: A, B, A, C, A, then the coda. The tune is A.']),
          ('Where does the music visit other keys?', ['B visits G major (bars 8-20).', 'C visits A minor (bars 28-52), passing through D minor.']),
          ('Is this Rondo easy to play?', ['The notes lie well under the hands. The hard part is evenness: steady fast notes, light dots, a quiet left hand.'])]
    qh = ''.join(f'<details><summary>{E(q)}</summary><ul>{"".join("<li>" + E(x) + "</li>" for x in a)}</ul></details>' for q, a in qs)"""
NEW_Q = """    qh = ''
    for area, items in QA:
        qh += f'<h3 class="qa">{E(area)}</h3>'
        for lv, q, a, src in items:
            qh += (f'<details><summary><span class="qq">{E(q)}</span><span class="lv">from Level {lv}</span></summary>'
                   f'<p class="an">{E(a)} <span class="qs-src">({E(C.cite(src, SRCUSED))})</span></p></details>')"""

QA = r'''
# "Do you know this piece?" (her 21 Dec 19:14, 19:18): the eight areas of general knowledge, a question to you,
# a model answer a child can say in one or two sentences, and the Level from which it is asked.
QA = [
 ('Signs, words and the title', [
  ('½', 'What does the title, Rondo, tell you?', 'It is the name of the plan. One tune keeps coming back, with other music in between.', 'FT'),
  ('½', 'What does Allegretto ask you to do?', 'Play fairly fast: a little slower than Allegro.', 'WH; M6'),
  ('½', 'There is a pause sign in bar 52. What do you do there?', 'Stay on the note a little longer, then go on.', 'SG; M6'),
 ]),
 ('Keys', [
  ('½', 'What key are you playing in?', 'C major. There are no sharps or flats, and the last chord is C major.', 'M6; M9'),
  ('2', 'Where does the music go to a new key?', 'At bar 8 it goes to G major: you see F♯. At bar 28 it goes to A minor: you see G♯.', 'M6; M9'),
  ('2', 'When is it home in C major again?', 'Each time the tune comes back: from bar 20, and from bar 52.', 'M6'),
 ]),
 ('The plan', [
  ('5', 'Can you say the plan with letters?', 'A B A C A, then a coda. A is the tune.', 'M6; FT'),
  ('5', 'What are B and C called?', 'Episodes: the music between the returns of the tune. B is in G major, C in A minor.', 'FT; M6'),
  ('5', 'Where does the coda start?', 'In bar 60. It is the ending of the whole piece.', 'M10; FT'),
 ]),
 ('When it was written', [
  ('5', 'Which period does this music come from?', 'The Classical period, about 1750 to 1820.', 'PE'),
  ('5', 'When and where did Mozart write it?', 'In Vienna, in June 1788.', 'KV'),
 ]),
 ('How it sounds Classical', [
  ('5', 'What makes it sound Classical?', 'A clear tune on top with a light accompaniment, in tidy four-bar phrases.', 'PE; M8'),
  ('5', 'Can you find an Alberti bass?', 'In bars 8 to 11, left hand: C G E G. A broken chord: low, high, middle, high.', 'M9; FT'),
  ('5', 'How do the dots, curves and loud and soft help?', 'Short, light dots against smooth slurs, and clear changes like mf, p, f and sfp.', 'M7'),
 ]),
 ('The composer', [
  ('7', 'Who was Mozart?', 'Wolfgang Amadeus Mozart, born in Salzburg in 1756, died in Vienna in 1791. A composer, and a pianist, violinist, organist and conductor too.', 'MB'),
  ('7', 'What else did he write that summer?', 'Three symphonies. The last one is called the Jupiter Symphony.', 'KVS'),
  ('7', 'Which composer did Mozart look up to?', 'Joseph Haydn. Mozart gave him six string quartets.', 'KVQ'),
 ]),
 ('This movement in the sonata', [
  ('7', 'Where does this Rondo come in the sonata?', 'Last of three. First a fast Allegro in C major, then a slow Andante in G major, in 3/4.', 'KV; M10'),
  ('7', 'How does it fit with the other two?', 'Fast, slow, fast. It brings the sonata home to C major.', 'KV; M10'),
 ]),
 ('Other music of the time', [
  ('7', 'What other kinds of music were written then?', 'Symphonies, for orchestra, and string quartets, for two violins, a viola and a cello.', 'KVS; KVQ'),
  ('7', 'How is a sonata different from a symphony?', 'A sonata is for one or two players. A symphony is for a whole orchestra.', 'KP; KVS'),
 ]),
]

QA_CSS = """
.qa{font:700 13px/1.2 Inter,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#6d6f9c;margin:22px 0 4px}
.qs summary{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.qs .lv{flex:none;font:600 12px Inter,system-ui,sans-serif;color:#6d6f9c;background:#ebebf4;border-radius:999px;padding:2px 9px}
.qs .an{margin:0 0 12px;font-size:16px}
.qs .qs-src{font-size:13px;color:var(--soft)}
"""
'''

patch('model_page.py', [
 (OLD_Q, NEW_Q),
 ('<h2 class="band">Check yourself</h2>', '<h2 class="band" id="ask">Do you know this piece?</h2>\n<p>Questions for you. Try to answer out loud first, then open one to check. Each says from which level you meet it.</p>'),
 ('<style>{TM.nocom(CSS + BARL + LSN)}</style>', '<style>{TM.nocom(CSS + BARL + LSN + QA_CSS)}</style>'),
 ("\nif __name__ == '__main__':", QA + "\nif __name__ == '__main__':"),
])

# 3. the score window's link points to where the piece really is (up or down)
patch('onepage/whole.js', [
 ("a.textContent='Read about piece '+(i+1)+' ↓'",
  "var tg=document.getElementById(p.id),up=tg&&(tg.compareDocumentPosition(w)&4);a.textContent='Read about piece '+(i+1)+(up?' ↑':' ↓')"),
])
