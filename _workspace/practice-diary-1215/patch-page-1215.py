# Her 15 Dec 13:25 (Director's note 13:25): the top picture is the cover; "Inside the diary" goes right under the top block;
# the breadcrumb points to Books & Sheets (printables.html holds the diary's card), not the hidden Learn.
# python3 patch-page-1215.py printables/practice-diary.html   (asserts each change once; stops on a second run)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def one(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
one('<a href="../learn/">Learn</a> › Practice diary</div>', '<a href="../printables.html">Books &amp; Sheets</a> › Practice diary</div>')
one('<img src="img/practice-diary.jpg" alt="A week in the practice diary: the week\'s list with a tick box for each day, a face to draw for how it felt, and notes" width="910" height="1288">',
    '<img src="img/practice-diary-cover-1240.jpg" alt="The cover of the practice diary: navy, with the Piano Butler bow tie and the title Practice Diary" width="1240" height="1754">')
i = s.index('<div class="more"><h2>Inside the diary</h2>'); j = s.index('<div class="note">')
more = s[i:j]; assert more.count('<div class="more">') == 1 and more.endswith('</div></div></div>\n'), more[-40:]
s = s[:i] + s[j:]
one('\n<div class="how">', '\n' + more + '<div class="how">')
open(p, 'w', encoding='utf-8').write(s); print('ok')
