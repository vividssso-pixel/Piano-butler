# python3 patch-pages.py <copyright-line-1218/out> <out>  : exact-once edits to the two open pages (on the copyright kit's versions)
import sys, os
SRC, OUT = sys.argv[1:]
def patch(f, edits):
    s = open(os.path.join(SRC, f), encoding='utf-8').read()
    for a, b, n in edits:
        assert s.count(a) == n, (f, s.count(a), a[:70]); s = s.replace(a, b)
    os.makedirs(os.path.dirname(os.path.join(OUT, f)), exist_ok=True); open(os.path.join(OUT, f), 'w', encoding='utf-8').write(s)
DESC = 'One A4 page for a week of piano practice: ten lines for pieces and tasks, a box to tick for each day, a face for how you felt and lines for notes.'
OLD = 'One A4 page for a week of piano practice: pieces, scales and tasks with a box for each day, the tricky spot, notes from the teacher and a question for next lesson.'
ALT = 'Weekly piano practice sheet: the free printable page'
patch('printables/weekly-practice-sheet.html', [
 (OLD, DESC, 3),
 (ALT, 'Weekly piano practice sheet: ten lines with a box for each day from Monday to Sunday, a row of faces and lines for notes', 2),
 ('At the lesson, write each piece, scale or task with what to do and the goal. At home, tick a box each day you practise the line, then print a new sheet for the next week.',
  'Write each piece or task with what to do and the goal, at the lesson or on your own. At home, tick a box each day you practise the line, then print a new sheet for the next week.', 1),
 ('This page comes from the Piano Butler Practice Diary,', 'This is the “This week” page of the Piano Butler Practice Diary,', 1),
 ('<li>Your name, the lesson and the next lesson</li><li>Ten lines for pieces, scales or tasks, each with what to do and a goal, and a box for every day from Monday to Sunday</li><li>A row for the minutes each day</li><li>Four boxes: Listen for, The tricky spot, From my teacher, My question for next lesson</li><li>A grown-up’s check</li>',
  '<li>The date and the next lesson</li><li>Ten lines for pieces or tasks, each with what to do and a goal, and a box for every day from Monday to Sunday</li><li>How I felt: a face for each day, where you draw the mouth</li><li>Seven lines for notes</li>', 1),
 ('Fill it in together at the lesson. Write the question for next lesson during the week, while you still remember it.',
  'Fill in the list at the lesson, or on your own. When a question comes up during the week, write it under Notes and take the sheet to the next lesson.', 1),
 ('Print one for each student each week. The “From my teacher” box is yours to fill in.',
  'Print one for each student each week. Write the goal beside each piece, so the student knows what to do at home.', 1)])
patch('printables.html', [('One week of practice: what to play, a box for each day, and a question for next lesson.', 'One week of practice: what to play, a box for each day, how you felt, and room for notes.', 1)])
