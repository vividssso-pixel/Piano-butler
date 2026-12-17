#!/usr/bin/env python3
"""Dollhouse, 17 Dec 2026 (nightly run): the Library's shelves balanced and following the Handbook's parts.
Her 16 Dec 15:09 "발란스 맞춰서 어디에 쏠리지 않게 보기좋게" (board, Dollhouse: the Reference shelf "Time / 박자와 리듬").
  python3 patch.py drills.src.html [--write]
Exact-once replacements; stops if any old text is not found exactly once."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
R = []
# 1. the shelves: the house's floors (the Handbook's parts): Time -> Rhythm + Bars and time; Going further holds
#    Non-chord notes (G1, Part X), Aural (L4, L5: her 18 Nov, inside Going further) and the two Extras
R.append(("""  ['Time', '박자와 리듬', [['notes', 'Notes and rests', '음표와 쉼표'], ['rhythm', 'Rhythm', '리듬'], ['time', 'Time signatures', '박자표']]],""",
"""  // her 16 Dec ("발란스 맞춰서 어디에 쏠리지 않게 보기좋게"): the shelves are the house's floors, the printed Handbook's parts: Part II Rhythm, Part III Bars and time
  ['Rhythm', '리듬', [['notes', 'Notes and rests', '음표와 쉼표'], ['rhythm', 'Rhythm', '리듬']]],
  ['Bars and time', '마디와 박자', [['time', 'Time signatures', '박자표']]],"""))
R.append(("""  ['Scales and keys', '음계와 조성', [['scales', 'Scales', '음계'], ['keys', 'Keys', '조성'], ['related', 'Related keys', '관계조'], ['modes', 'Modes · Extra', '선법 · Extra'], ['transposition', 'Transposition · Extra', '이조 · Extra']]],""",
"""  ['Scales and keys', '음계와 조성', [['scales', 'Scales', '음계'], ['keys', 'Keys', '조성'], ['related', 'Related keys', '관계조']]],"""))
R.append(("""  ['Harmony in music', '음악 속 화성', [['cadences', 'Cadences', '종지'], ['chromatic', 'Chromatic chords', '반음계적 화음'], ['nonchord', 'Non-chord notes', '비화성음']]],""",
"""  ['Harmony in music', '음악 속 화성', [['cadences', 'Cadences', '종지'], ['chromatic', 'Chromatic chords', '반음계적 화음']]],"""))
R.append(("""  ['Playing and listening', '연주와 듣기', [['aural', 'Aural', '청음']]],""",
"""  // Going further, as the house (her 18 Nov: Playing and listening inside Going further): Non-chord notes is Part X (G1), Aural is L4-L5; the Extras the Handbook does not teach
  ['Going further', '더 나아가기', [['nonchord', 'Non-chord notes', '비화성음'], ['aural', 'Aural', '청음'], ['modes', 'Modes · Extra', '선법 · Extra'], ['transposition', 'Transposition · Extra', '이조 · Extra']]],"""))
# 2. each book's Handbook chapters: Groups and beams (T9) and Upbeats (T10) are Part III Bars and time now (b7a14e1), with Bar lines (B1)
R.append(("""notes: ['T1', 'T2', 'T3', 'T4'], rhythm: ['T5', 'T9', 'T10', 'T11', 'T12'], time: ['T6', 'T7', 'T8'],""",
"""notes: ['T1', 'T2', 'T3', 'T4'], rhythm: ['T5', 'T11', 'T12'], time: ['B1', 'T6', 'T7', 'T8', 'T9', 'T10'],"""))
# 3. rows: about the same number of books on each row, every spine the same width, each row centred, no shelf narrower than its name's longest word
R.append(("""  const NB = REF_SHELVES.reduce((a, x) => a + x[2].length, 0), spW = Math.floor((bw - 2 * 10 - 6 * 5 - (NB - 3) * 4) / NB), one = spW >= 36;
  const rowW = (grp) => { const n = grp.reduce((a, gi) => a + REF_SHELVES[gi][2].length, 0); return Math.floor((bw - (grp.length - 1) * 10 - grp.length * 10 - (n - grp.length) * 4) / n); };
  const pairs = ({4: [[0, 1], [2, 3]], 5: [[0], [1, 2], [3, 4]], 7: [[0, 1, 2, 3], [4, 5, 6]], 10: [[0, 1, 2], [3, 4], [5, 6], [7, 8, 9]]})[REF_SHELVES.length] || null, rows = one ? [REF_SHELVES.map((x, i) => i)] : pairs && pairs.every(g => rowW(g) >= 28) ? pairs : null;   // m33: two shelves when every spine still gets 28px   // m21: thirteen spines on one shelf when each is at least 36px
""",
"""  const RS = refShelfRows(bw), rows = RS && RS.rows, sw = RS && RS.sw, shW = RS && RS.shW;   // her 16 Dec: balanced rows (refShelfRows)
"""))
R.append(("""    {rows ? rows.map((grp, ri) => { const sw = Math.min(...rows.map(rowW)); return <div key={ri} data-ref-oneshelf style={{marginTop:ri ? 26 : 18,display:'flex',alignItems:'flex-end',gap:10}}>   {/* m21/m22: sections on one shelf; m33: two shelves of two sections when one is too tight */}
      {grp.map(gi => REF_SHELVES[gi]).map(([en, kr, books], gi) => <div key={en} style={{display:'flex',flexDirection:'column',minWidth:0,flex:'0 0 auto'}}>
        <div style={{display:'flex',alignItems:'flex-end',gap:4,padding:'0 5px'}}>{books.map(""",
"""    {rows ? rows.map((grp, ri) => { return <div key={ri} data-ref-oneshelf style={{marginTop:ri ? 26 : 18,display:'flex',alignItems:'flex-end',justifyContent:'center',gap:10}}>   {/* her 16 Dec: rows of about the same number of books, centred */}
      {grp.map(si => [REF_SHELVES[si], si]).map(([[en, kr, books], si]) => <div key={en} data-ref-shelfname={en} style={{display:'flex',flexDirection:'column',minWidth:0,flex:'0 0 auto',width:shW(si, sw)}}>
        <div style={{display:'flex',alignItems:'flex-end',justifyContent:'center',gap:4,padding:'0 5px'}}>{books.map("""))
R.append(("""function RefShelf({ onChapter, onHouse, onTool }) {""",
"""// her 16 Dec ("발란스 맞춰서 어디에 쏠리지 않게 보기좋게"): the shelves are cut into rows in their order, so that every row holds about the
// same number of books; every spine is the same width (the widest that fits, 58 px at most), each row is centred, and no shelf is
// narrower than the longest word of its name (so names never run into each other). Of the ways whose spines get 36 px, the
// rows closest to equal (the fewest rows on a tie); else the widest spines from 28 px; else one shelf under the other, as before.
const refShelfLabW = (i) => { const w = t(REF_SHELVES[i][0], REF_SHELVES[i][1]).split(/\\s+/).reduce((a, x) => Math.max(a, x.length), 0); return Math.ceil(w * (LANG === 'ko' ? 10.5 : 7.4)) + 8; };
function refShelfRows(bw) {
  const n = REF_SHELVES.length, cnt = REF_SHELVES.map(x => x[2].length), lab = REF_SHELVES.map((x, i) => refShelfLabW(i));
  const shW = (i, sw) => Math.max(cnt[i] * sw + (cnt[i] - 1) * 4 + 10, lab[i]);
  const fits = (rows, sw) => rows.every(g => g.reduce((a, i) => a + shW(i, sw), 0) + (g.length - 1) * 10 <= bw);
  const swOf = (rows) => { for (let sw = 58; sw >= 28; sw--) if (fits(rows, sw)) return sw; return 0; };
  const spread = (rows) => { const b = rows.map(g => g.reduce((a, i) => a + cnt[i], 0)); return Math.max(...b) - Math.min(...b); };
  let best = null; const all = [];
  for (let kk = 1; kk <= Math.min(6, n); kk++) {
    let kb = null;
    const go = (start, left, acc) => {
      if (left === 1) { const rows = acc.concat([Array.from({ length: n - start }, (x, j) => start + j)]), sw = swOf(rows), sp = spread(rows);
        if (sw && (!kb || sw > kb.sw || (sw === kb.sw && sp < kb.sp))) kb = { rows, sw, sp }; return; }
      for (let e = start + 1; e <= n - left + 1; e++) go(e, left - 1, acc.concat([Array.from({ length: e - start }, (x, j) => start + j)]));
    };
    go(0, kk, []);
    if (kb) all.push(kb);
  }
  const ok = all.filter(x => x.sw >= 36);   // the rows closest to equal (fewest rows on a tie) whose spines get 36 px; else the widest spines
  if (ok.length) best = ok.reduce((a, x) => x.sp < a.sp ? x : a);
  else if (all.length) best = all.reduce((a, x) => x.sw > a.sw || (x.sw === a.sw && x.sp < a.sp) ? x : a);
  return best ? { rows: best.rows, sw: best.sw, shW } : null;
}
function RefShelf({ onChapter, onHouse, onTool }) {"""))
for old, new in R:
    c = s.count(old)
    if c != 1: sys.exit('STOP: expected once, found %d: %r' % (c, old[:90]))
    s = s.replace(old, new)
if '--write' in sys.argv: open(p, 'w', encoding='utf-8').write(s); print('patched', p)
else: print('dry run OK (%d replacements)' % len(R))
