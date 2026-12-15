#!/usr/bin/env python3
"""Build the HELD six-section sample of Learn S1: learn/s1-six-preview.html.

15 Dec 17:18 Director's note: the first six-section version (83793ea).
15 Dec 23:16 Director's note (her review): the new order, the same for every
chapter: picture, the idea, good to have first, listen and watch, drill (in
place of Try it), good to know + check in one closing block.

Content and facts come from learn/s1-fun-preview.html (READ only, never
written; its sources are _workspace/s1-fun/SOURCES.md). The dictionary lines
of "Good to have first" are the app's own dictionary
(_workspace/concept-book-kit/sc/terms31.json, defEn), read here word for word.
The drill is the one the chapter already has (learn/s1-preview.html and
s1-fun-preview.html: drills.html?drill=scales&tab=drill&level=3).

Usage: python3 _workspace/s1-six/make-s1-six.py ROOT
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from six_template import six_page

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
FUN = os.path.join(ROOT, 'learn/s1-fun-preview.html')
OUT = os.path.join(ROOT, 'learn/s1-six-preview.html')
TERMS = os.path.join(ROOT, '_workspace/concept-book-kit/sc/terms31.json')
fun = open(FUN, encoding='utf-8').read()
terms = {t['id']: t['defEn'][0].lower() + t['defEn'][1:] for t in json.load(open(TERMS, encoding='utf-8'))}


def cut(s, a, b):
    i = s.index(a); j = s.index(b, i)
    return s[i:j]


def need(sub):  # every fact line below must be on the fun page word for word
    assert sub in fun, 'not on s1-fun-preview.html: ' + sub[:60]
    return sub


DRILL = need('../drills.html?drill=scales&tab=drill&level=3')
chopin = cut(fun, '<p>Put your right hand on', '<p class="solved">')

ch = dict(
    id='S1', page='s1-six',
    title='Major scales: the same steps in every key | Piano Butler',
    description=need('Every major scale takes the same steps: tone, tone, semitone, tone, tone, tone, semitone. Listen, then build the scale.'),
    canonical='https://thepianobutler.com/learn/s1.html',
    kicker='Learn · Scales and keys · 1 · Major scales',
    byline='By Clara Sohyun Park',
    hook='Why did Chopin teach C major last?',
    # 1 picture: the staircase (an animated webp) with the Butler's one line
    # the picture carries its own Butler line; no caption under it, so the page says it once
    picture=dict(src='../books/pictures/S-major.webp', alt=need('A staircase of eight steps from C to C; the steps E to F and B to C are only half as high'), w=1000, h=606),
    say=('The Butler', '“' + need('every major scale takes the same steps').capitalize() + '.”'),
    # 2 the idea: the one definition
    idea='<p><b>Major scale</b> = <b>' + need('tone, tone, semitone, tone, tone, tone, semitone') + '</b>.</p>',
    # 3 good to have first: every term the chapter's text uses, with its own chapter
    prereqs=[('Octave', terms['octave'], 'p2.html', 'Middle C and the octave'),
             ('Semitone', terms['semitone'], 'p7.html', 'Tones and semitones'),
             ('Tone', terms['tone'], 'p7.html', 'Tones and semitones'),
             ('Sharp', terms['sharp'], 'p8.html', 'Sharps, flats and naturals'),
             ('Key signature', terms['key-signature'], 's3.html', 'Key signatures')],
    # 4 listen and watch
    dialogue=[('The Butler', 'b', need('“<b>A scale climbs from a home note, the key note,</b> to the next note with the same name, using every letter once, Clara.”')),
              ('Clara', 'c', need('“It sounds like a secret knock on a door.”')),
              ('The Butler', 'b', need('“And every major scale takes the same steps. Remember: <b>tone, tone, semitone, tone, tone, tone, semitone</b>.”'))],
    player_src='../books/read/index-preview.html?embed=1#S1', player_title='Read and listen: Major scales',
    player_hint='The Butler and Clara, a few minutes. Press play.',
    # 5 drill: the chapter's own drill, in place
    drill=dict(src=DRILL, title='Drill: major scales', lead=need('Ten quick questions. Right here, no new page.')),
    # 6 good to know + check
    answer=dict(summary='Why did Chopin teach C major last?',
                html='<p>' + need('His pupils started with <b>B major</b>, which has five.').replace('which has five', 'which has five black keys') + '</p>' + chopin.replace('<p>', '<p class="gap">', 1),
                src=need("From Chopin's own unfinished notes for a piano method (written about 1838-1845) and his pupil Karol Mikuli's account (1879).")),
    fact=dict(html=('<p><b>Start on G</b> and stay on white keys: ' + need('E up to F is a short step where the scale wants a long one, and F up to G is long where it wants the short one, at the very top. Move F one key right, to <b>F♯</b>, and both steps come right. That is why G major has one sharp.') + '</p>'
                    '<p>' + need('Written once at the start of every line, that F♯ is the key signature of G major.') + '</p>'),
              pic=dict(src='../books/pictures/S-keysig.webp', alt=need('A treble staff with an F sharp at the start: every F is F sharp, the whole piece long'), w=1000, h=516)),
    checks=[('Which two steps of C major are semitones?', '<p>' + need('E to F and B to C: no black key between them.') + '</p>'),
            ('Say the steps of every major scale.', '<p>Tone, tone, semitone, tone, tone, tone, semitone.</p>'),
            ('Start a major scale on G. Which note must change?', '<p><b>F</b> becomes <b>F♯</b>. That is why G major has one sharp.</p>')],
    print=[('Handbook page (PDF)', 'print/hb-s1.pdf', 'handbook'), ('Workbook page (PDF)', 'print/wb-s1.pdf', 'workbook')],
)
open(OUT, 'w', encoding='utf-8').write(six_page(ch))
print('wrote', OUT)
