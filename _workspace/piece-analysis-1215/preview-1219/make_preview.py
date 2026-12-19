#!/usr/bin/env python3
"""A PREVIEW of L'arabesque, a sample for her eye (her 19 Dec 2026: not everything free, a preview that makes you want to hear more). HELD.
Cut from the two built pages, so run burgmuller/page.py first. What is not free is LEFT OUT of the file (words, scene, practice), never only hidden.
The score and the sound of the whole piece stay, for "Listen" and the map.   python3 make_preview.py <site>"""
import json, os, re, subprocess, sys
SITE = sys.argv[1]; SL = 'burgmuller-arabesque-op100-2'; OUT = SL + '-preview'; A = f'{SITE}/analysis/'; HERE = os.path.dirname(os.path.abspath(__file__))
def load(f):
    s = open(A + f).read(); m = re.search(r'<script>var D=(.*?);</script>', s, re.S); return s, json.loads(m[1].replace('<\\/', '</')), m
def save(f, s, D, m, name):
    s = s[:m.start()] + '\0' + s[m.end():]; s = re.sub(r'<main>.*</main>', '\1', s, count=1, flags=re.S)
    s = s.replace('\1', BODY).replace('\0', '<script>var D=' + json.dumps(D, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/') + ';</script>')
    s = s.replace(f"p.page='{name}'", f"p.page='{f[:-5]}'").replace(f'/analysis/{name}.html', f'/analysis/{f}').replace('</style>', CSS + '</style>', 1)
    assert 'noindex, nofollow' in s; open(A + f, 'w').write(s); print(f, len(s))
CSS = '''.prev{display:inline-block;font:600 13px Inter,system-ui,sans-serif;color:var(--coral);border:1.5px solid var(--coral);border-radius:99px;padding:3px 11px;margin:0 0 4px}
.modes+.prev{margin-left:10px}
.next{list-style:none;margin:14px 0;padding:0;border-top:1px solid var(--line)}.next li{display:grid;grid-template-columns:34px 1fr;gap:4px 14px;align-items:center;padding:13px 0;border-bottom:1px solid var(--line)}.next b{font-size:17px}.next p{grid-column:2;margin:0;color:var(--soft);font-size:16px}.next .pn{font-size:17px}
.ask{font:700 25px/1.35 PF,Georgia,serif;margin:22px 0 4px}.door{background:#fff;border:2px solid var(--navy);border-radius:14px;padding:20px 22px;margin:26px 0}.door h2{margin:0 0 8px}.door ul{margin:8px 0 14px;padding-left:20px}.door li{margin:0 0 5px}.door .msg{margin:0;font-size:15px}
.lock{font:600 13px Inter,system-ui,sans-serif;color:#8b8db3;padding:0 5px;line-height:36px}'''
s, D, m = load(SL + '.html'); main = re.search(r'<main>(.*)</main>', s, re.S)[1]
pick = lambda a, b: main[main.index(a):main.index(b, main.index(a) + 1)]
# the scene stops after "But it sounds like a question!"
RO = HERE + '/../royal/arabesque/'; clip = json.load(open(RO + 'clips.json'))[1]; n = 7; assert clip['lines'][n - 1]['text'].endswith('like a question!')
end = clip['lines'][n - 1]['t1'] + .3; mp = f'media/{SL}/royal/2-preview.mp3'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', RO + '2-do-not-leave-it-there.mp3', '-t', f'{end:.3f}', '-af', f'afade=t=out:st={end - .08:.3f}:d=0.08', '-b:a', '56k', A + mp], check=True)
D['royal'] = [D['royal'][1]]; r = D['royal'][0]; r['lines'] = r['lines'][:n]; r['notes'] = [x for x in r['notes'] if x[0] < end]; r['strip'] = ['c-royal2a']; del D['joins']['c-royal2b']
cast = re.search(r'<div class="cast".*?</div></div>', main, re.S)[0]
box = re.search(r'<div class="ry" data-r="1">.*?</ol></div>', main, re.S)[0].replace('data-r="1"', 'data-r="0"')
box = re.sub(r'src="[^"]+"', f'src="{mp}"', box); box = re.sub(r'Listen \(\d+ s\)', f'Listen ({end:.0f} s)', box); li = re.findall(r'<li .*?</li>', box, re.S); box = box.replace(''.join(li), ''.join(li[:n]))
top = pick('<p class="kick">', '<p class="mapt">').replace('<p class="kick">Piece analysis</p>', '<p class="prev">Preview</p>')
know = re.findall(r'<div class="know"><h4>.*?</details></div>', main, re.S); know = [re.sub(r'<h4>\d\. ', '<h4>', know[i]) for i in (0, 2)]
p1 = pick('<section class="piece" id="piece1"', '<section class="piece" id="piece2"').replace('<a href="#rhythm">↑ Rhythm: how to count it</a> · ', '').replace(f'{SL}-practice.html#1', f'{OUT}-practice.html#1')
p1 = p1.replace('Practise this →</a></p>', 'Practise this piece: slowly, one hand, with a beat you can see →</a></p>')
band = lambda t, k='', i='': f'<h2 class="band {k}" id="{i}"><span>{t}</span></h2>'
NEXT = [(2, 'A', 'The answer, in a brighter key', 'The runs stop, and it suddenly sounds brighter. What changed?'), (3, 'B', 'The left hand runs', 'The hands swap jobs. So who has the tune now?'),
 (4, 'B', 'A reach, then slower', 'The question in the scene above. How does the music ask it?'), (5, 'A2', 'The runs come home', 'Here is the answer. You have played these bars before. Where?'),
 (6, 'A2', 'A gentle answer', 'It starts like piece 2, but it does not end like piece 2.'), (7, 'C', 'Higher than ever', 'The highest note of all. How does your hand get there in time?'), (8, 'C', 'Both hands together', 'One thing happens here for the first time.')]
for k, _, t, _ in NEXT: assert D['titles'][k - 1] == t
nxt = '<ol class="next">' + ''.join(f'<li id="piece{k}"><span class="pn {c}">{k}</span><b>{t}</b><p>{q}</p></li>' for k, c, t, q in NEXT) + '</ol>'
door = '''<section class="door" id="full"><h2>The full L’arabesque</h2><p>All eight pieces, explained like piece 1. The end of this scene, and one more. Practice for every piece: slowly, one hand at a time, with a beat you can see.</p>
<p><b>It is not open yet.</b> Would you use it?</p><div class="row"><button class="btn" id="want">Yes, I want the full version</button><a class="btn ghost" href="beethoven-fur-elise.html">A whole piece, free: Für Elise →</a></div><p class="msg" id="wantm" aria-live="polite"></p></section>
<script>document.getElementById('want').addEventListener('click',function(){if(this.disabled)return;this.disabled=true;document.getElementById('wantm').textContent='Thank you! That helps us decide.';pbEv('arab_preview_want')})</script>'''
tail = re.search(r'<details class="know"><summary>About the score.*', main, re.S)[0]
main2 = f'''{top}<p class="mapt">This is the whole piece. Tap a letter or a number: that part plays here, with its score in a small window.</p>
{band('Piece 1 of 8, complete')}<p>Tap a bar on the score to play from there. Tap a word with dots under it to see what it means.</p><div class="tempo"></div>{p1}
{band('A scene from the middle', 'co')}<p>Bars 18 and 19. The music gets softer, then slower. The King does not like it.</p>{cast}{box}
<p class="ask">The music has asked a question. What does bar 20 say?</p>
{band('Still to come')}{nxt}{door}<div id="whole" hidden><button id="playWhole"></button></div>
{band('Who wrote it')}{''.join(know)}'''
used = set(re.findall(r'data-t="(\w+)"', main2)); cards = ''.join(c for c in re.findall(r'<div class="card" id="t-\w+">.*?</div>', main, re.S) if re.search(r't-(\w+)', c)[1] in used)
assert cards.count('id="t-') == len(used); D['joins'] = {k: v for k, v in D['joins'].items() if k == 'c-royal2a' or k[2:] in used}
BODY = '<main>' + main2 + f'<details class="know" id="words"><summary>Every word on this page</summary><div class="cards">{cards}</div></details>' + tail + '</main>'
D['page'] = OUT; save(OUT + '.html', s, D, m, SL)
for gone in ('Then answer it', 'I missed my chair', 'The hands have swapped jobs', 'Move your whole arm'): assert gone not in open(A + OUT + '.html').read(), gone
# practice: piece 1 only
s, D, m = load(SL + '-practice.html'); main = re.search(r'<main>(.*)</main>', s, re.S)[1]; bars = D['show'][0]
D['phrases'] = D['phrases'][:1]; D['notes'] = [x for x in D['notes'] if x[0] in bars]; D['lines'] = D['lines'][:1]; D['joins'] = {}; D['page'] = OUT
tabs = re.search(r'<div class="ptabs">(.*?)</div><div class="fw"', main, re.S)
main = main.replace(tabs[1], '<div class="tabrow"><b class="tl A">A</b><button class="btn ghost ptab">1</button>' + ''.join(f'<span class="lock">{k}</span>' for k in range(2, 9)) + '</div>')
main = re.sub(r'<p class="sub">.*?</p>', '<p class="sub">Piece 1 of eight, with everything: slowly or at speed, one hand or both.</p>', main, count=1, flags=re.S).replace('<p class="kick">Practice</p>', '<p class="prev">Preview</p>').replace('Tap a number: it plays here.', 'Pieces 2 to 8 are in the full version.').replace(SL + '.html', OUT + '.html')
main = main.replace('Bars 18 and 19 slow down, as the score asks, and the beat slows with them.', '')
BODY = '<main>' + main + '</main>'; save(OUT + '-practice.html', s, D, m, SL + '-practice')
