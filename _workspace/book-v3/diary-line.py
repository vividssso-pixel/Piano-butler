# Two new diaries for the Practice Diary line: the one-page week sheet and the undated year diary.
# 11 Dec 2026: a plain zero, as in the 12-week diary (its 'AH' face takes U+0030 from Figtree): Atkinson Hyperlegible's
# slashed zero printed "2026" as "2Ø26", the "overlap" seen on the copyright line. Copy _workspace/book-v3/fonts-zero/zero-r.woff2
# and zero-b.woff2 (Figtree's zero, cut from practice-diary-src-1211.html) to /tmp/fonts with the other fonts.
CSS='''<style>
@font-face{font-family:Atk;src:url(file:///tmp/fonts/atk-r.ttf)}@font-face{font-family:Atk;font-weight:800;src:url(file:///tmp/fonts/atk-b.ttf)}
@font-face{font-family:PF;font-weight:800;src:url(file:///tmp/fonts/pf-b.ttf)}
@font-face{font-family:Atk;unicode-range:U+0030;src:url(file:///tmp/fonts/zero-r.woff2)}@font-face{font-family:Atk;font-weight:800;unicode-range:U+0030;src:url(file:///tmp/fonts/zero-b.woff2)}
@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Atk;color:#26296b}
.pg{width:210mm;height:297mm;padding:14mm 15mm 12mm;position:relative;page-break-after:always;overflow:hidden;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;font-size:7pt;letter-spacing:.2em;color:#8a8cb0;font-weight:800}
.rule{border-top:1.4px solid #26296b;border-bottom:.6px solid #26296b;height:4px;margin:3px 0 12px;opacity:.8}
.kick{color:#e4572e;font-weight:800;font-size:8.5pt;letter-spacing:.22em;text-transform:uppercase}
h1{font-family:PF;font-weight:800;font-size:30pt;margin:2px 0 8px;line-height:1.05}
h3{font-size:12pt;margin:16px 0 6px;letter-spacing:.03em}
.lab{font-size:7.5pt;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#8a8cb0}
.ln{border-bottom:1px solid #c9cbe0;height:31px}
.foot{position:absolute;bottom:8mm;left:0;right:0;text-align:center;font-size:8pt;font-weight:800}
table{border-collapse:collapse;width:100%}th{font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;color:#8a8cb0;text-align:left;padding:3px 4px;border-bottom:1.2px solid #26296b}
td{border-bottom:1px solid #d9dbea;padding:0 4px;height:34px}td.c,th.c{text-align:center}
.bx{display:inline-block;width:15px;height:15px;border:1.3px solid #9fa1c6;border-radius:3px;vertical-align:middle}
.box{border:1.4px solid #d9dbea;border-radius:9px;padding:8px 10px}.box b{display:block;color:#e4572e;font-size:8.5pt;letter-spacing:.16em;text-transform:uppercase;margin-bottom:2px}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:10px 16px}.sm{font-size:9pt;color:#6d6f9c;line-height:1.5}
.lead{font-size:12.5pt;line-height:1.55;margin:0 0 8px}
.cal{display:grid;grid-template-columns:repeat(7,1fr);grid-template-rows:auto repeat(6,1fr);gap:5px;flex:1;margin-bottom:8mm}.cal div{border:1.2px solid #d9dbea;border-radius:6px;padding:3px 5px;font-size:7pt;color:#b0b2cf;position:relative}
.cal .h{border:0;height:auto;text-align:center;font-weight:800;letter-spacing:.12em;color:#8a8cb0}
.cal div span{position:absolute;bottom:3px;right:5px;font-size:6.5pt}
.yr td{height:auto;padding:14px 2px;border:0}.yr .sq{width:16px;height:16px;border:1px solid #c9cbe0;border-radius:2px;margin:auto}
.cover{background:VAR;color:INK;padding:16mm}.cover .fr{border:1px solid currentColor;outline:.5px solid currentColor;outline-offset:-5px;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;opacity:1}
.cover .k{font-size:9pt;letter-spacing:.35em}.cover .t{font-family:PF;font-weight:800;font-size:44pt;line-height:1.05;margin:16px 0 10px}.cover .d{width:34px;border-top:2px solid #e4572e;margin:6px 0 18px}
.cover .s{font-size:12pt;line-height:1.5;max-width:120mm}.cover .f{position:absolute;bottom:30mm;font-size:7.5pt;letter-spacing:.3em}
</style>'''
COPY='© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.'
BOW='<svg viewBox="0 0 40 24" width="62" height="37" style="margin:14px 0 4px"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
def pg(body,num=None,right=''):
    f=f'<div class="foot">{num}</div>' if num else ''
    return f'<section class="pg"><div class="top"><span>THE PIANO BUTLER</span><span>{right}</span></div><div class="rule"></div>{body}{f}</section>'
def cover(title,sub,bg,ink):
    return (f'<section class="pg cover" style="background:{bg};color:{ink}"><div class="fr"><div class="k">THE PIANO BUTLER</div>{BOW}'
            f'<div class="t">{title}</div><div class="d"></div><div class="s">{sub}</div><div class="f">FREE TO PRINT · THEPIANOBUTLER.COM</div></div></section>')
lines=lambda n:''.join('<div class="ln"></div>' for _ in range(n))
D='MTWTFSS'
def doc(pages): return '<!doctype html><html><head><meta charset="utf-8">'+CSS+'</head><body>'+''.join(pages)+'</body></html>'

# 1. The week sheet: one page, written at the lesson, ticked at home.
rows=''.join('<tr><td></td><td></td>'+''.join('<td class="c"><span class="bx"></span></td>' for _ in D)+'</tr>' for _ in range(10))
ws=pg(f'''<div class="kick">Set at the lesson</div><h1>This week’s practice</h1>
<div class="g2" style="grid-template-columns:2fr 1fr 1fr;margin-bottom:10px"><div><div class="lab">Name</div><div class="ln"></div></div><div><div class="lab">Lesson</div><div class="ln"></div></div><div><div class="lab">Next lesson</div><div class="ln"></div></div></div>
<table><colgroup><col style="width:30%"><col style="width:36%">{'<col style="width:4.85%">'*7}</colgroup><thead><tr><th>Piece, scale or task</th><th>What to do · goal</th>{''.join(f'<th class="c">{d}</th>' for d in D)}</tr></thead><tbody>{rows}
<tr><td colspan="2"><b style="font-size:9pt">Minutes</b></td>{''.join('<td></td>' for _ in D)}</tr></tbody></table>
<div class="g2" style="margin-top:14px"><div class="box"><b>Listen for</b>{lines(4)}</div><div class="box"><b>The tricky spot</b>{lines(4)}</div>
<div class="box"><b>From my teacher</b>{lines(4)}</div><div class="box"><b>My question for next lesson</b>{lines(4)}</div></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:14px"><div class="sm">Tick a box each day you practise the line. Print a new sheet every week.</div><div style="text-align:right"><div class="lab">Grown-up’s check</div><span class="bx" style="width:22px;height:22px;margin-top:4px"></span></div></div>
<div class="sm" style="margin-top:auto">{COPY}</div>''',None,'ONE WEEK')
open('week.html','w').write(doc([ws]))

# 2. The year diary: undated, one month on two facing pages.
P=[cover('Year Diary','A whole year of practice, with no dates: start in any month. Your goals, your pieces and a page for every month.','#fffefa','#26296b')]
n=2
P.append(pg(f'''<div class="kick">Before you start</div><h1>How to use this diary</h1><p class="lead">One year, one book. It has no dates, so start in any month and fill in the month’s name yourself. It works with a teacher or on your own.</p>
<h3>Each month</h3><p class="lead">Two facing pages. On the left: write the dates in the squares, then the minutes you practised each day. On the right: your pieces, your technique and how the month went.</p>
<h3>All year</h3><p class="lead">Colour a square in the year page each day you practise, and add every piece to <i>My pieces</i> when you start it and when it is ready.</p>
<h3>At the end</h3><p class="lead">Look back over the year on the last pages: what you played, where you performed, and what is next.</p>
<h3>Which diary is this?</h3><table><tbody><tr><td style="width:34%"><b>Year Diary</b></td><td>A whole year, for the long view: practising on your own, or alongside lessons.</td></tr><tr><td><b>Practice Diary (12 weeks)</b></td><td>A term of lessons: the teacher’s list each week, and a page to draw what you learned.</td></tr><tr><td><b>This week (one page)</b></td><td>One loose sheet, filled in at the lesson and ticked at home.</td></tr><tr><td><b>My Practice Diary (mini)</b></td><td>For children: a mission each week and a certificate.</td></tr></tbody></table>
<h3>Good habits</h3><p class="lead">Short and often beats long and rare: ten minutes every day is better than an hour on Sunday. Practise at the same time each day, start with the hardest bar while you are fresh, and finish with something you love to play.</p>
<h3>Missed a week?</h3><p class="lead">Leave the squares empty and carry on. The diary is a record, not a test: an empty row shows where life got busy, and the next row starts fresh.</p>
<div class="sm" style="margin-top:auto">{COPY}</div>''',n,'YEAR DIARY')); n+=1
P.append(pg(f'''<div class="kick">My year</div><h1>This year I want to…</h1>
<div class="g2"><div><div class="lab">My name</div><div class="ln"></div></div><div><div class="lab">Year</div><div class="ln"></div></div><div><div class="lab">My teacher</div><div class="ln"></div></div><div><div class="lab">Lesson day and time</div><div class="ln"></div></div></div>
<h3>My goals for the year</h3>{lines(7)}<h3>Pieces I would love to play one day</h3>{lines(6)}<h3>Exams, concerts and dates to remember</h3><table><thead><tr><th style="width:26%">Date</th><th>What</th></tr></thead><tbody>{''.join('<tr><td></td><td></td></tr>' for _ in range(9))}</tbody></table>''',n,'YEAR DIARY')); n+=1
yr=''.join('<tr><td style="width:17%"><div class="ln" style="height:15px;margin-right:6px"></div></td>'+''.join('<td><div class="sq"></div></td>' for _ in range(31))+'</tr>' for _ in range(12))
P.append(pg(f'''<div class="kick">The year at a glance</div><h1>Every day I practised</h1><p class="lead">Write each month’s name, then colour a square for every day you practise.</p>
<table class="yr"><thead><tr><th>Month</th>{''.join(f'<th class="c" style="padding:2px 0;font-size:6pt;letter-spacing:0">{d}</th>' for d in range(1,32))}</tr></thead><tbody>{yr}</tbody></table>
<h3 style="margin-top:22px">Days I practised this year</h3><div class="g2" style="grid-template-columns:repeat(4,1fr)">{''.join(f'<div><div class="lab">{q}</div><div class="ln"></div></div>' for q in ['Months 1 to 3','Months 4 to 6','Months 7 to 9','Months 10 to 12'])}</div><div class="g2" style="margin-top:16px"><div class="box"><b>Most days in a row</b><div class="ln"></div></div><div class="box"><b>My best month</b><div class="ln"></div></div></div><div class="box" style="margin-top:10px"><b>Colour key</b><p class="sm" style="margin:2px 0 0">Use one colour for practice, another for a lesson day, and a star for a performance.</p></div><div class="box" style="margin-top:10px"><b>How the year is going</b>{lines(2)}</div>''',n,'YEAR DIARY')); n+=1
P.append(pg(f'''<div class="kick">All year</div><h1>My pieces</h1><table><thead><tr><th style="width:44%">Piece and composer</th><th>Started</th><th>Ready</th><th>Played for</th></tr></thead><tbody>{''.join('<tr><td></td><td></td><td></td><td></td></tr>' for _ in range(27))}</tbody></table>''',n,'YEAR DIARY')); n+=1
cal='<div class="cal">'+''.join(f'<div class="h">{d}</div>' for d in ['MON','TUE','WED','THU','FRI','SAT','SUN'])+''.join('<div><span>min</span></div>' for _ in range(42))+'</div>'
for m in range(1,13):
    P.append(pg(f'''<div style="display:flex;justify-content:space-between;align-items:flex-end"><div><div class="kick">Month {m} of 12</div><h1>Month: <span style="display:inline-block;width:62mm;border-bottom:1.4px solid #c9cbe0"></span></h1></div></div>
<div class="box" style="margin-bottom:10px"><b>This month’s goals</b>{lines(3)}</div><p class="sm" style="margin:0 0 6px">Write the date in each square’s corner and your minutes at the bottom.</p>{cal}''',n,'YEAR DIARY')); n+=1
    P.append(pg(f'''<div class="kick">Month {m} of 12</div><h1>How it went</h1>
<table><thead><tr><th style="width:46%">Pieces this month</th><th class="c">Learning</th><th class="c">Polishing</th><th class="c">Ready</th></tr></thead><tbody>{''.join('<tr><td></td><td class="c"><span class="bx"></span></td><td class="c"><span class="bx"></span></td><td class="c"><span class="bx"></span></td></tr>' for _ in range(10))}</tbody></table>
<h3>Technique: scales, arpeggios, exercises</h3>{lines(5)}
<div class="g2" style="margin-top:12px"><div class="box"><b>Best moment</b>{lines(4)}</div><div class="box"><b>Hardest thing</b>{lines(4)}</div></div>
<div class="g2" style="margin-top:10px;grid-template-columns:2fr 1fr"><div class="box"><b>Next month I will…</b>{lines(5)}</div><div class="box"><b>Days practised</b><div class="ln"></div><b style="margin-top:10px">Minutes in all</b><div class="ln"></div></div></div>''',n,'YEAR DIARY')); n+=1
P.append(pg(f'''<div class="kick">Looking back</div><h1>My year</h1><h3>Where I played</h3><table><thead><tr><th style="width:26%">Date</th><th>Where and what</th></tr></thead><tbody>{''.join('<tr><td></td><td></td></tr>' for _ in range(12))}</tbody></table>
<div class="g2" style="margin-top:14px"><div class="box"><b>The piece I am proudest of</b>{lines(4)}</div><div class="box"><b>What got easier</b>{lines(4)}</div></div>
<div class="box" style="margin-top:10px"><b>Next year I want to…</b>{lines(8)}</div>''',n,'YEAR DIARY')); n+=1
P.append(pg(f'''<div class="kick">Anything else</div><h1>Notes</h1>{lines(31)}''',n,'YEAR DIARY'))
open('year.html','w').write(doc(P)); print('year pages',len(P))
