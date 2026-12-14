#!/usr/bin/env python3
"""The top picture for every Learn chapter that has no moving picture at its page top (14 Dec 2026).
One scene each, the chapter's core idea, in the existing pictures' look (navy, coral, cream; Playfair italic captions),
with only the metaphors already in her Handbook / Read & listen lines (quoted in 'from'). 'reuse' = an existing moving
picture (books/pictures or the picture lesson's stage in books/read/pops) shows it already; 'make' = to be drawn.
Writes scenes.json and scenes.md next to this script."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = 'reuse'; M = 'make'
S = [
 # open chapters: their pages show the Read & listen player, no picture at the top
 ('P1', 'The keyboard', R, 'books/pictures/P-keys.webp', 'black keys in twos and threes; C just left of every two, round and round', '"Eighty-eight keys, but they repeat one small pattern."'),
 ('P2', 'Middle C and the octave', R, 'books/pictures/P-midc.webp', 'eight Cs light one by one; the middle one gets the little house', '"Middle C: your home base."'),
 ('P3', 'The staff and the clefs', R, 'books/pictures/P-clefs.webp', "the Queen's G clef curls round line 2, the King's F clef keeps line 4", '"Two clefs, two kingdoms, and Middle C on the border."'),
 ('P4', 'The staff and the keyboard', R, 'books/read/pops/LP-P4-0.webp', 'notes climb the grand staff and land on their keys, Middle C on its own line between', 'picture lesson, P4'),
 ('P5', 'Reading the notes', R, 'books/pictures/P-ladder.webp', 'line, space, line: each rung of the staff is the next white key', '"The staff is a ladder beside the keyboard."'),
 ('P6', 'Ledger lines', R, 'books/pictures/P-ledger.webp', 'the notes climb off the staff and a rung appears under each one', '"A magic ladder: it appears only as far as the note climbs."'),
 ('P7', 'Tones and semitones', R, 'books/pictures/P-semi.webp', 'E to F: the very next key, a semitone; two of them make a tone', '"The smallest step on the piano is a semitone."'),
 ('P8', 'Sharps, flats and naturals', R, 'books/pictures/P-guest.webp', 'a sharp shows its pass at the door and leaves at the bar line', '"A sharp in the music is a Guest on a visitor\'s pass."'),
 ('P9', 'Intervals', R, 'books/pictures/P-int.webp', 'C to G: count both ends, 1 2 3 4 5, a fifth', '"Count the notes, not the gaps."'),
 ('P10', 'Major, minor and perfect', M, None, 'C-E then C-E flat: the keys in between light up and are counted, three (major third, bright) and two (minor third, dark); the picture lesson stage LP-P10-0 has only 3 frames', '"Three keys between, a major third. Two keys between, a minor third." / Clara: "one sounds bright, and one sounds dark"'),
 ('T5', 'Pulse and tempo', R, 'books/pictures/R-pulse.webp', 'the heart beats, the dots follow it, beat one the strongest', '"That steady beat is a pulse, and beat one is the strongest."'),
 ('T1', 'Notes', R, 'books/pictures/R-notes.webp', 'a bar of four-four is four pizzas; each note fills its share', '"Think of each beat as a pizza."'),
 ('T2', 'Rests', R, 'books/pictures/R-rests.webp', 'the same share, left empty', '"A rest is the same share, left empty."'),
 ('T3', 'Dotted notes', R, 'books/pictures/R-dots.webp', 'the dot adds half the note again', '"A small dot after the note makes it longer."'),
 ('T4', 'Ties', R, 'books/pictures/R-ties.webp', 'two half-sandwiches joined into one sound', '"Two half-sandwiches are still one sandwich."'),
 ('T11', 'Triplets', R, 'books/pictures/R-trip.webp', 'the same pie cut in two, then in three', '"Same pie. Only the slices change."'),
 ('T12', 'Rhythm: off the beat', R, 'books/pictures/R-off.webp', 'the foot keeps the beat, the tune starts on the &', '"Keep the beat rock-steady and let the rhythm tease it."'),
 ('B1', 'Bar lines', R, 'books/pictures/R-bars.webp', 'beats fall into groups; beat one right after each bar line', '"Bar lines divide the music into bars."'),
 ('T6', 'Time signatures', R, 'books/pictures/R-tsig.webp', 'the ticket: carriages and seats, every seat booked', '"A time signature is two numbers, like a train ticket."'),
 ('T7', 'Compound time', R, 'books/pictures/R-comp.webp', 'the skipping rope: each beat a dotted crotchet with three quavers', '"Compound time is a skipping rope."'),
 ('T8', 'Irregular time', R, 'books/pictures/R-irr.webp', 'five is three and two; seven is two, two and three', '"Irregular time limps, but nicely."'),
 ('T9', 'Groups and beams', R, 'books/pictures/R-beams.webp', 'one beam for each beat', '"Beams show where each beat begins."'),
 ('T10', 'Upbeats (anacrusis)', R, 'books/pictures/R-up.webp', 'the passenger who hops on just before the train leaves', '"An upbeat is a passenger who hops on just before the train leaves."'),
 ('B2', 'Repeats', R, 'books/pictures/R-rep.webp', 'two dots facing back: go back and play again', '"Two dots facing back: go back and play again."'),
 ('B3', 'Road signs', R, 'books/pictures/R-road.webp', 'D.C. al Fine read like a map: back to the start, stop at Fine', '"Road signs send you back. Read them like a map."'),
 # locked chapters that show a still Handbook page at the top
 ('S5', 'Finding the key', R, 'books/read/pops/LE-S5-0.webp', 'last sharp, then the next key up; second-last flat: that is the key', 'Handbook p. 79 "Last sharp, then the next key up."'),
 ('H3', 'Chords in a key', R, 'books/read/pops/LC-H3-0.webp', 'a triad on every note of the scale, I to vii; I, IV and V light up', 'picture lesson, H3'),
 ('H7', 'Sus chords', R, 'books/read/pops/LC-H7-0.webp', 'neither major nor minor: the middle note leans, then slides back', 'picture lesson, H7 "it hangs in the air"'),
 ('H8', 'Added-note chords', R, 'books/read/pops/LC-H8-0.webp', 'a paint box of colours: one note added to the triad', 'picture lesson, H8'),
 ('H9', '9th, 11th and 13th chords', R, 'books/read/pops/LC-H9-0.webp', 'keep stacking thirds: 9th, 11th, 13th on the tower', 'picture lesson, H9 (the cake of H1 grown tall)'),
 ('H10', 'Slash chords', R, 'books/read/pops/LC-H10-0.webp', 'C / E: the cake is C, the plate is E', 'picture lesson, H10 "cake: C, plate: E"'),
 ('M1', 'Secondary dominants', M, None, 'in C, the D chord arrives with a black key, F sharp (coral, "guest"); it pushes up one key into G and the G chord lights; then G leads home to C', '"a sharp guest pushes up one key, into the next chord" (the guest of P8)'),
 ('M2', 'Borrowed chords', M, None, 'C, F, then F minor: its A flat (the guest from the minor twin) sighs down one key to G, and C comes home; the stage LC-M2-0 shows only the keys', '"its flat sighs down one key"'),
 ('M4', 'Choosing chords for a melody', R, 'books/read/pops/LC-M4-0.webp', 'the melody is the singer, the chords are the band: Twinkle with I, IV, V', 'picture lesson, M4'),
 ('M5', 'Left-hand accompaniment patterns', R, 'books/read/pops/LC-M5-0.webp', 'same chord, three shapes: block, broken, Alberti', 'picture lesson, M5'),
 ('F1', 'Motifs', R, 'books/read/pops/LS-F1-0.webp', 'short, short, short, long: a short idea that keeps coming back', 'picture lesson, F1 (Beethoven, Symphony No. 5)'),
 ('F5', 'Changing key (modulation)', R, 'books/read/pops/LS-F5-0.webp', 'the tune walks from the C major house to the G major house; F sharp keeps coming back', 'picture lesson, F5'),
 ('F7', 'Musical periods: Baroque to Modern', R, 'books/read/pops/LS-F7-0.webp', 'four periods on one timeline, each card with its marks', 'picture lesson, F7'),
 ('L4', 'Listening: major or minor, finished or not', R, 'books/read/pops/LS-L4-0.webp', 'V to I: finished; I to V: not yet', 'picture lesson, L4'),
 ('L7', 'Common piano mistakes and how to fix them', R, 'books/read/pops/LS-L7-0.webp', 'name the slip, then fix only that spot (the five slips and their fixes)', '"Remember: name the slip, then fix only that spot." (a list more than a picture: could be made later as one slip at a time)'),
 ('F8', "The piano's story", M, None, 'three keys pressed side by side: the harpsichord plucks (a quill catches the string), the clavichord pushes (the tangent stays on the string), the piano strikes (the hammer hits and falls back); soft and loud only on the piano', '"Episode one: pluck, push, strike." (Handbook p. 148)'),
]
json.dump([dict(zip(('k', 'title', 'do', 'picture', 'scene', 'from'), x)) for x in S], open(os.path.join(HERE, 'scenes.json'), 'w'), indent=1, ensure_ascii=False)
L = ['# A top picture for every chapter that has none (draft, 14 Dec 2026)', '',
     f'{len(S)} chapter pages have no moving picture at the top (25 open chapters show only the Read & listen player; 15 locked chapters show a still Handbook page; F8 preview). '
     f'For {sum(1 for x in S if x[2] == R)} of them a moving picture already exists that shows the core idea (books/pictures or the held picture lesson\'s stage); {sum(1 for x in S if x[2] == M)} need one made. '
     'Metaphors only from her own lines (quoted). Nothing here changes a page: putting a picture on an OPEN chapter (P, T, B) changes a public page, so that is her yes.', '',
     '| Ch | Title | Reuse / make | Picture | The scene | Her words it shows |', '|---|---|---|---|---|---|']
for k, t, d, p, sc, fr in S:
    L.append(f'| {k} | {t} | {d} | {p or "—"} | {sc} | {fr} |')
open(os.path.join(HERE, 'scenes.md'), 'w').write('\n'.join(L) + '\n')
print(len(S), sum(1 for x in S if x[2] == M), 'to make')
