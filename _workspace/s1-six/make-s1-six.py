#!/usr/bin/env python3
"""Build the HELD six-section sample of Learn S1: learn/s1-six-preview.html.

Director's note 15 Dec 17:18 (her 17:12-17:18 on learn/s1-fun-preview.html:
'True or not?' out; less busy; show a real page before anything is applied).
Content and facts come from learn/s1-fun-preview.html (READ only, never
written; its sources are _workspace/s1-fun/SOURCES.md). The keyboard script is
cut from that page unchanged, minus the Scale finder button and the
'True or not?' cards, which are not on this page.

Usage: python3 _workspace/s1-six/make-s1-six.py ROOT
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from six_template import six_page

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
FUN = os.path.join(ROOT, 'learn/s1-fun-preview.html')
OUT = os.path.join(ROOT, 'learn/s1-six-preview.html')
fun = open(FUN, encoding='utf-8').read()


def cut(s, a, b):
    i = s.index(a); j = s.index(b, i)
    return s[i:j]


def need(sub):  # every fact line below must be on the fun page word for word
    assert sub in fun, 'not on s1-fun-preview.html: ' + sub[:60]
    return sub


# the keyboard (C4-G5, the site's piano samples; nothing fetched before a press)
kb_js = cut(fun, '<script>\n(function(){\n/* the little keyboard', '</script></body>') + '</script>'
i = kb_js.index("var sf=document.getElementById('sfo');"); j = kb_js.index('\n})();', i)
kb_js = kb_js[:i] + kb_js[j + 1:]  # drop the Scale finder button and the True or not? cards
assert 'tcard' not in kb_js and 'sfo' not in kb_js and kb_js.count("})();") == 1

kb_css = cut(fun, '.kb{position:relative', '.btns{')
kb_css += '@media(max-width:520px){.kb{height:130px}.kb .w{font-size:11px}.kb .bk{font-size:9px}}'

try_html = (
    '<p><b>At the keys.</b> Play on your piano, or tap the keys here. First C to C, white keys only. '
    'Then start on G and stay on white keys: <b>one note sounds wrong</b>. Which one?</p>'
    '<div class="kb" id="kb" aria-label="Keyboard, C to G; tap a key to hear it"></div>'
    '<div class="btns" id="try1"><button type="button" class="a" data-play="c">▶ C to C</button>'
    '<button type="button" data-play="gw">▶ G to G, white keys only</button>'
    '<button type="button" data-play="gs">▶ G to G with F♯</button></div>'
    '<details class="reveal" id="rv1"><summary>Which note sounded wrong?</summary>'
    '<p>' + need('<b>F.</b> E up to F is a short step where the scale wants a long one, and F up to G is long where it wants the short one, at the very top. Move F one key right, to <b>F♯</b>, and both steps come right. That is why G major has one sharp.') + '</p></details>')
# the fun page's buttons sit inside #try1; here #try1 holds them too, so its script finds them

chopin = cut(fun, '<p>Put your right hand on', '<p class="solved">')

ch = dict(
    id='S1', page='s1-six',
    title='Major scales: the same steps in every key | Piano Butler',
    description=need('Every major scale takes the same steps: tone, tone, semitone, tone, tone, tone, semitone. Listen, then build the scale.'),
    canonical='https://thepianobutler.com/learn/s1.html',
    kicker='Learn · Scales and keys · 1 · Major scales',
    byline='By Clara Sohyun Park',
    hook='Why did Chopin teach C major last?',
    idea=('<p><b>Major scale</b>: ' + need('from a home note, the key note,</b> to the next note with the same name, using every letter once').replace('</b>', '') +
          ', always in the same steps: <b>' + need('tone, tone, semitone, tone, tone, tone, semitone') + '</b>.</p>'
          '<p class="gap"><b>Semitone</b>: ' + need('the very next key, black or white.') + ' <b>Tone</b>: ' + need('two semitones').replace('two semitones', 'two semitones (skip one key).') + '</p>'),
    idea_pic=dict(src='../books/pictures/P-semi.webp', alt=need('A keyboard: a tone skips one key; a semitone is the very next key'), w=1000, h=516,
                  cap=need('In C major the short steps are E to F and B to C: no black key between them.')),
    motion=dict(src='../books/pictures/S-major.webp', alt=need('A staircase of eight steps from C to C; the steps E to F and B to C are only half as high'), w=1000, h=606,
                cap=need('Every major scale is the same staircase: two of its steps are only half as high.')),
    dialogue=[('The Butler', 'b', need('“<b>A scale climbs from a home note, the key note,</b> to the next note with the same name, using every letter once, Clara.”')),
              ('Clara', 'c', need('“It sounds like a secret knock on a door.”')),
              ('The Butler', 'b', need('“And every major scale takes the same steps. Remember: <b>tone, tone, semitone, tone, tone, tone, semitone</b>.”'))],
    player_src='../books/read/index-preview.html?embed=1#S1', player_title='Read and listen: Major scales',
    player_hint='The Butler and Clara, a few minutes. Press play.',
    try_html=try_html, try_js=kb_js, extra_css=kb_css,
    gtk=dict(title='The key signature',
             html=('<p>' + need('Written once at the start of every line, that F♯ is the key signature of G major.') + ' Every F is F♯, the whole piece long.</p>'
                   '<figure class="pic"><img src="../books/pictures/S-keysig.webp" alt="' + need('A treble staff with an F sharp at the start: every F is F sharp, the whole piece long') +
                   '" width="1000" height="516" loading="lazy"></figure>'),
             src=''),
    checks=[('Which two steps of C major are semitones?', '<p>E to F and B to C: no black key between them.</p>'),
            ('Say the steps of every major scale.', '<p>Tone, tone, semitone, tone, tone, tone, semitone.</p>'),
            ('Back to the question: why did Chopin teach C major last?',
             '<p>' + need('His pupils started with <b>B major</b>, which has five.').replace('which has five', 'which has five black keys') + '</p>' + chopin.replace('<p>', '<p class="gap">', 1) +
             '<p class="src">' + need("From Chopin's own unfinished notes for a piano method (written about 1838-1845) and his pupil Karol Mikuli's account (1879).") + '</p>')],
    print=[('Handbook page (PDF)', 'print/hb-s1.pdf', 'handbook'), ('Workbook page (PDF)', 'print/wb-s1.pdf', 'workbook')],
)
open(OUT, 'w', encoding='utf-8').write(six_page(ch))
print('wrote', OUT)
