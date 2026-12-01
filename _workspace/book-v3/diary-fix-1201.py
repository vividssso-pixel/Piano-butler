# Her 1 Dec: Practice Diary fixes applied to the built HTML (src: /mnt/user-data/outputs/practice-diary.html).
# 1 technique rows blank; 2 no C on the weekly keyboards; 3 theory checklist from the Handbook's current chapter list.
import re, json, sys
src, rl, out = sys.argv[1:4]   # practice-diary.html, books/read/index.html, output html
s = open(src).read()
for w in ['Contrary motion', 'Chromatic', 'Arpeggios']:
    s = s.replace(f'<tr><td><b>{w}</b></td>', '<tr><td><b></b></td>')
s = re.sub(r'<text [^>]*font-family="Atkinson Hyperlegible,sans-serif">C</text>', '', s)
h = open(rl).read(); CH, _ = json.JSONDecoder().raw_decode(h[h.index('const CH = ') + 11:])
box = '<span class="fbox"></span>'; parts = []; cur = None
for c in CH:
    if not c['part'].startswith('Part '): continue
    name = c['part'].split('·', 1)[1].strip()
    if cur is None or cur[0] != name: cur = (name, []); parts.append(cur)
    if c['t'] != 'Part opener': cur[1].append(re.sub(r'^\d+ · ', '', c['t']))
blk = lambda ps: ''.join(f'<h4>{n}</h4>' + ''.join(f'<div>{box}<span>{t}</span></div>' for t in ts) for n, ts in ps)
i = [k for k, (n, _) in enumerate(parts) if n == 'Scales and keys'][0]
chunks = [blk(parts[:i]), blk(parts[i:])]
m = list(re.finditer(r'<div class="chk">(.*?)</div></div>(?=</div><div class="foot">)', s, re.S))
for mm, new in reversed(list(zip(m, chunks))): s = s[:mm.start()] + '<div class="chk">' + new + '</div></div>' + s[mm.end():]
# her 1 Dec: no Total minutes box; the question line spans the page
s = s.replace('<div><b>Total minutes</b><span class="fl"></span></div>', '').replace('<div><b>A question for next time</b>', '<div style="grid-column:1/-1"><b>A question for next time</b>')
# her 1 Dec: only Notes under the week's list (4 lines, full width); the how-to line says so
s = re.sub(r'<div class="fwk" style="margin-top:12px"><div><b>Notes</b>(?:<span class="fl"></span>){3}</div><div><b>What went well</b>(?:<span class="fl"></span>){3}</div>\s*<div style="grid-column:1/-1"><b>A question for next time</b><span class="fl"></span></div></div>',
           '<div class="fwk" style="margin-top:12px;grid-template-columns:1fr"><div><b>Notes</b>' + '<span class="fl"></span>' * 4 + '</div></div>', s)
s = s.replace('Before the next lesson,</b> write what went well and one question.', 'Before the next lesson,</b> jot down anything to remember in Notes: what went well, a question, a tricky bar.')
# her 1 Dec: the concert/exam page and both 'Music theory I know' pages are removed (47 pages)
for m in reversed([m for m in re.finditer(r'<section class="pg">.*?</section>', s, re.S) if 'A concert or an exam' in m.group(0) or 'Music theory I know' in m.group(0)]):
    s = s[:m.start()] + s[m.end():]
open(out, 'w').write(s)
# PDF: Chromium page.pdf({preferCSSPageSize:true, printBackground:true}), A4, 50 pages.
