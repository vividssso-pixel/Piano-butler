#!/usr/bin/env python3
"""Fixes from the fresh reviewer (review-qa-1221.md, 21 Dec): six blockers, three wording points. Exact-once."""
import os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def patch(path, pairs):
    p = os.path.join(HERE, path); s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        if s.count(a) != 1: sys.exit(f'{path}: expected once, found {s.count(a)}: {a[:70]!r}')
        s = s.replace(a, b, 1)
    open(p, 'w', encoding='utf-8').write(s); print('patched', path)
patch('cite.py', [
 ("'FT': (OWN + ' “Form and texture”', None),", "'FT': (OWN + ' “Form and texture”', None), 'FO': (OWN + ' “Form”', None),"),
 ("|KV[SQ]?|WH|SG|OR|KP|FT|RW|PE)'", "|KV[SQ]?|WH|SG|OR|KP|FT|FO|RW|PE)'"),
])
patch('model_page.py', [
 ("('½', 'There is a pause sign in bar 52. What do you do there?', 'Stay on the note a little longer, then go on.', 'SG; M6'),",
  "('½', 'In bar 52 there is a pause sign over a rest. What do you do there?', 'Wait in silence a little longer, then go on.', 'SG; M9'),"),
 ("'C major. There are no sharps or flats, and the last chord is C major.', 'M6; M9'),",
  "'C major. The key signature has no sharps or flats, and the piece ends on C.', 'M6; M9'),"),
 ("'At bar 8 it goes to G major: you see F♯. At bar 28 it goes to A minor: you see G♯.', 'M6; M9'),",
  "'At bar 8 it goes to G major: look for F♯. At bar 28 it goes to A minor: look for G♯ soon after.', 'M6; M9'),"),
 ("('5', 'Where does the coda start?', 'In bar 60. It is the ending of the whole piece.', 'M10; FT'),",
  "('5', 'Where does the coda start?', 'In bar 60. The coda ends the whole piece.', 'M10; FO'),"),
 ("'In bars 8 to 11, left hand: C G E G. A broken chord: low, high, middle, high.', 'M9; FT'),",
  "'In the left hand from bar 8: C G E G. A broken chord: low, high, middle, high.', 'M9; FT'),"),
 ("'Three symphonies. The last one is called the Jupiter Symphony.', 'KVS'),",
  "'Three symphonies. One of them is nicknamed the Jupiter Symphony.', 'KVS'),"),
 ("('7', 'Which composer did Mozart look up to?', 'Joseph Haydn. Mozart gave him six string quartets.', 'KVQ'),",
  "('7', 'Which composer did Mozart learn from?', 'Joseph Haydn. Mozart dedicated six string quartets to him.', 'KVQ'),"),
 ("'Last of three. First a fast Allegro in C major, then a slow Andante in G major, in 3/4.', 'KV; M10'),",
  "'Last of three. First a fast Allegro in C major, then an Andante, at a walking pace, in G major and 3/4.', 'KV; M10; WH'),"),
 ("'Fast, slow, fast. It brings the sonata home to C major.', 'KV; M10'),",
  "'Fast, then calmer, then lively again. It brings the sonata home to C major.', 'KV; M10'),"),
])
