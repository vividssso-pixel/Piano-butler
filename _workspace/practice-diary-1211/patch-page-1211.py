# printables/practice-diary.html, her 11 Dec 00:31: "How to use this diary" leaves the book and lives here, before the download button.
# The steps are the book's own words (practice-diary-src-1201.html p. 2). The footer line is left as it is (her apply.sh 239dbcf changes it).
import sys
p = sys.argv[1]; s = open(p).read()
def one(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old)); s = s.replace(old, new)
one('.small{font-size:13px;color:var(--muted);margin-top:10px}',
    '.small{font-size:13px;color:var(--muted);margin-top:10px}\n.use{margin:0 0 20px} .use h2{font-size:24px;font-weight:900;margin:0 0 6px} .use p{margin:0 0 8px} .use ol{margin:0;padding-left:20px} .use li{margin:6px 0}\n.ht{width:100%;border-collapse:collapse;font-size:15px} .ht td{border-bottom:1px solid var(--line);padding:7px 6px;vertical-align:top} .ht td:first-child{font-weight:700;width:38%}')
one('''    <a class="btn" href="pdf/practice-diary.pdf" download>''',
'''    <div class="use" id="how-to-use">
<h2>How to use this diary</h2>
<ol>
<li><b>At the start of the week,</b> you or your teacher fill in the week’s list: each piece, scale or task on its own line, with what to do and a goal (for example “bars 8–16, left hand alone, slowly”).</li>
<li><b>Each day,</b> tick every line you practised, and draw how you felt on the little face: happy, so-so or tired. Short and often beats long and rare: ten minutes every day is better than an hour on Sunday.</li>
<li><b>Before the next lesson,</b> jot down anything to remember in Notes: what went well, a question, a tricky bar. Bring the diary to your lesson, or use it to plan your next week.</li>
</ol>
</div>
    <a class="btn" href="pdf/practice-diary.pdf" download>''')
one('''<h2>How to use it</h2><ol><li>At the start of the week, you or your teacher write each piece, scale or task on its own line, with what to do and a goal.</li><li>Each day, tick every line you practised, and draw the mouth on the little face to show how it felt. Ten minutes every day beats an hour on Sunday.</li><li>Before the next lesson, jot down anything to remember in Notes: what went well, a question, a tricky bar.</li></ol>''',
'''<h2>What goes on the list</h2>
<table class="ht"><tbody>
<tr><td>Technique</td><td>Scales, arpeggios, exercises: which ones, how fast.</td></tr>
<tr><td>Pieces</td><td>One line each: which bars, and what to listen for.</td></tr>
<tr><td>Theory</td><td>This week’s topic: read it, write it, then play it.</td></tr>
<tr><td>Aural and sight-reading</td><td>A few minutes: sing it back, clap it back, read something new.</td></tr>
</tbody></table>''')
one('On the right: three grand staves and a keyboard to draw what you learned.',
    'On the right: two grand staves, each with a keyboard under it, to draw what you learned.')
one('Also:</b> about me, my goals,', 'Also:</b> about me, my goals,')
one('<b>Also:</b> about me, my goals, a list of your pieces, and a circle of fifths with all 12 major and 12 minor keys to colour as you learn them.</div>',
    '<b>Also:</b> about me, my goals, a list of your pieces, and a circle of fifths with all 12 major and 12 minor keys to colour as you learn them. A QR code inside the front leads back to this page.</div>')
one('alt="Draw it: staves and a keyboard"', 'alt="Draw it: a grand staff, a keyboard, a grand staff, a keyboard"')
assert s.count('© 2026 Piano Butler. Made by a piano teacher') == 1
open(p, 'w').write(s); print('ok')
