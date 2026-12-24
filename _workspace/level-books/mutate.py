#!/usr/bin/env python3
"""Does check_levelbook.py catch a damaged level book? Each kind of damage is made on a copy; the checker must fail on it.

    python3 mutate.py <student.pdf> <teacher.pdf> <handbook.pdf> <workbook.pdf> house.json <level> <scratch dir>

A checker that says ALL OK proves little until it has been shown to say NO. Run this after any change to the checker.
"""
import sys, os, re, subprocess, shutil
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pbtext as T, check_levelbook as C

LEVELS = ['Beginner', 'Prelim', 'Grade 1', 'Grade 2', 'Grade 3', 'Grade 4', 'Grade 5']


def rewrite(page, row, new):
    """Put other words where a row of text stands (same place, weight, size, colour)."""
    y, x0, x1, text, size, bold, color = row
    page.add_redact_annot(fitz.Rect(x0 - 0.5, y - size * 0.55, x1 + 0.5, y - size * 0.15))
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    T.write(page, x0, y, new, 'B' if bold else 'R', size, T.rgb(color))


def body_rows(doc, lo=4):
    for i in range(lo, len(doc)):
        yield i, C.rows(doc[i])


def find(doc, test, lo=4, hi=None):
    for i, RR in body_rows(doc, lo):
        if hi is not None and i >= hi: break
        tags = [r for r in RR if r[3] in ('SEE ALSO', 'PRACTISE IT') and r[0] > 600]
        for r in RR:
            if test(i, r, RR, tags): return i, r
    return None, None


def main():
    st, te, hb, wb, hj, level, tmp = sys.argv[1:8]
    os.makedirs(tmp, exist_ok=True)
    nbody = len(fitz.open(st))
    in_tag = lambda r, tags: any(abs(r[0] - t[0]) < 45 and r[0] >= t[0] - 1 for t in tags)
    cases = []

    def case(name, who, fn, src=None):
        out = os.path.join(tmp, re.sub(r'[^a-z0-9]+', '-', name.lower()) + '.pdf')
        d = fitz.open(src or (te if who == 'teacher' else st))
        ok = fn(d)
        if ok is False: cases.append((name, None, who)); return
        d.save(out, garbage=3, deflate=True); cases.append((name, out, who))

    def swap(d): d.move_page(9, 11)
    def drop(d): d.delete_page(10)
    def dot(d): d[11].draw_circle((300, 400), 0.5, color=(0, 0, 0), fill=(0, 0, 0))
    def word(d):
        i, r = find(d, lambda i, r, RR, tags: 200 < r[0] < 600 and len(r[3].split()) >= 4 and not r[5] and not C.PREF.search(r[3]) and 'chapter' not in r[3] and 'room' not in r[3] and not in_tag(r, tags))
        if r is None: return False
        w = r[3].split(' '); w[1] = 'never' if w[1] != 'never' else 'always'; rewrite(d[i], r, ' '.join(w))
    def foot(d):
        RR = C.rows(d[9]); r = [x for x in RR if x[0] > 808 and x[5] and x[3].strip().isdigit()][0]; rewrite(d[9], r, '11')
    def see_also(d):
        def t(i, r, RR, tags): return any(tg[3] == 'SEE ALSO' and abs(r[0] - tg[0]) < 1 and r[1] > tg[1] for tg in tags) and re.search(r'p\.[\u00a0 ]\d+', r[3])
        i, r = find(d, t)
        if r is None: return False
        rewrite(d[i], r, re.sub(r'(p\.[\u00a0 ])(\d+)', lambda m: m.group(1) + str(int(m.group(2)) + 1), r[3], count=1))
    def see_also_level(d):
        def t(i, r, RR, tags): return any(tg[3] == 'SEE ALSO' and abs(r[0] - tg[0]) < 1 and r[1] > tg[1] for tg in tags) and re.search(r'\((Beginner|Prelim|Grade[\u00a0 ]\d)\)', r[3])
        i, r = find(d, t)
        if r is None: return False
        def other(m):
            cur = m.group(1).replace('\u00a0', ' '); return '(' + next(l for l in LEVELS if l != cur and l != 'Grade 5') + ')'
        rewrite(d[i], r, re.sub(r'\((Beginner|Prelim|Grade[\u00a0 ]\d)\)', other, r[3], count=1))
    def practise(d):
        def t(i, r, RR, tags): return any(tg[3] == 'PRACTISE IT' and abs(r[0] - tg[0]) < 1 and r[1] > tg[1] for tg in tags)
        i, r = find(d, t)
        if r is None: return False
        rewrite(d[i], r, re.sub(r'\d+', lambda m: str(int(m.group(0)) + 2), r[3], count=1))
    def sentence(d):
        i, r = find(d, lambda i, r, RR, tags: 80 < r[0] < 690 and C.PREF.search(r[3]) and not in_tag(r, tags) and not r[5])
        if r is None: return False
        rewrite(d[i], r, C.PREF.sub(lambda m: m.group(0)[:-len(m.group(1))] + str(int(m.group(1)) + 1), r[3], count=1))
    def own_page(d):                                      # 'the keyboard on page 13' -> 'page 14'
        i, r = find(d, lambda i, r, RR, tags: 80 < r[0] < 800 and C.PAGEW.search(r[3]) and not r[5])
        if r is None: return False
        rewrite(d[i], r, C.PAGEW.sub(lambda m: m.group(0)[:-len(m.group(2))] + str(int(m.group(2)) + 1), r[3], count=1))
    def bracket(d):
        i, r = find(d, lambda i, r, RR, tags: 80 < r[0] < 690 and re.search(r'[(,] ?(Beginner|Prelim|Grade \d)\)', r[3]) and not in_tag(r, tags))
        if r is None: return False
        def other(m): return m.group(0).replace(m.group(1), next(l for l in LEVELS if l != m.group(1)))
        rewrite(d[i], r, re.sub(r'[(,] ?(Beginner|Prelim|Grade \d)\)', other, r[3], count=1))
    def read(d):
        i, r = find(d, lambda i, r, RR, tags: 55 < r[0] < 80 and r[6] == C.CORAL and 'READ P' in r[3])
        if r is None: return False
        d[i].add_redact_annot(fitz.Rect(r[1] - 0.5, r[0] - 4.5, r[2] + 0.5, r[0] - 1)); d[i].apply_redactions(images=0, graphics=0)
        new = re.sub(r'(\d+)( FIRST)$', lambda m: str(int(m.group(1)) + 1) + m.group(2), r[3])
        T.write(d[i], r[1], r[0], new, 'B', r[4], T.rgb(r[6]), ls=0.18 * r[4])
    def second_line(d):                                   # a SEE ALSO that grew to two lines loses its second line
        for i, RR in body_rows(d):
            tags = [r for r in RR if r[3] in ('SEE ALSO', 'PRACTISE IT') and r[0] > 600]
            sa = [t for t in tags if t[3] == 'SEE ALSO']
            for t in sa:
                nxt = [r for r in RR if t[0] + 5 < r[0] < t[0] + 30 and abs(r[1] - t[1]) < 1 and not r[5]]
                if nxt:
                    r = nxt[0]; d[i].add_redact_annot(fitz.Rect(r[1] - 0.5, r[0] - r[4] * 0.55, r[2] + 0.5, r[0] - r[4] * 0.15)); d[i].apply_redactions(images=0, graphics=0); return
        return False
    def ans_label(d):
        i, r = find(d, lambda i, r, RR, tags: r[6] == C.CORAL and r[5] and re.fullmatch(r'p\. ?\d+', r[3]) and r[1] < 60, lo=nbody)
        if r is None: return False
        rewrite(d[i], r, 'p. %d' % (int(r[3].split('.')[1]) + 1))
    def ans_word(d):
        i, r = find(d, lambda i, r, RR, tags: r[1] > 100 and 120 < r[0] < 700 and len(r[3].split()) > 3 and not r[5], lo=nbody)
        if r is None: return False
        d[i].draw_rect(fitz.Rect(r[1], r[0] - 7, r[1] + 30, r[0] + 2), color=(1, 1, 1), fill=(1, 1, 1))
        T.write(d[i], r[1], r[0], 'Wrong', 'R', r[4], T.rgb(r[6]))
    def ans_page(d): d.delete_page(len(d) - 1)

    case('two pages swapped', 'student', swap)
    case('a page left out', 'student', drop)
    case('a dot of ink on a body page', 'student', dot)
    case('one word of a sentence changed', 'student', word)
    case('a wrong page number at the foot', 'student', foot)
    case('SEE ALSO: a wrong page number', 'student', see_also)
    case('SEE ALSO: a wrong level', 'student', see_also_level)
    case('SEE ALSO: the second line gone', 'student', second_line)
    case('PRACTISE IT: wrong pages', 'student', practise)
    case('a sentence names the wrong page', 'student', sentence)
    case('a sentence names the wrong page of its own book ("page N")', 'student', own_page)
    case('a sentence names the wrong level', 'student', bracket)
    case('READ ... FIRST names the wrong page', 'student', read)
    case('an answer row under the wrong page', 'teacher', ans_label)
    case('an answer changed', 'teacher', ans_word)
    case('the last answers page gone', 'teacher', ans_page)
    case('the student copy handed in as the teacher copy', 'teacher', lambda d: None, src=st)

    caught = missed = skipped = 0
    for name, out, who in cases:
        if out is None: skipped += 1; print(f'  -      {name}: nothing in this book to damage that way'); continue
        r = subprocess.run([sys.executable, os.path.join(HERE, 'check_levelbook.py'), out, hb, wb, hj, level, who], capture_output=True, text=True)
        fails = [l.strip() for l in r.stdout.splitlines() if l.strip().startswith('FAIL')]
        if fails: caught += 1; print(f'  CAUGHT {name}: {fails[0][:150]}')
        else: missed += 1; print(f'  MISSED {name}  <-- the checker said ALL OK'); print((r.stdout + r.stderr)[-300:])
    print(f'{caught} caught, {missed} missed, {skipped} not applicable')
    sys.exit(1 if missed else 0)


if __name__ == '__main__':
    main()
