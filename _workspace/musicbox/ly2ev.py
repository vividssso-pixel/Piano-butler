# python3 -I ly2ev.py <in.ly> <out.json>: run LilyPond with a logging engraver; every printed note with its staff, time (in quarters,
# from the start of the score as printed, repeats not unfolded), length, and SPELLED pitch (letter, alteration, octave). Grace notes skipped.
import sys, subprocess, os, json, re
src, out = sys.argv[1], sys.argv[2]
d = os.path.dirname(os.path.abspath(src)); base = os.path.splitext(os.path.basename(src))[0]
subprocess.run(['convert-ly', '-e', src], cwd=d, capture_output=True)
txt = open(src).read()
LOG = r'''
#(define (note-logger ctx)
  (make-engraver
    (listeners
      ((tie-event engraver event)
        (let* ((m (ly:context-current-moment ctx)) (st (ly:context-find ctx 'Staff)) (sid (if st (ly:context-id st) "?")))
          (format (current-error-port) "TIE|~a|~a\n" sid (exact->inexact (ly:moment-main m)))))
      ((note-event engraver event)
        (let* ((p (ly:event-property event 'pitch)) (m (ly:context-current-moment ctx)) (du (ly:event-property event 'duration))
               (st (ly:context-find ctx 'Staff)) (sid (if st (ly:context-id st) "?")))
          (if (and (ly:pitch? p) (equal? (ly:moment-grace m) 0))
            (format (current-error-port) "EV|~a|~a|~a|~a|~a|~a\n" sid (exact->inexact (ly:moment-main m))
              (exact->inexact (ly:moment-main (ly:duration-length du))) (ly:pitch-notename p) (ly:pitch-alteration p) (ly:pitch-octave p))))))))
\layout { \context { \Voice \consists #note-logger } }
'''
m = re.search(r'\\version\s+"[^"]*"', txt)
txt = (txt[:m.end()] + LOG + txt[m.end():]) if m else LOG + txt
open(os.path.join(d, base + '-ev.ly'), 'w').write(txt)
r = subprocess.run(['lilypond', '-s', '-dno-print-pages', '-o', base + '-ev', base + '-ev.ly'], cwd=d, capture_output=True, text=True)
ev = []; ties = set()
for line in r.stderr.splitlines():
    if line.startswith('TIE|'):
        _, sid, t = line.split('|'); ties.add((sid, round(float(__import__('fractions').Fraction(t)) * 4, 4)))
    if line.startswith('EV|'):
        _, sid, t, L, n, a, o = line.split('|'); F = __import__('fractions').Fraction
        ev.append({'staff': sid, 't': round(float(F(t)) * 4, 4), 'len': round(float(F(L)) * 4, 4), 'letter': 'CDEFGAB'[int(n)], 'alt': float(__import__('fractions').Fraction(a)) * 2, 'oct': int(o) + 4})
if not ev: print(r.stderr[-2000:]); sys.exit(1)
for e in ev: e['tie'] = (e['staff'], e['t']) in ties   # this note is tied on to the next one of the same pitch
json.dump(ev, open(out, 'w')); print(len(ev), 'notes;', sorted({e['staff'] for e in ev}))
