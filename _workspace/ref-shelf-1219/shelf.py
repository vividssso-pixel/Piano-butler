#!/usr/bin/env python3
"""python3 shelf.py <site folder>   Single pages on printables.html: the reference sheets in the shelf's six groups and order (Director's note 19 Dec 17:34).
Only moves whole cards, headings and jump buttons: no card changes, no hidden card is shown, none is hidden. Checked first; on any surprise nothing is written."""
import sys, re, pathlib
F = pathlib.Path(sys.argv[1]) / 'printables.html'; s0 = F.read_bytes().decode('utf-8')
G = [('reading', 'Reading music', 'Reading', 'staff-and-clefs notes-rests-and-rhythm time-signatures-chart music-signs-and-symbols music-signs-dynamics-touch-pedals ornaments-chart'),
     ('words', 'Words', 'Words', 'italian-music-terms italian-words-for-touch-and-mood'),
     ('scales', 'Keys and scales', 'Keys &amp; scales', 'key-signatures-chart scale-patterns notes-of-every-scale intervals-chart scale-fingering-chart circle-of-fifths-to-colour'),
     ('harmony', 'Harmony', 'Harmony', 'chords-chart inversions-and-figured-bass kinds-of-chords chromatic-chords cadences-and-non-chord-notes related-keys-and-modes'),
     ('form', 'Form and history', 'Form &amp; history', 'musical-form musical-texture kinds-of-pieces periods-of-music movements-and-styles'),
     ('instruments', 'Instruments', 'Instruments', 'instruments-of-the-orchestra')]
stop = lambda m: sys.exit('STOP, nothing written: ' + m)
CARD = re.compile(r'  <a class="sh"[^\n]*</a>\n'); page = lambda c: re.search(r'href="/printables/([\w-]+)\.html', c)[1]; shown = lambda c: ' hidden data-held' not in c
i, j = s0.find('<section class="grp" id="g-reading"'), s0.find('<section class="grp" id="g-exams"')
if not 0 < i < j: stop('the groups were not found')
cards = CARD.findall(s0[i:j]); by = {page(c): c for c in cards}; want = [p for g in G for p in g[3].split()]
if len(cards) != len(by) or set(by) != set(want): stop('the cards are not as expected: ' + ' '.join(sorted(set(by) ^ set(want))))
hid = lambda g: '' if any(shown(by[p]) for p in g[3].split()) else ' hidden'
new = ''.join(f'<section class="grp" id="g-{g[0]}" data-grp="{g[0]}"{hid(g)}><h3 class="grh">{g[1]}</h3>\n<div class="shelf sheets">\n' + ''.join(by[p] for p in g[3].split()) + '</div></section>\n' for g in G)
opener = re.search(r'</h3>\n([^\n]*)\n', s0[i:j])[1]
if opener != '<div class="shelf sheets">': stop('a group does not start as expected: ' + opener)
nav = re.compile(r'(<a href="#g-manuscript" data-grp-btn="manuscript">[^<]*</a>)(.*?)(<a href="#g-exams")')
if len(nav.findall(s0)) != 1: stop('the jump buttons were not found')
s = s0[:i] + new + s0[j:]
s = nav.sub(lambda m: m[1] + ''.join(f'<a href="#g-{g[0]}" data-grp-btn="{g[0]}"{hid(g)}>{g[2]}</a>' for g in G) + m[3], s)
if sorted(CARD.findall(s)) != sorted(CARD.findall(s0)): stop('a card would change')
if s == s0: print('shelf: already in order')
else: F.write_bytes(s.encode('utf-8')); print('changed printables.html')
