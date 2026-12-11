# The diary's download page follows round 2 (32 pages; One key a day after About me; the circle of fifths at the back).
# python3 patch-page-1211b.py printables/practice-diary.html   (asserts each change once)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def one(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
one('<span>31 (12 weeks)</span>', '<span>32 (12 weeks)</span>')
one('<b>Also:</b> about me, my goals, a list of your pieces, and a circle of fifths with all 12 major and 12 minor keys to colour as you learn them.',
    '<b>Also:</b> about me, one key a day (a keyboard to colour for each of the twelve weeks), my goals, a list of your pieces, and at the back a circle of fifths with all 12 major and 12 minor keys to colour as you learn them.')
open(p, 'w', encoding='utf-8').write(s); print('ok')
