"""January bundles: per level, the student copy (Level book, then the level's Workbook pages) and the teacher copy (+ the Workbook answers)."""
import fitz
WB = fitz.open('/tmp/lb/wb.pdf')
def pages(spec): return [p for part in spec.split(',') for p in (range(int(part.split('-')[0]), int(part.split('-')[-1]) + 1))]
L = {'beginner': ('5-11,29-33,43,57-58,130-131', '27-28,42,56,72,144'),
     'prelim': ('12-15,34-36,44-45,51-53,59-61,64,73-74,82-83,132-133', '27-28,42,56,72,81,112-113,144'),
     'grade1': ('16-22,46-47,62-63,75,77,84-85,134-135', '27-28,56,72,81,112-113,144'),
     'grade2': ('23-24,37,49-50,65-66,76,86-88,114-116', '27-28,42,56,72,81,112-113,129')}
NAME = {'beginner': 'Beginner', 'prelim': 'Prelim', 'grade1': 'Grade 1', 'grade2': 'Grade 2'}
for k, (wb, ans) in L.items():
    for who in ('student', 'teacher'):
        out = fitz.open(); out.insert_pdf(fitz.open(f'/tmp/lb/out/levelbook-{k}.pdf'))
        for p in pages(wb): out.insert_pdf(WB, from_page=p - 1, to_page=p - 1)
        if who == 'teacher':
            for p in pages(ans): out.insert_pdf(WB, from_page=p - 1, to_page=p - 1)
        fn = f'/tmp/lb/out/January bundle - {NAME[k]} - {who}.pdf'; out.save(fn, garbage=3, deflate=True); print(fn, len(out))
