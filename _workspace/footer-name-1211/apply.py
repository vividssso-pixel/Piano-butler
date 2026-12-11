raise SystemExit('cancelled by D22, 11 Dec 2026: the site footer stays "© 2026 Piano Butler". Do not run.')
#!/usr/bin/env python3
# Her name on the site footer line (D21; her 10 Dec 23:58 "다 적용해서 바꿔줘", 11 Dec 00:00 "스케일은 이미 올라간 것도", relayed by the Director room).
# Changes ONE string in the sheet-page template and in every tracked HTML page that carries it; nothing else.
# python3 apply.py <repo root>          dry run: lists files and checks each would change by exactly that string
# python3 apply.py <repo root> --go     writes the files
import os, subprocess, sys
ROOT = sys.argv[1]; GO = '--go' in sys.argv
PAIRS = [('© 2026 Piano Butler. Made for everyone', '© 2026 Clara Sohyun Park · Piano Butler. Made for everyone'),
         ('© 2026 Piano Butler. Made by a piano teacher', '© 2026 Clara Sohyun Park · Piano Butler. Made by a piano teacher')]  # 2nd: practice-diary.html
done = []
for OLD, NEW in PAIRS:
  files = subprocess.run(['git', '-C', ROOT, 'grep', '-l', '-F', OLD, '--', '*.html', '_workspace/printables-doors/make-pages.py'],
                         capture_output=True, text=True).stdout.split()
  files = [f for f in files if not f.startswith('_workspace/') or f == '_workspace/printables-doors/make-pages.py']
  for f in files:
    p = os.path.join(ROOT, f); s = open(p, encoding='utf-8').read()
    n = s.count(OLD); assert n == 1, (f, n)
    t = s.replace(OLD, NEW)
    assert len(t) - len(s) == len(NEW) - len(OLD)
    done.append(f)
    if GO: open(p, 'w', encoding='utf-8').write(t)
    print(('changed ' if GO else 'would change ') + f)
print(len(done), 'files')
