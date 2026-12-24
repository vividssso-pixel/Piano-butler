#!/usr/bin/env python3
"""The house's room order: five rooms move in HB_GRADE_FLOORS (drills.src.html). PREPARED by Library window 2 on 24 Dec 2026,
NOT applied: drills.src.html is the Dollhouse's. Her yes: 23 Dec 23:11 "일단 추천대로 다 일단 가줘" (the fingering room)
and 24 Dec 18:31 "응" (the other four), to the calls in claude/plan-level-books-2026-12-23.md.

    python3 _workspace/level-books/house_order_1224.py                 dry run on drills.src.html: says what would change
    python3 _workspace/level-books/house_order_1224.py --go            writes drills.src.html (one line: HB_GRADE_FLOORS)
    python3 _workspace/level-books/house_order_1224.py <a copy> [--go] the same on a copy
  then, the Dollhouse's own build and checks: node tools/precompile.js, the house and My exam in a browser, both languages.
  then one line on the board (claude/rooms-board.md): Library window 2 follows the same day (Handbook pp. 9-10, their
  copies, the four level books; _workspace/level-books/README.md, "When the house's room order changes").

Why each move (read on the pages by Library window 2, 24 Dec; page numbers are the Handbook's / the Workbook's):
  Beginner  hbr-L1 Piano finger numbers and fingering: from 4th place to just after hbr-n-B1 Bar lines (9th), before
            Loud and soft. Its pages (127-128 / 130-131) use bars, rests, notes on a staff and "a short piece you know":
            the floor has taught all of that by Bar lines. Not to the very end (her 23 Dec yes was to "the end of the
            floor"): the fresh reviewer of 24 Dec found that Crescendo and accents then asks "Play C D E F G growing
            from p to f" (Workbook p. 58 ex. 4) one room before the five-finger position is shown. Nothing is lost by
            the move: finger numbers themselves are in the floor's first room (Posture and hand shape, p. 19, Workbook
            p. 5 ex. 1), and no page of the rooms between names a finger or a hand position.
  Prelim    hbr-T4 Time signatures: before hbr-T3 Dotted notes. Dotted notes and Ties ask in 3/4, 2/4 and 4/4 (Workbook
            p. 34 ex. 2 "Complete the bar" needs "the top number is the beats in a bar"; pp. 34-36; the picture on p. 43).
            Time signatures' own pages (49-50 / 44-45) need only Beginner's notes, rests and bar lines: its one task with
            dotted notes (Workbook p. 45 ex. 1) was redrawn without them on 24 Dec (fix_1224.py).
  Prelim    hbr-n-P8 Tones and semitones, then hbr-P6 Sharps, flats and naturals: from Grade 1 to Prelim, just before
            hbr-S1 Major scales. Major scales and Minor scales (75-77 / 73-74) ask for sharps, flats, T and S ("one note
            is missing its sharp. Add it", "Write T or S"). The two rooms' pages (32-34 / 18-20) need the keyboard, notes
            inside the staff in both clefs, bar lines and 4/4: all taught by then; no ledger line on them.
  Grade 1   hbr-S4 Finding the key: from Grade 2 to Grade 1, between hbr-S3 Key signatures and hbr-n-S4 Relative minor
            (the Handbook's own order: pp. 78, 79, 80-81). Relative minor's "Find the key of a new piece" (p. 81) starts
            with "name the major key", which p. 79 teaches; Workbook p. 76 ex. 3 is titled "Warm-up for Relative minor".
The floors' sentences follow (English and Korean): a topic is named where its room now stands; no new words. Prelim's
also says "road signs and repeats", the order its two rooms already have (her 4 Dec order).
Still asked before taught after these moves, known and left (feedback inbox): two ledger lines on Handbook p. 77.
"""
import sys, re, json, io
GO = '--go' in sys.argv
PATH = next((a for a in sys.argv[1:] if not a.startswith('--')), 'drills.src.html')

OLD = {
 'Beginner': ["hbr-B1", "hbr-P1", "hbr-n-P2", "hbr-L1", "hbr-P2", "hbr-T1", "hbr-T2", "hbr-T2-s2", "hbr-n-B1", "hbr-E1", "hbr-n-E2", "hbr-ear-beginner"],
 'Prelim': ["hbr-L2", "hbr-P3", "hbr-P4", "hbr-T3", "hbr-n-T4", "hbr-T4", "hbr-n-B3", "hbr-T8", "hbr-E2", "hbr-n-E4", "hbr-n-E7", "hbr-S1", "hbr-S2", "hbr-H1", "hbr-ear-prelim", "hbr-review-prelim"],
 'Grade 1': ["hbr-P5", "hbr-n-P8", "hbr-P6", "hbr-P7", "hbr-S3", "hbr-n-S4", "hbr-T5", "hbr-E3", "hbr-n-E6", "hbr-H2", "hbr-L3", "hbr-ear-grade1", "hbr-review-grade1"],
 'Grade 2': ["hbr-P8", "hbr-T6", "hbr-n-T11", "hbr-n-T10", "hbr-S4", "hbr-E4", "hbr-H3", "hbr-n-H4", "hbr-F1", "hbr-n-F2", "hbr-ear-grade2", "hbr-review-grade2"],
}
NEW = {
 'Beginner': ["hbr-B1", "hbr-P1", "hbr-n-P2", "hbr-P2", "hbr-T1", "hbr-T2", "hbr-T2-s2", "hbr-n-B1", "hbr-L1", "hbr-E1", "hbr-n-E2", "hbr-ear-beginner"],
 'Prelim': ["hbr-L2", "hbr-P3", "hbr-P4", "hbr-T4", "hbr-T3", "hbr-n-T4", "hbr-n-B3", "hbr-T8", "hbr-E2", "hbr-n-E4", "hbr-n-E7", "hbr-n-P8", "hbr-P6", "hbr-S1", "hbr-S2", "hbr-H1", "hbr-ear-prelim", "hbr-review-prelim"],
 'Grade 1': ["hbr-P5", "hbr-P7", "hbr-S3", "hbr-S4", "hbr-n-S4", "hbr-T5", "hbr-E3", "hbr-n-E6", "hbr-H2", "hbr-L3", "hbr-ear-grade1", "hbr-review-grade1"],
 'Grade 2': ["hbr-P8", "hbr-T6", "hbr-n-T11", "hbr-n-T10", "hbr-E4", "hbr-H3", "hbr-n-H4", "hbr-F1", "hbr-n-F2", "hbr-ear-grade2", "hbr-review-grade2"],
}
SAY = {   # floor: (language, old sentence, new sentence)
 'Beginner': [('en', "Sitting and hands, the keyboard, Middle C and the staff, the beat, notes and rests, bar lines, loud and soft, and fingering.",
                     "Sitting and hands, the keyboard, Middle C and the staff, the beat, notes and rests, bar lines, fingering, and loud and soft."),
              ('ko', "자세와 손, 건반, 가온 C와 오선, 박, 음표와 쉼표, 마디줄, 셈여림, 운지.",
                     "자세와 손, 건반, 가온 C와 오선, 박, 음표와 쉼표, 마디줄, 운지, 셈여림.")],
 'Prelim': [('en', "How to practise, reading the notes, dotted notes and ties, time signatures, repeats and road signs, touch, slurs and mood words, major and minor scales, and your first chords.",
                   "How to practise, reading the notes, time signatures, dotted notes and ties, road signs and repeats, touch, slurs and mood words, tones and semitones, sharps and flats, major and minor scales, and your first chords."),
            ('ko', "연습법, 음 읽기, 점음표와 붙임줄, 박자표, 도돌이표와 길 안내 기호, 터치, 이음줄과 나타냄말, 장음계와 단음계, 첫 화음.",
                   "연습법, 음 읽기, 박자표, 점음표와 붙임줄, 길 안내 기호와 도돌이표, 터치, 이음줄과 나타냄말, 온음과 반음, 샤프와 플랫, 장음계와 단음계, 첫 화음.")],
 'Grade 1': [('en', "Ledger lines, tones and semitones, sharps and flats, intervals, key signatures and the relative minor, 6/8, speed words, four kinds of triad and sight-reading.",
                    "Ledger lines, intervals, key signatures, finding the key and the relative minor, 6/8, speed words, four kinds of triad and sight-reading."),
             ('ko', "덧줄, 온음과 반음, 샤프와 플랫, 음정, 조표와 나란한조, 6/8, 빠르기말, 3화음의 네 종류, 초견.",
                    "덧줄, 음정, 조표, 조 찾기와 나란한조, 6/8, 빠르기말, 3화음의 네 종류, 초견.")],
 'Grade 2': [('en', "Major, minor and perfect, beams, triplets and upbeats, finding the key, the pedals, chords in a key and the primary chords, motifs and phrases.",
                    "Major, minor and perfect, beams, triplets and upbeats, the pedals, chords in a key and the primary chords, motifs and phrases."),
             ('ko', "장·단·완전음정, 빔, 셋잇단음표와 못갖춘마디, 조 찾기, 페달, 조 안의 화음과 주요 3화음, 동기와 프레이즈.",
                    "장·단·완전음정, 빔, 셋잇단음표와 못갖춘마디, 페달, 조 안의 화음과 주요 3화음, 동기와 프레이즈.")],
}
# the same rooms before and after, each once
assert sorted(sum(OLD.values(), [])) == sorted(sum(NEW.values(), [])) and len(set(sum(NEW.values(), []))) == len(sum(NEW.values(), []))

s = io.open(PATH, encoding='utf-8', newline='').read()
m = re.search(r'^const HB_GRADE_FLOORS = (\[.*\]);[ \t]*$', s, re.M)
if not m: sys.exit('HB_GRADE_FLOORS not found as one line: nothing done')
text = m.group(1); floors = json.loads(text)
if json.dumps(floors, ensure_ascii=False) != text: sys.exit('the line is not written the way this script writes it back: nothing done (make the moves by hand from the lists in this file)')
by = {f['en'][0]: f for f in floors}
state = {k: ('new' if by[k]['ids'] == NEW[k] else 'old' if by[k]['ids'] == OLD[k] else 'other') for k in OLD}
for k in SAY:
    for lang, old, new in SAY[k]:
        cur = by[k][lang][1]; state[f'{k} {lang}'] = 'new' if cur == new else 'old' if cur == old else 'other'
if all(v == 'new' for v in state.values()): print('already done: the house has the new order and sentences'); sys.exit(0)
if any(v == 'other' for v in state.values()):
    for k, v in state.items():
        if v == 'other': print(f'  {k}: neither the list this script expects nor the new one')
    sys.exit('the house has changed since 24 Dec: nothing done. Make the moves by hand, or ask Library window 2 for a new script.')
names = {}
mr = re.search(r'^const HB_ROOMS = (\[.*\]);[ \t]*$', s, re.M)
if mr: names = {r['id']: r['en'] for r in json.loads(mr.group(1))}
for k in OLD:
    if by[k]['ids'] != NEW[k]:
        print(f'{k}: {len(OLD[k])} rooms -> {len(NEW[k])}')
        for i, rid in enumerate(NEW[k], 1):
            was = OLD[k].index(rid) + 1 if rid in OLD[k] else None
            mark = '' if was == i else f'   <- was {was}' if was else '   <- NEW on this floor'
            print(f'   {i:2}  {rid:18} {names.get(rid, "")}{mark}')
        by[k]['ids'] = list(NEW[k])
for k in SAY:
    for lang, old, new in SAY[k]:
        if by[k][lang][1] != new: print(f'{k} ({lang}): {new}'); by[k][lang][1] = new
out = s[:m.start(1)] + json.dumps(floors, ensure_ascii=False) + s[m.end(1):]
if GO:
    io.open(PATH, 'w', encoding='utf-8', newline='').write(out); print(f'WRITTEN: {PATH} (one line changed). Now: node tools/precompile.js, and the checks.')
else: print(f'(dry run) would change one line of {PATH}: {len(s)} -> {len(out)} characters. --go writes.')
