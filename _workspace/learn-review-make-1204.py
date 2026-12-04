import json, html, re
src = open('/tmp/claude-0/gen/gen.py').read()
m = re.search(r"^HEAD_LINES = \{.*?\n(?=QUIP)", src, re.S | re.M); exec(m.group(0))
exec(open('/tmp/claude-0/gen/dialog.py').read())
names={'P1':'The keyboard','P2':'Middle C and the octave','P3':'The staff and the clefs','P4':'The staff and the keyboard','P5':'Reading the notes','P6':'Ledger lines','P7':'Tones and semitones','P8':'Sharps, flats and naturals','P9':'Intervals','P10':'Major, minor and perfect','T5':'Pulse and tempo','T1':'Notes','T2':'Rests','T3':'Dotted notes','T4':'Ties','T11':'Triplets','T12':'Rhythm: off the beat','B1':'Bar lines','T6':'Time signatures','T7':'Compound time','T8':'Irregular time','T9':'Groups and beams','T10':'Upbeats (anacrusis)','B2':'Repeats','B3':'Road signs'}
parts=[('I','Pitch','♯','navy',['P1','P2','P3','P4','P5','P6','P7','P8','P9','P10']),('II','Rhythm','♩','red',['T5','T1','T2','T3','T4','T11','T12']),('III','Bars and time','♫','navy',['B1','T6','T7','T8','T9','T10','B2','B3'])]
e = html.escape
rows = ''; nav = ''
for roman, pname, suit, ink, ks in parts:
    pid = 'part-' + roman.lower()
    nav += f'<a href="#{pid}">Part {roman} · {e(pname)}</a>'
    rows += f'<section class="part" id="{pid}"><h2><span class="suit {ink}">{suit}</span> Part {roman} · {e(pname)} <small>{len(ks)} cards</small></h2>'
    for n, k in enumerate(ks, 1):
        lines = ''.join(f'<p class="{"b" if w == "The Butler" else "c"}"><span>{w}</span>{re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e(t))}</p>' for w, t in DIALOG[k])
        rows += (f'<article class="ch" data-k="{k}" data-name="{e(names[k])}" data-part="{roman}" data-num="{n}">'
                 f'<div class="mini {ink}" aria-hidden="true"><span class="ix"><b>{n}</b><i>{suit}</i></span><span class="big">{n}</span></div>'
                 f'<div class="body"><div class="kick">Part {roman} · {n} · {e(names[k])}</div><h3>{e(HEAD_LINES.get(k, names[k]))}</h3><div class="dlg">{lines}</div>'
                 f'<div class="act"><button type="button" class="ok" id="ok-{k}" aria-pressed="false">Good</button><button type="button" class="chg" id="chg-{k}" aria-pressed="false">Change</button>'
                 f'<a class="open" href="https://thepianobutler.com/learn-preview/{k.lower()}.html" target="_blank" rel="noopener">Open the page</a></div>'
                 f'<textarea id="note-{k}" hidden rows="2" placeholder="What should change? Korean is fine."></textarea></div></article>')
    rows += '</section>'
page = open('/tmp/claude-0/gen/review_tpl.html').read().replace('{{ROWS}}', rows).replace('{{NAV}}', nav)
open('/tmp/claude-0/-home-claude/52a2d1ee-1a91-5ee7-bfb7-a2b3df8fcebc/scratchpad/learn-review.html', 'w').write(page); print(len(page))
