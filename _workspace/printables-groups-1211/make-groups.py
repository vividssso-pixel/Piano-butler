#!/usr/bin/env python3
# Single pages shelf in groups (her 11 Dec 20:38-20:44; Director's note 22:16). Keeps every card's line as it is (so other scripts that
# find a card by its exact line, e.g. _workspace/fingering-chart-1211/open-fingering-chart.py, still work), and arranges the cards
# under a row of jump buttons and a small heading per group. A group and its button show only when the group has an open card
# (a small script decides on load, after the ?preview=1 line; the file is also written with the right `hidden` for no-script readers).
# The nine technical work checklists stay hidden and out of every group (her 21:40: not opened), even with ?preview=1.
# The two sheets of e5cd0fd (large staff paper 5.5 mm, grand staff paper 2.5 mm) leave the shelf; the four manuscript papers come in, held.
# The weekly sheet's card is named as the sheet is: "This week's practice".
#   python3 make-groups.py <repo> preview   -> printables-groups-preview.html (noindex, not linked)
#   python3 make-groups.py <repo> apply     -> printables.html in place (her word; run by apply.sh)
import os, re, sys
ROOT, MODE = sys.argv[1:3]
src = os.path.join(ROOT, 'printables.html')
s = open(src, encoding='utf-8').read()
if 'data-grp' in s:
    print('printables.html already has groups: nothing to do'); sys.exit(0)
START = '<div class="shelf sheets">'
assert s.count(START) == 1
i = s.index(START) + len(START)
j = s.index('\n</div>\n<div class="note">', i)
block = s[i:j]
cards = re.findall(r'^\s*(<a class="sh"[^\n]*</a>)\s*$', block, re.M)
left = re.sub(r'^\s*<a class="sh"[^\n]*</a>\s*$', '', block, flags=re.M)
assert not re.sub(r'<!--.*?-->', '', left, flags=re.S).strip(), 'something other than cards on the shelf'
def slug(c): return re.search(r'href="/printables/([a-z0-9-]+)\.html', c).group(1)
C = {slug(c): c for c in cards}
assert len(C) == len(cards)
for old in ('large-staff-paper', 'grand-staff-manuscript-paper'):   # set aside (e5cd0fd)
    C.pop(old, None)
NEW = {
    'manuscript-paper-large': ('Manuscript paper · Large', 'Five staves, 5 mm between the lines, no clef: big enough for first notes.'),
    'manuscript-paper-medium': ('Manuscript paper · Medium', 'Six staves, 4 mm between the lines, no clef.'),
    'manuscript-paper-small': ('Manuscript paper · Small', 'Seven staves, 3.5 mm between the lines, no clef.'),
    'grand-staff-paper': ('Grand staff paper · Medium', 'Three grand staves, treble and bass braced, 4 mm between the lines.'),
}
for k, (b, em) in NEW.items():
    C.setdefault(k, '<a class="sh" hidden data-held href="/printables/%s.html?from=print"><span class="pg"><img src="/printables/img/sheets/%s.jpg" alt="" loading="lazy" width="606" height="858"></span><span class="cap"><b>%s</b><span>One page · PDF</span><em>%s</em></span></a>' % (k, k, b, em))
w = C['weekly-practice-sheet']
C['weekly-practice-sheet'] = w.replace('<b>Weekly practice sheet</b>', '<b>This week’s practice</b>')
GROUPS = [
    ('practice', 'Practice', 'Practice', ['weekly-practice-sheet', 'one-key-a-day']),
    ('manuscript', 'Manuscript paper', 'Manuscript', ['staff-and-keyboard-paper', 'manuscript-paper-large', 'manuscript-paper-medium', 'manuscript-paper-small', 'grand-staff-paper']),
    ('reading', 'Reading music', 'Reading', ['staff-and-clefs', 'notes-rests-and-rhythm', 'time-signatures-chart', 'music-signs-and-symbols', 'music-signs-dynamics-touch-pedals', 'ornaments-chart']),
    ('scales', 'Scales, keys and chords', 'Scales &amp; keys', ['scale-fingering-chart', 'circle-of-fifths-to-colour', 'key-signatures-chart', 'related-keys-and-modes', 'scale-patterns', 'intervals-chart', 'notes-of-every-scale', 'chords-chart', 'inversions-and-figured-bass', 'kinds-of-chords', 'cadences-and-melody', 'non-chord-notes', 'chromatic-chords-and-transposition']),
    ('words', 'Words and history', 'Words &amp; history', ['italian-music-terms', 'italian-words-for-touch-and-mood', 'musical-form', 'musical-texture', 'kinds-of-pieces', 'periods-of-music', 'movements-and-styles', 'instruments-of-the-orchestra', 'instrument-ranges']),
    # 'Playing and listening' (piano-technique, aural-skills) left the shelf on her 19 Dec 2026 16:39 call
    ('exams', 'Exam planning', 'Exams', ['diploma-programme-planner-ameb', 'diploma-programme-planner-abrsm', 'diploma-programme-planner-trinity']),
]
used = [k for g in GROUPS for k in g[3]]
assert len(used) == len(set(used))
closed = sorted(k for k in C if k.startswith('technical-work-checklist-'))
assert len(closed) == 9, closed
rest = set(C) - set(used) - set(closed)
assert not rest, rest
for k in closed:
    assert ' hidden' in C[k]
def is_open(c): return not re.match(r'<a class="sh"[^>]*\shidden[\s>]', c)
out = ['\n<!-- Groups (her 11 Dec 20:38-20:44): a group and its button show only when it has an open card; with ?preview=1, all. -->\n']
nav = []
for gid, name, short, keys in GROUPS:
    op = any(is_open(C[k]) for k in keys)
    hid = '' if op else ' hidden'
    nav.append('<a href="#g-%s" data-grp-btn="%s"%s>%s</a>' % (gid, gid, hid, short))
    out.append('<section class="grp" id="g-%s" data-grp="%s"%s><h3 class="grh">%s</h3>\n<div class="shelf sheets">\n%s\n</div></section>\n'
               % (gid, gid, hid, name, '\n'.join('  ' + C[k] for k in keys)))
out.append('<!-- Not opened (her 11 Dec 21:40): the nine AMEB technical work checklists. Kept, out of every group, hidden even with ?preview=1. -->\n<div data-closed hidden>\n%s\n</div>' % '\n'.join('  ' + C[k] for k in closed))
navhtml = '<nav class="jump" aria-label="Single pages by group">%s</nav>' % ''.join(nav)
new = s[:s.index(START)] + navhtml + ''.join(out) + s[j:]
CSS = ('\n/* 11 Dec (her ask): the Single pages in groups, a row of jump buttons; on a phone one sliding row */\n'
       '.jump{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0}.jump a{display:inline-block;padding:7px 14px;border:1.5px solid var(--line);border-radius:999px;font-size:14px;font-weight:700;text-decoration:none;color:var(--navy);white-space:nowrap;background:#fff}'
       '.jump a:hover{border-color:var(--navy)}.grp{scroll-margin-top:12px}.grh{font-family:Inter,-apple-system,sans-serif;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--coral);margin:30px 0 0}'
       '.grp .shelf{margin-top:12px}'
       '@media(max-width:560px){.jump{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;scrollbar-width:none;margin-left:-20px;margin-right:-20px;padding:0 20px 4px}.jump::-webkit-scrollbar{display:none}.jump a{font-size:13.5px;padding:6px 12px}}\n')
assert new.count('</style>') == 1
new = new.replace('</style>', CSS + '</style>')
OLDPV = '<script>try{if(/[?&]preview=1/.test(location.search))document.querySelectorAll("[hidden]").forEach(function(e){e.removeAttribute("hidden")})}catch(e){}</script>'
NEWPV = ('<script>try{if(/[?&]preview=1/.test(location.search))document.querySelectorAll("[hidden]").forEach(function(e){if(!e.closest("[data-closed]"))e.removeAttribute("hidden")})}catch(e){}'
         'try{document.querySelectorAll("[data-grp]").forEach(function(g){var o=!!g.querySelector(".sh:not([hidden])");g.hidden=!o;var b=document.querySelector(\'[data-grp-btn="\'+g.getAttribute("data-grp")+\'"]\');if(b)b.hidden=!o})}catch(e){}</script>')
assert new.count(OLDPV) == 1
new = new.replace(OLDPV, NEWPV)
if MODE == 'preview':
    new = new.replace('<meta name="color-scheme" content="light only">', '<meta name="color-scheme" content="light only">\n<meta name="robots" content="noindex, nofollow"><!-- preview of the grouped Single pages shelf (her 11 Dec), not linked; apply.sh puts it on printables.html -->', 1)
    dst = os.path.join(ROOT, 'printables-groups-preview.html')
elif MODE == 'apply':
    dst = src
else:
    sys.exit('mode: preview or apply')
open(dst, 'w', encoding='utf-8').write(new)
print(dst, 'groups open:', [g[0] for g in GROUPS if any(is_open(C[k]) for k in g[3])], 'cards:', len(used), 'closed:', len(closed))
