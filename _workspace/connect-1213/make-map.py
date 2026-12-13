#!/usr/bin/env python3
"""One source for the check before the first lesson (her 13 Dec 21:04-21:08): areas, how each is checked, the result
wording and the way forward. Writes connection-map.json (for later builds: the check, the dashboard card, Learn, the
end-of-term re-check) and connection-map.md (the same as tables). Every drill level named here is checked against
drills-inventory.json (read from today's drills.html by make-drills-inventory.js); a missing one stops the script.
Usage: python3 make-map.py   (in this folder)"""
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__))
INV = json.load(open(os.path.join(H, 'drills-inventory.json')))
LV = {d['id']: {l[0]: l[1] for l in d['levels']} for d in INV['drills'] if isinstance(d['levels'], list)}

def q(drill, n):
    if drill not in LV or n not in LV[drill]: sys.exit('no such drill level: %s %s' % (drill, n))
    return {'drill': drill, 'level': n, 'asks': LV[drill][n], 'open': 'drills.html?drill=%s&tab=drill&level=%d' % (drill, n)}

# where each link stands today (13 Dec 2026, read from the files): public / held (noindex, reachable by its address) / app-only
L = lambda url, title, status: {'url': url, 'title': title, 'status': status}
BANDS = ['B', 'P', '1', '2', '3']
BAND_NAME = {'B': ['Level 0', 'Beginner'], 'P': ['Level ½', 'Preliminary'], '1': ['Level 1', 'Grade 1'], '2': ['Level 2', 'Grade 2'], '3': ['Level 3+', 'Grade 3 and up']}

AREAS = [
 {'id': 'reading', 'name': 'Reading notes (treble and bass)',
  'check': {'B': [q('note-names', 1), q('whole-staff', 1)], 'P': [q('whole-staff', 2), q('whole-staff', 3)],
            '1': [q('ledger-lines', 3), q('accidentals', 4)], '2': [q('ledger-lines', 6), q('whole-staff', 6)], '3': [q('ledger-lines', 7), q('whole-staff', 7)]},
  'strong': 'Reading notes is a strength: you find notes on both staves quickly.',
  'raise': 'Reading notes: worth raising. A few minutes a day naming notes makes every new piece faster.',
  'forward': {'B': [L('learn/p1.html', 'Find any C in two seconds', 'held'), L('learn/p2.html', 'Middle C: your home on the piano', 'held'), L('learn/p3.html', 'Treble or bass? Tell at a glance', 'held'), L('printables/staff-and-keyboard-paper.html', 'Staff and keyboard paper', 'public')],
              'P': [L('learn/p4.html', 'Match any note on the page to its key', 'held'), L('learn/p5.html', 'Read notes fast, by steps and skips', 'held'), L('printables/big-grand-staff.html', 'Big grand staff', 'public')],
              '1': [L('learn/p6.html', 'Read the notes that climb off the staff', 'held'), L('learn/p8.html', 'Sharps, flats and naturals, made simple', 'held')],
              '2': [L('drills.html?drill=ledger-lines&tab=drill&level=6', 'Ledger lines, up to three, fast', 'app')],
              '3': [L('drills.html?drill=whole-staff&tab=drill&level=7', 'Find it on the keys (exact octave)', 'app')]}},
 {'id': 'rhythm', 'name': 'Rhythm and counting',
  'check': {'B': [q('note-values', 2), q('pulse', 1)], 'P': [q('time-signatures', 1), q('note-values', 7)],
            '1': [q('six-eight', 3), q('time-signatures', 6)], '2': [q('rhythm', 1), q('rhythm', 5)], '3': [q('rhythm', 8), q('time-signatures', 10)]},
  'strong': 'Rhythm is a strength: you count note values and bars with confidence.',
  'raise': 'Rhythm: worth raising. Counting out loud with a steady beat will steady your playing too.',
  'forward': {'B': [L('learn/t1.html', 'Know how long every note lasts', 'held'), L('learn/t2.html', 'Count the silences too', 'held'), L('learn/t5.html', 'Keep a steady beat, like a heartbeat', 'held')],
              'P': [L('learn/t6.html', 'Read a time signature like a train ticket', 'held'), L('learn/t3.html', 'What the little dot adds', 'held'), L('learn/t4.html', 'Join two notes into one long sound', 'held'), L('drills.html?tool=metronome&site=1', "The Butler's Metronome", 'public')],
              '1': [L('learn/t7.html', 'Feel two big beats in six-eight', 'held'), L('learn/t9.html', 'See the beat in the beams', 'held')],
              '2': [L('learn/t10.html', 'Start a tune before beat one', 'held'), L('learn/t11.html', 'Fit three notes into one beat', 'held')],
              '3': [L('learn/t12.html', 'Play off the beat', 'held'), L('learn/t8.html', 'Count in fives and sevens', 'held')]}},
 {'id': 'theory', 'name': 'Keys, scales and intervals',
  'check': {'B': [q('first-steps', 2), q('tones', 1)], 'P': [q('scales', 9), q('chords', 1)],
            '1': [q('intervals', 1), q('key-signatures', 2)], '2': [q('intervals', 10), q('key-signatures', 6)], '3': [q('intervals', 11), q('chords', 8)]},
  'strong': 'Keys and scales are a strength: you know how scales, keys and intervals are built.',
  'raise': 'Keys and scales: worth raising. Knowing the key of a piece makes it easier to learn and to remember.',
  'forward': {'B': [L('learn/p7.html', 'The smallest step on the piano', 'held'), L('printables/one-key-a-day.html', 'One key a day', 'public')],
              'P': [L('learn/s1-preview.html', 'Major scales: the same steps in every key', 'held'), L('printables/scales.html', 'The free Scales book', 'public'), L('drills.html?tool=scale-finder&site=1&key=C', 'Scale finder (any key)', 'public'), L('printables/scale-c-major.html', 'C major scale page', 'held')],
              '1': [L('learn/p9.html', 'Count the gap between two notes', 'held'), L('printables/scale-fingering-chart.html', 'Scale fingering chart', 'public'), L('printables/scale-d-minor.html', 'D minor scale page', 'held')],
              '2': [L('learn/p10.html', 'Major, minor or perfect: name any interval', 'held'), L('printables/circle-of-fifths-to-colour.html', 'My circle of fifths', 'public')],
              '3': [L('printables/chords.html', 'The Chords book', 'held')]}},
 {'id': 'ear', 'name': 'Listening (ear)', 'sound': True,
  'check': {'B': [q('ear-prep', 1), q('ear-prep', 3)], 'P': [q('listen-sing', 1), q('listen-sing', 3)],
            '1': [q('listen-write', 1), q('listen-write', 3)], '2': [q('listen-23', 1), q('intervals', 7)], '3': [q('minor-scales', 2), q('chords', 5)]},
  'strong': 'Listening is a strength: you hear high and low, shapes and patterns clearly.',
  'raise': 'Listening: worth raising. A few minutes of ear games a week makes reading and playing easier.',
  'forward': {'B': [L('drills.html?drill=ear-prep&site=1', 'Ear training, Beginner', 'public (card held)')],
              'P': [L('drills.html?drill=listen-sing&site=1', 'Ear training, Prelim', 'public (card held)')],
              '1': [L('drills.html?drill=listen-write&site=1', 'Ear training, Grade 1', 'public (card held)')],
              '2': [L('drills.html?drill=listen-23&site=1', 'Ear training, Grade 2', 'public (card held)')],
              '3': [L('drills.html?drill=listen-3&site=1', 'Ear training, Grade 3', 'public (card held)')]}},
 {'id': 'playing', 'name': 'Playing and technique', 'self': True,
  'check': {'B': [q('posture-hands', 1), q('posture-hands', 3)], 'P': [q('hand-positions', 1), q('hand-positions', 3)],
            '1': [q('scale-play', 1), q('scale-play', 3)], '2': [q('scale-play', 2)], '3': []},
  'selfcheck': ['I can play a C major scale with each hand, one octave, with the right fingers', 'I can play it hands together',
                'I can keep a steady beat with a metronome while I play', 'I can play one piece from start to end without stopping',
                'The last piece I played well (name, or "none yet")'],
  'strong': 'Playing is a strength (from what you told us): your hands are ready for the next step.',
  'raise': 'Playing: worth raising (from what you told us). We will start with hand shape, fingering and slow, steady scales.',
  'forward': {'B': [L('drills.html?tool=sit-check', 'Set up the stool', 'app'), L('drills.html?tool=finger-numbers', 'Finger numbers', 'app')],
              'P': [L('printables/scale-fingering-chart.html', 'Scale fingering chart', 'public'), L('drills.html?tool=metronome&site=1', "The Butler's Metronome", 'public')],
              '1': [L('printables/technical-work-checklist-grade-1.html', 'Technical work checklist, Grade 1', 'held (closed by her 11 Dec)'), L('G1/piano-repertoire_g1.html', 'Grade 1 pieces', 'public')],
              '2': [L('G2/piano-repertoire_g2.html', 'Grade 2 pieces', 'public')],
              '3': [L('G3/piano-repertoire_g3.html', 'Grade 3 pieces (and G4-G8 lists)', 'public')]}},
]

PREVIEW = {  # complete beginners with a parent: picture-and-sound questions, no reading needed; nothing is "failed"
 'steps': [
  {'id': 'high-low', 'name': 'High and low', 'check': [q('first-steps', 1), q('ear-prep', 1)], 'already': 'already hears high and low', 'lesson1': 'we play high and low on the keys'},
  {'id': 'black-keys', 'name': 'Black-key groups', 'check': [q('first-steps', 2)], 'already': 'already sees the groups of two and three black keys', 'lesson1': 'we find the groups of two and three black keys'},
  {'id': 'beat', 'name': 'A steady beat', 'check': [q('pulse', 1), q('ear-prep', 2)], 'already': 'already feels a steady beat', 'lesson1': 'we clap and tap a steady beat'},
  {'id': 'long-short', 'name': 'Long and short sounds', 'check': [q('note-values', 2)], 'already': 'already counts long and short notes', 'lesson1': 'we hear long and short sounds'},
  {'id': 'fingers', 'name': 'Finger numbers', 'check': [q('posture-hands', 3)], 'already': 'already knows finger numbers', 'lesson1': 'we learn finger numbers 1 to 5'},
 ],
 'preview': [L('Claude outputs/Level books (after January, not in the bundles)/levelbook-beginner.pdf', 'Level book Beginner, Room 1: posture and hand shape (a story page, three steps)', 'local only (gitignored)'),
             L('drills.html?tool=finger-numbers', 'Finger numbers', 'app'), L('drills.html?drill=ear-prep&site=1', 'Ear training, Beginner', 'public (card held)')],
 'unknown': 'Level 0 song book, lesson 1: not read (_workspace/songbook is off limits to runs); its content is "모름: 데이터 없음" here.'}

RULES = {
 'balance': {'start': 'the band the person names (last exam passed, or "not sure" = Level 0); one band lower if the first pair is missed',
             'per_band': 2, 'climb': 'both right climbs one band; one or none right stops; "I don\'t know" counts as not right',
             'area_result': 'the last band passed in that area (Level 0 if none)', 'strengths': 'areas at the person\'s highest band or one below it',
             'to_raise': 'the two lowest areas (three if three are equally low); ties: the area with fewer right answers first',
             'playing': 'self-check only (not measured): 4 yes/no lines; 3-4 yes = strength, 0-2 = to raise; never shown as a measured level',
             'time': 'about 8-10 minutes: at most 5 areas x 3 bands x 2 questions = 30 questions, most stop sooner'},
 'preview': {'per_step': 'one or two questions; nothing is scored as failed', 'result': 'a list of "already knows" lines and the lesson 1 plan',
             'time': 'about 5 minutes with a parent, sound on'},
 'recheck': {'same_items': 'the end-of-term re-check asks the same drill levels (fixed, like the paper placement PLACE_PAPER) so before and after compare like with like',
             'shows': 'per area: band then, band now; and the questions answered right then and now'}}

out = {'version': '2026-12-13', 'source': 'her 13 Dec 2026 21:04-21:08 (claude/director-queue-2026-12-12-evening.md)', 'bands': BAND_NAME,
       'rules': RULES, 'areas': AREAS, 'preview': PREVIEW, 'drills_read_from': 'drills-inventory.json (drills.html of 13 Dec, 177 drills)'}
json.dump(out, open(os.path.join(H, 'connection-map.json'), 'w'), ensure_ascii=False, indent=1)

md = ['# Connection map: the check before the first lesson', '', 'Made by `make-map.py` from one source (`connection-map.json` is the same data). Every drill level below exists in today\'s drills (checked by the script). Status: **public** = open on the site; **held** = noindex, reachable by its address, not linked; **app** = inside drills.html (not a site view); **public (card held)** = the site view works, its card on Learn & Practise is hidden.', '',
      'Bands: ' + ' · '.join('%s = %s (≈ %s)' % (k, v[0], v[1]) for k, v in BAND_NAME.items()) + '.', '', '## 1. Balance check (restarters, transfers, "learned but not sure")', '']
for a in AREAS:
    md += ['### ' + a['name'] + (' (sound on)' if a.get('sound') else '') + (' (self-check, not measured)' if a.get('self') else ''), '',
           '| Band | How it is checked (drill · level · what it asks) | Way forward |', '|---|---|---|']
    for b in BANDS:
        c = '; '.join('`%s` %d · %s' % (x['drill'], x['level'], x['asks']) for x in a['check'].get(b, [])) or '—'
        f = '; '.join('[%s](%s) (%s)' % (x['title'], x['url'], x['status']) for x in a['forward'].get(b, [])) or '—'
        md.append('| %s | %s | %s |' % (BAND_NAME[b][0], c, f))
    if a.get('selfcheck'): md += ['', 'Self-check lines: ' + ' · '.join('"%s"' % s for s in a['selfcheck'])]
    md += ['', 'Result wording: strength: "%s" · to raise: "%s"' % (a['strong'], a['raise']), '']
md += ['## 2. First lesson preview (complete beginners, with a parent)', '', '| Step | How it is checked | Result line ("Your child …") | Lesson 1 line |', '|---|---|---|---|']
for s in PREVIEW['steps']:
    md.append('| %s | %s | %s | %s |' % (s['name'], '; '.join('`%s` %d · %s' % (x['drill'], x['level'], x['asks']) for x in s['check']), s['already'], s['lesson1']))
md += ['', 'Preview material: ' + '; '.join('%s (%s)' % (x['title'], x['status']) for x in PREVIEW['preview']) + '.', '', PREVIEW['unknown'], '', '## 3. Rules', '']
for k, v in RULES.items():
    md.append('- **%s**: ' % k + ' · '.join('%s: %s' % (a, b) for a, b in v.items()))
open(os.path.join(H, 'connection-map.md'), 'w').write('\n'.join(md) + '\n')
print('ok', len(AREAS), 'areas,', sum(len(v) for a in AREAS for v in a['check'].values()), 'balance questions,', len(PREVIEW['steps']), 'preview steps')
