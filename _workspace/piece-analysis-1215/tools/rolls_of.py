"""Rolled chords as LilyPond engraves them (tools/arpeggios.ly logs every Arpeggio grob and the note heads it stands
before). rolls_of(ly, unit) -> sorted list of (beat, [midi, ... low to high]), beats = whole-note moment / unit + off."""
import os, re, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
def rolls_of(ly, unit, off=0.0):
    LP = shutil.which('lilypond') or __import__('lilypond').executable()
    t = open(ly).read(); d = os.path.dirname(os.path.abspath(ly))
    t = re.sub(r'\\include\s+"([^"/]+\.ly)"', lambda m: m.group(0) if m.group(1) in ('english.ly', 'articulate.ly') else
               '\\include "%s"' % os.path.join(d, m.group(1)), t)
    lines = t.split('\n'); k = max(i for i, l in enumerate(lines[:40]) if l.startswith(('\\version', '\\include')))
    lines.insert(k + 1, '\\include "%s"' % os.path.join(HERE, 'arpeggios.ly'))
    w = tempfile.mkdtemp(prefix='arps-')
    try:
        open(os.path.join(w, 'x.ly'), 'w').write('\n'.join(lines))
        r = subprocess.run([LP, '-s', '-dno-print-pages', '-o', 'x', 'x.ly'], cwd=w, capture_output=True, text=True)
        f = os.path.join(w, 'ARPS.txt')
        if not os.path.exists(f): raise RuntimeError(r.stderr[-2000:])
        out = {}
        for l in open(f):
            x = l.split()
            b = round(float(x[1]) / unit + off, 4); ms = sorted({int(v) for v in x[2:]})
            if ms: out[(b, tuple(ms))] = ms
        return sorted(out.items())
    finally:
        shutil.rmtree(w, ignore_errors=True)
if __name__ == '__main__':
    import sys
    for (b, _), ms in rolls_of(sys.argv[1], float(sys.argv[2])): print(b, ms)
