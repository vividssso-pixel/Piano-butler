# Proves the content is unchanged: the words of the old sheet (head, title and foot taken out) = the words in the new
# sheet's body box; the old foot's words = the new foot's words (the © line as her 16 Dec call: OLD_C -> NEW_C). Lists every other difference (head, title).
import pymupdf, json, re, subprocess
OLD_C = '© 2026 Piano Butler. Free to print as many copies as you like for yourself, your family or your students. Please share the link, not the file.'
NEW_C = '© 2026 Piano Butler. All rights reserved.'
A = json.load(open('work/analysis.json')); F = json.load(open('work/frames/frames.json'))
def words(t): return re.sub(r'\s+', ' ', t).strip().split(' ')
def ptt(path, *a): return subprocess.run(['pdftotext', '-q', *a, path, '-'], capture_output=True, text=True).stdout
out = {}; bad = 0
for s, a in A.items():
    old_all = ptt(f'repo/printables/pdf/sheets/{s}.pdf'); new_all = ptt(f'work/new/{s}.pdf')
    old_c = pymupdf.open(f'work/clean-{s}.pdf')[0].get_text('text')
    f = F[s]; np_ = pymupdf.open(f'work/new/{s}.pdf')[0]
    new_c = np_.get_text('text', clip=pymupdf.Rect(f['x0'] - 2, f['y0'] - 2, f['x1'] + 2, f['y1'] + 2))
    same_content = words(old_c) == words(new_c)
    # the old foot's words, with the © line as her 16 Dec call has it (specs.py OLD_C -> NEW_C)
    old_foot = re.sub(r'\s+', ' ', ' '.join(a['foot'])).replace(OLD_C, NEW_C); new_foot = np_.get_text('text', clip=pymupdf.Rect(0, f['footTop'] - 2, f['W'], f['H']))
    nf = [w for w in words(new_foot) if w != '1']   # the page plaque
    same_foot = words(old_foot) == nf
    # whole-page word difference (multiset), pdftotext, old vs new
    from collections import Counter
    co, cn = Counter(words(old_all)), Counter(words(new_all))
    gone = sorted((co - cn).elements()); added = sorted((cn - co).elements())
    out[s] = dict(content_same=same_content, foot_same=same_foot, content_words=len(words(old_c)), only_old=gone, only_new=added)
    if not (same_content and same_foot): bad += 1
    print(f"{s:34} content {'SAME' if same_content else 'DIFF'} ({len(words(old_c))} words)  foot {'SAME' if same_foot else 'DIFF'}  | only old: {' '.join(gone)} | only new: {' '.join(added)}")
json.dump(out, open('work/textcheck.json', 'w'), indent=1, ensure_ascii=False)
print('problems:', bad)
