#!/usr/bin/env python3
"""ATCL list page: search snippet and first screen (Library, 1 Jan 2027; her "웅").
Changes ONE file: Trinity/Diploma/piano-repertoire_trinity_atcl.html
 - <title>, meta description, og:title, og:description
   (the old description called the 241 listed works "own-choice": in Trinity's words own choice = unlisted)
 - the "Performance time" box at the top becomes "At a glance" + a Level line comparing ATCL / LTCL / FTCL
 - the About section at the foot gains one paragraph and a three-row table (ATCL / LTCL / FTCL)
Facts: Trinity, Classical Music Performance Diplomas Syllabus, online edition March 2026
 (levels p. 5; entry requirements p. 5; mark scheme p. 11; recital timings p. 13; memory p. 15; results 80/60).
"Exam 40 min" was on the page before and is kept as it was.
Each replacement must match exactly once, and the file must be the one of 9198425d (md5 below), or nothing is written.
Usage: python3 patch.py [--go]   (dry run without --go)
"""
import hashlib, sys, pathlib
F = pathlib.Path('Trinity/Diploma/piano-repertoire_trinity_atcl.html')
MD5 = 'f76ce84505a0a4c472134f98ff806b1f'
OLD_T = 'ATCL Piano Syllabus 2026: Full Repertoire List (241 Works) | Piano Butler'
NEW_T = 'ATCL Piano Syllabus 2026: Repertoire List &amp; Exam Rules | Piano Butler'
OLD_D = 'Trinity ATCL piano syllabus 2026: all 241 own-choice works on one page. Filter by era, nationality and focus area, search by composer. Free, no login.'
NEW_D = 'ATCL piano syllabus 2026: a 32–38 minute recital of at least two works, 96 marks for the recital and 4 for the programme. All 241 listed works on one page. Free.'
L = "../../Trinity/Diploma/piano-repertoire_trinity_"
EDITS = [
  ('<title>%s</title>' % OLD_T, '<title>%s</title>' % NEW_T),
  ('<meta name="description" content="%s">' % OLD_D, '<meta name="description" content="%s">' % NEW_D),
  ('<meta property="og:title" content="%s">' % OLD_T, '<meta property="og:title" content="%s">' % NEW_T),
  ('<meta property="og:description" content="%s">' % OLD_D, '<meta property="og:description" content="%s">' % NEW_D),
  ("        <strong style={{color:'#26296b'}}>Performance time:</strong> 32–38 min · Exam 40 min · Min. 2 works · Own choice permitted*\n",
   "        <strong style={{color:'#26296b'}}>At a glance:</strong> Recital 32–38 min · Exam 40 min · At least 2 works · Marks: recital 96, programme 4 · Pass 60, Distinction 80 · No memory needed · No age limit or earlier exam needed · Own choice permitted*\n"
   "        <div style={{marginTop:6}}><strong style={{color:'#26296b'}}>Level:</strong> ATCL is Level 4, the standard of a first-year degree recital · Compare <a href=\"" + L + "ltcl.html\" style={{color:'#26296b', fontWeight:700}}>LTCL</a> Level 6, 37–43 min · <a href=\"" + L + "ftcl.html\" style={{color:'#26296b', fontWeight:700}}>FTCL</a> Level 7, 42–48 min</div>\n"),
  ("Always check the board's current syllabus before you enter.</p>",
   "Always check the board's current syllabus before you enter.</p>"
   "<h2 style=\"font-size:16px;margin:14px 0 6px\">ATCL, LTCL and FTCL compared</h2>"
   "<p style=\"margin:0 0 6px\">ATCL is a Level 4 diploma, the standard of a first-year undergraduate recital. There is no minimum age and no earlier exam to pass first. A result of 60 is a pass and 80 a distinction.</p>"
   "<table style=\"border-collapse:collapse;font-size:14px;margin:0 0 8px\"><thead><tr>"
   "<th style=\"text-align:left;padding:4px 14px 4px 0;border-bottom:1px solid #d8d9e8\">Diploma</th>"
   "<th style=\"text-align:left;padding:4px 14px 4px 0;border-bottom:1px solid #d8d9e8\">Level</th>"
   "<th style=\"text-align:left;padding:4px 14px 4px 0;border-bottom:1px solid #d8d9e8\">Recital</th>"
   "<th style=\"text-align:left;padding:4px 0;border-bottom:1px solid #d8d9e8\">Standard</th></tr></thead><tbody>"
   "<tr><td style=\"padding:4px 14px 4px 0\">ATCL</td><td style=\"padding:4px 14px 4px 0\">4</td><td style=\"padding:4px 14px 4px 0\">32–38 min</td><td style=\"padding:4px 0\">first-year degree recital</td></tr>"
   "<tr><td style=\"padding:4px 14px 4px 0\"><a href=\"" + L + "ltcl.html\">LTCL</a></td><td style=\"padding:4px 14px 4px 0\">6</td><td style=\"padding:4px 14px 4px 0\">37–43 min</td><td style=\"padding:4px 0\">final-year degree recital</td></tr>"
   "<tr><td style=\"padding:4px 14px 4px 0\"><a href=\"" + L + "ftcl.html\">FTCL</a></td><td style=\"padding:4px 14px 4px 0\">7</td><td style=\"padding:4px 14px 4px 0\">42–48 min</td><td style=\"padding:4px 0\">postgraduate recital</td></tr>"
   "</tbody></table>"),
]
s = F.read_bytes()
if hashlib.md5(s).hexdigest() != MD5:
    sys.exit('STOP: %s is not the file of 9198425d (md5 %s). Nothing written.' % (F, hashlib.md5(s).hexdigest()))
t = s.decode('utf-8')
for old, new in EDITS:
    n = t.count(old)
    if n != 1: sys.exit('STOP: found %d times (want 1): %r. Nothing written.' % (n, old[:80]))
    t = t.replace(old, new)
print('OK: %d replacements ready.' % len(EDITS))
if '--go' in sys.argv:
    F.write_bytes(t.encode('utf-8')); print('Written:', F, hashlib.md5(t.encode()).hexdigest())
else:
    print('Dry run: nothing written. Add --go.')
