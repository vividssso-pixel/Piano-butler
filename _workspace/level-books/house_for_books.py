#!/usr/bin/env python3
"""The house's list of rooms with Sohyun's own decisions for the printed level books that the house does not carry yet.

    python3 house_for_books.py <house.json> <out.json>

26 Dec 2026, 20:38: "How to practise 빼줘 프릴림"; 20:40: "무드워드는 그레이드 2-3섞여있는거 같은디". The first room leaves the Prelim book (it stays in the Handbook, pp. 129-130). Mood words goes to Grade 2:
the 2026 AMEB Manual sets maestoso, sostenuto, cantabile, leggiero for Grade 2 theory, dolce, con moto, agitato, animato, tranquillo, con brio for Grade 3, giocoso, grazioso,
scherzando for Grade 4; none for Preliminary or Grade 1 but legato (taught in Touch). Asked of the Dollhouse on the board;
once the house has it, this script changes nothing."""
import sys, json
h = json.load(open(sys.argv[1]))
for f in h['floors']:
    if f['en'][0] == 'Prelim' and 'hbr-L2' in f['ids']:
        f['ids'].remove('hbr-L2'); assert f['en'][1].startswith('How to practise, reading'); f['en'][1] = f['en'][1].replace('How to practise, reading', 'Reading'); f['ko'][1] = f['ko'][1].replace('연습법, ', ''); print('Prelim: How to practise piano is out')
    if f['en'][0] == 'Prelim' and 'hbr-n-E7' in f['ids']:
        f['ids'].remove('hbr-n-E7'); assert 'touch, slurs and mood words, tones' in f['en'][1] and '터치, 이음줄과 나타냄말, 온음' in f['ko'][1]
        f['en'][1] = f['en'][1].replace('touch, slurs and mood words, tones', 'touch and slurs, tones'); f['ko'][1] = f['ko'][1].replace('터치, 이음줄과 나타냄말, 온음', '터치와 이음줄, 온음')
        g = next(q for q in h['floors'] if q['en'][0] == 'Grade 2'); names = {r['id']: r['en'] for r in h['rooms']}; k = next(i for i, x in enumerate(g['ids']) if names[x] == 'The pedals'); g['ids'].insert(k, 'hbr-n-E7')
        assert 'the pedals' in g['en'][1], g['en'][1]; g['en'][1] = g['en'][1].replace('the pedals', 'mood words, the pedals'); g['ko'][1] = g['ko'][1].replace('페달', '나타냄말, 페달'); print('Mood words: Prelim -> Grade 2, before The pedals')
for r in h['rooms']:                                          # 29 Dec 2026: the Workbook has its pages for Non-chord notes now (nonchord_1229.py)
    if r['id'] == 'hbr-G1' and not r['wb'][1]: r['wb'][1] = 'pp. 145–146'
for f in h['floors']:                                         # what these two books hold, no promise of more
    if f['en'][0] == 'Grade 7': f['en'][1], f['ko'][1] = 'Sus chords and added-note chords.', 'sus 화음과 음을 더한 화음.'
    if f['en'][0] == 'Grade 8': f['en'][1], f['ko'][1] = 'Tall chords: the 9th, 11th and 13th.', '높은 화음 9·11·13.'
json.dump(h, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
