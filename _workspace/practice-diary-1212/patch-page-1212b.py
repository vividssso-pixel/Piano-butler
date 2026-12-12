# The diary's download page after the back cover (her 12 Dec 14:47): 31 -> 32 pages.
# python3 patch-page-1212b.py printables/practice-diary.html   (asserts the change once)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
a, b = '<span>31 (12 weeks)</span>', '<span>32 (12 weeks)</span>'
assert s.count(a) == 1, s.count(a); s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print('ok')
