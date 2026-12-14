#!/usr/bin/env python3
"""House rooms: the three bugs the January plan run logged for the Dollhouse (feedback-inbox, 14 Dec, 9f1dfd6).
1. The Read & listen frame inside a room never stopped growing (HbRead). The read page reports
   document.documentElement.scrollHeight, which is never less than the frame's own height, and the room set the
   frame to that + 8, so it grew about 5 px every 1.5 s up to 2600 px. Now the room grows the frame only when the
   page's content is taller than the frame's inner height, and only for messages from its own frame.
2. 15 rooms showed a part / number that differs from the Handbook shown under them. The Handbook (pp. 39-57, the part
   PDFs' own headings): Part II · Rhythm 1-7 = T5, T1, T2, T3, T4, T11, T12; Part III · Bars and time 1-8 = B1, T6, T7,
   T8, T9, T10, B2, B3. HB_ROOMS said 'Part II · Time' 1-12 and 'Part III · Bars and repeats' 1-3. The house floors
   are the Handbook's parts in book order (her 17 Nov), so the floors follow too: RHYTHM 7 rooms, BARS AND TIME 8
   (were TIME 12, BARS AND REPEATS 3). Room ids, progress and the grade floors are unchanged.
3. hbr-n-T8 (Irregular time) sat among the Grade 1 rooms in HB_ROOMS; the grade floors put it on Grade 5: moved after
   hbr-n-L7.
Exact-once replacements.   python3 patch.py drills.src.html [--write]"""
import sys, json
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
def rep(old, new):
    global h
    assert h.count(old) == 1, 'found %d times: %r' % (h.count(old), old[:90]); h = h.replace(old, new)

# 1. HbRead
rep("""function HbRead({ r, done, onDone, onTick }) {
  const [h, setH] = useState(980);
  useEffect(() => {
    const on = (e) => { const d = e.data || {}; if (d.pb === 'read-h' && d.h > 300) setH(Math.min(2600, d.h + 8)); if (d.pb === 'read-done' && d.ch === r.ch) onDone(); };""",
"""function HbRead({ r, done, onDone, onTick }) {
  const [h, setH] = useState(980);
  const fr = useRef(null);
  useEffect(() => {
    // Dollhouse 15 Dec (feedback-inbox 14 Dec): the read page reports its scrollHeight, which is never less than the frame's own
    // inner height, so 'that + 8' grew the frame for ever. Grow it only when the page's content is taller than the frame's inside.
    const on = (e) => { const d = e.data || {}, f = fr.current; if (f && e.source && e.source !== f.contentWindow) return;
      if (d.pb === 'read-h' && d.h > 300 && (!f || d.h > f.clientHeight + 1)) setH(Math.min(2600, d.h + (f ? f.offsetHeight - f.clientHeight : 0) + 8));
      if (d.pb === 'read-done' && d.ch === r.ch) onDone(); };""")
rep("""      <iframe key={r.id} title={t('Read and listen: ', '읽고 듣기: ') + r.en}""",
    """      <iframe key={r.id} ref={fr} title={t('Read and listen: ', '읽고 듣기: ') + r.en}""")

# 2 + 3. HB_ROOMS
i = h.index('const HB_ROOMS = ['); j = h.index('\n', i); line = h[i:j]
assert line.endswith('];') and h.count('const HB_ROOMS = [') == 1
js = line[len('const HB_ROOMS = '):-1]; rooms = json.loads(js)
assert json.dumps(rooms, ensure_ascii=False) == js, 'HB_ROOMS does not round-trip'
RH = ['Part II · Rhythm', 'Part II · 리듬']; BT = ['Part III · Bars and time', 'Part III · 마디와 박자']
BOOK = {'T5': (RH, '1'), 'T1': (RH, '2'), 'T2': (RH, '3'), 'T3': (RH, '4'), 'T4': (RH, '5'), 'T11': (RH, '6'), 'T12': (RH, '7'),
        'B1': (BT, '1'), 'T6': (BT, '2'), 'T7': (BT, '3'), 'T8': (BT, '4'), 'T9': (BT, '5'), 'T10': (BT, '6'), 'B2': (BT, '7'), 'B3': (BT, '8')}
seen = set()
for r in rooms:
    if r.get('review') or r.get('ear') or r.get('ch') not in BOOK: continue
    assert r['part'][0] in ('Part II · Time', 'Part III · Bars and repeats'), r['id']
    r['part'], r['num'] = list(BOOK[r['ch']][0]), BOOK[r['ch']][1]; seen.add(r['ch'])
assert seen == set(BOOK), sorted(set(BOOK) - seen)
ids = [r['id'] for r in rooms]; t8 = rooms.pop(ids.index('hbr-n-T8'))
ids = [r['id'] for r in rooms]; rooms.insert(ids.index('hbr-n-L7') + 1, t8)
h = h[:i] + 'const HB_ROOMS = ' + json.dumps(rooms, ensure_ascii=False) + ';' + h[j:]

rep("['T', 'Time', '박과 리듬'], ['B', 'Bars and repeats', '마디와 반복']", "['T', 'Rhythm', '리듬'], ['B', 'Bars and time', '마디와 박자']")
rep("""  const rs = HB_ROOMS.filter(r => !r.review && !r.ear && r.ch && (pre === 'BP' ? r.ch === 'BP' : r.ch !== 'BP' && r.ch.replace(/\\d+$/, '') === pre)).sort((a, b) => hbChNo(a.ch) - hbChNo(b.ch));""",
"""  // Dollhouse 15 Dec: Time signatures to Upbeats (keys T6-T10) are Part III · Bars and time in the Handbook; a room sits in its part's floor, by its number there
  const rs = HB_ROOMS.filter(r => !r.review && !r.ear && r.ch && (pre === 'BP' ? r.ch === 'BP' : r.ch !== 'BP' && (HB_PART_OF[r.ch] || r.ch.replace(/\\d+$/, '')) === pre)).sort((a, b) => hbFloorNo(a) - hbFloorNo(b));""")
rep("const HB_FLOORS = HB_PARTS.map(([pre, en, ko]) => {",
    "const HB_PART_OF = { T6: 'B', T7: 'B', T8: 'B', T9: 'B', T10: 'B' };\nconst hbFloorNo = (r) => HB_PART_OF[r.ch] || /^T(5|11|12)$/.test(r.ch) || r.ch[0] === 'B' ? parseFloat(r.num) : hbChNo(r.ch);\nconst HB_FLOORS = HB_PARTS.map(([pre, en, ko]) => {")
if '--write' in sys.argv: open(p, 'w', encoding='utf-8').write(h); print('patched', p)
else: print('ok (dry run)')
