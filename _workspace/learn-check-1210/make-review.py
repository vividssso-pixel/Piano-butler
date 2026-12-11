# Review page for Learn Part IV chapters E1-E8 (Library, nightly rooms run 10 Dec 2026). Same tool as the 4 Dec deck review.
import re, html, base64, io, sys
from PIL import Image
U = sys.argv[1]; e = html.escape
exec(open('learn-dialog-part4-1204.py').read())
names = {'E1':'Loud and soft','E2':'Crescendo and accents','E3':'Touch: smooth, short, strong','E4':'Slurs and phrases','E5':'Speed words','E6':'Slowing down and speeding up','E7':'Mood words','E8':'The pedals'}
level = {'E1':'Beginner','E2':'Beginner','E3':'Prelim','E4':'Prelim','E5':'Grade 1','E6':'Grade 1','E7':'Prelim','E8':'Grade 2'}
pages = {'E1':('59','57'),'E2':('60','58'),'E3':('61','59-60'),'E4':('62-63','61'),'E5':('64','62'),'E6':('65-66','63'),'E7':('67','64'),'E8':('68-69','65-66')}
drill = {'E1':'dynamics 1 · pp p mf f: what does it mean?','E2':'dynamics 3 · Hairpins and words','E3':'dynamics 4 · Legato or staccato?','E4':'dynamics 5 · Tie or slur?','E5':'terms 1 · Speed words: what they mean','E6':'terms 3 · Changing speed','E7':'terms 6 · Touch and character','E8':'hb-pedals 0 · The Pedals'}
changed = {'E3':'Tonight: the Butler\'s first turn made two sentences; the doorbell joke given back to Clara (it is hers in the audio).',
 'E5':'Tonight: Clara asks "Which one can I walk to?" (her audio joke); the list now says "Six of the nine"; the Butler adds the chapter\'s trap: Andante is not slow.',
 'E8':'Tonight: headline "What the two main pedals do" (was "three"; the chapter leaves the middle pedal for later); the Butler\'s first turn made two sentences.'}
notes = {'E1':'Open inbox item: mezzo-forte "half loud" (Handbook p. 59) vs "quite loud" (Level book). Your word?',
 'E2':'Open inbox item: the room says "accents" but no > sign is drawn at Beginner; Workbook p. 58 staff small.',
 'E3':'Open inbox items: Workbook p. 59 asks mezzo-staccato and staccatissimo (Handbook p. 61 shows them); drill level 10 slur example on one pitch.',
 'E6':'Drill note: terms 3 also asks <i>riten.</i> (ritenuto), which Handbook pp. 65-66 and this chapter\'s audio do not teach. On the board for the Dollhouse.',
 'E7':'Open inbox item: Workbook p. 64 Q4 needs a partner.',
 'E8':'Open inbox item: Handbook p. 69 "Changing the pedal" diagram draws the pedal line above with hooks down (real scores: under the notes). Books window.'}
def img(name):
    im = Image.open(f'{U}/learn-check-1210/png/{name}.png').convert('RGB'); im.thumbnail((620, 900))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=72); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
import os
rows = '<section class="part" id="part-iv"><h2><span class="suit red">&#9835;</span> Part IV · Expression <small>8 cards</small></h2>'
for n, k in enumerate(['E%d' % i for i in range(1, 9)], 1):
    lines = ''.join(f'<p class="{"b" if w == "The Butler" else "c"}"><span>{w}</span>{re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", e(t))}</p>' for w, t in DIALOG_4[k])
    pics = ''.join(f'<img src="{img(f)}" alt="{f}">' for f in sorted(x[:-4] for x in os.listdir(f'{U}/learn-check-1210/png') if x.startswith(('hb-' + k.lower() + '-', 'wb-' + k.lower() + '-'))))
    info = f'<p class="meta">{level[k]} · Handbook p. {pages[k][0]} · Workbook p. {pages[k][1]} · Check it: {e(drill[k])}</p>'
    if k in changed: info += f'<p class="meta chgd">{e(changed[k])}</p>'
    if k in notes: info += f'<p class="meta">{notes[k]}</p>'
    rows += (f'<article class="ch" data-k="{k}" data-name="{e(names[k])}" data-part="IV" data-num="{n}">'
             f'<div class="mini red" aria-hidden="true"><span class="ix"><b>{n}</b><i>&#9835;</i></span><span class="big">{n}</span></div>'
             f'<div class="body"><div class="kick">Part IV · {n} · {e(names[k])}</div><h3>{e(HEAD_LINES_4[k])}</h3><div class="dlg">{lines}</div>{info}'
             f'<details><summary>The print pages (Read it · Write it)</summary><div class="pics">{pics}</div></details>'
             f'<div class="act"><button type="button" class="ok" id="ok-{k}" aria-pressed="false">Good</button><button type="button" class="chg" id="chg-{k}" aria-pressed="false">Change</button></div>'
             f'<textarea id="note-{k}" hidden rows="2" placeholder="What should change? Korean is fine."></textarea></div></article>')
rows += '</section>'
t = open('learn-review-tpl-1204.html').read()
t = t.replace('<title>Learn Deck Review</title>', '<title>Learn Part IV: E1-E8 for your check</title>')
t = t.replace('</style>', '.meta{margin:10px 0 0;font-size:14px;color:var(--soft);max-width:66ch}.meta.chgd{color:var(--fg)}details{margin-top:10px;font-size:14px}summary{cursor:pointer;color:var(--soft);font-weight:600}.pics{display:flex;gap:10px;overflow-x:auto;padding:10px 0}.pics img{height:420px;width:auto;border:1px solid var(--line);border-radius:6px;background:#fff}@media(max-width:520px){.pics img{height:300px}}</style>', 1)
a = t.index('<h1>'); b = t.index('<div class="bar">')
head = ('<h1>Part IV, chapters 1-8, for your check</h1>'
 '<p class="intro">Eight locked Learn cards, Loud and soft to The pedals: each headline and key dialogue, the Handbook and Workbook pages that will print from it, and its ten-question drill. Mark each Good or Change, then copy your notes into the Director room. Nothing here is public.</p>'
 '<div class="status"><div><h4>Checked tonight</h4><ul><li>A fresh reviewer read every line against the chapter\'s audio and Handbook pp. 59-69: 49 statements, 0 wrong; 5 wording points fixed (E3, E5, E8)</li><li>Print PDFs cut: 16 files, A4, fonts embedded, each page looked at</li><li>All 8 drills open at the right level, phone and desktop, no errors</li></ul></div>'
 '<div><h4>Waiting for you</h4><ul><li>These 8 headlines and dialogues</li><li>Which ones open, and when (board: 20 Dec, 27 Dec, 31 Dec)</li></ul></div>'
 '<div><h4>After your Good</h4><ul><li>Each card is built by the Learn generator (one switch per chapter), held, then opened on your yes</li></ul></div></div>')
t = t[:a] + head + t[b:]
t = t.replace("'pb_learn_review_v1'", "'pb_learn_review_e_v1'").replace("'Learn deck review\\n'", "'Learn Part IV review (E1-E8)\\n'")
t = t.replace('Not checked <b>25</b>', 'Not checked <b>8</b>').replace('{{NAV}}', '').replace('{{ROWS}}', rows)
open('review-e1-e8.html', 'w').write(t); print(len(t))
