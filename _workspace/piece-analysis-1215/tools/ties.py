"""Ties as LilyPond engraves them (tools/ties.ly logs every Tie grob). ties_of(ly, unit) -> sorted list of
(left beat, right beat, midi), beats = whole-note moment / unit + off. Shared by tie_check.py and the notes builders."""
import os, re, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
def ties_of(ly, unit, off=0.0):
    LP = shutil.which('lilypond') or __import__('lilypond').executable()
    t = open(ly).read()
    d = os.path.dirname(os.path.abspath(ly))
    t = re.sub(r'\\include\s+"([^"/]+\.ly)"', lambda m: m.group(0) if m.group(1) in ('english.ly', 'articulate.ly') else
               '\\include "%s"' % os.path.join(d, m.group(1)), t)
    lines = t.split('\n'); k = max(i for i, l in enumerate(lines[:40]) if l.startswith(('\\version', '\\include')))
    lines.insert(k + 1, '\\include "%s"' % os.path.join(HERE, 'ties.ly'))
    w = tempfile.mkdtemp(prefix='ties-')
    try:
        open(os.path.join(w, 'x.ly'), 'w').write('\n'.join(lines))
        r = subprocess.run([LP, '-s', '-dno-print-pages', '-o', 'x', 'x.ly'], cwd=w, capture_output=True, text=True)
        f = os.path.join(w, 'TIES.txt')
        if not os.path.exists(f): raise RuntimeError(r.stderr[-2000:])
        out = set()
        for l in open(f):
            _, a, b, p, pr = l.split()
            if int(p) != int(pr): continue          # not a tie between the same pitch
            out.add((round(float(a) / unit + off, 4), round(float(b) / unit + off, 4), int(p)))
        return sorted(out)
    finally:
        shutil.rmtree(w, ignore_errors=True)
