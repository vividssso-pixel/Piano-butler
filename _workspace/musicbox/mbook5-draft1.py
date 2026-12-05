# Music Box 5, first draft (5 Dec, her "yes" to: triplets and demisemiquavers, then Chopin and Für Elise).
# PLAN.md: inversions and Walking bass -> right-hand fills -> Secondary dominants, in normal notation.
# Notes come from the open scores through ly2ev.py (LilyPond reads the score and logs every printed note with its spelling and length)
# and ev2tok.py (turns those notes into Music Box boxes). Nothing is typed in by hand except the book's own arrangements.
# Written so far: the two Chopin preludes that close the book. ids mi0 (front), mi1.., card later.
import json, copy, os
from pypdf import PdfReader
import ev2tok as V
SCR = 'scores/' if os.path.isdir('scores') else '../lyrun/'   # the scores read with ly2ev.py (JSON), and the three .ly files made for this book
base = json.load(open('mh1.json'))
def B(r, lp='', ch='', f='', pick=0):
    d = {'r': r, 'w': ''}
    for k, v in (('ch', ch), ('lp', lp), ('f', f), ('pick', pick)):
        if v: d[k] = v
    return d
S5 = []
TICKS = ['Left hand alone', 'Right hand alone', 'Hands together', 'Three times through']
STEPS = ['<b>Clap the rhythm</b> of the right hand, line by line, counting out loud.', '<b>Left hand alone</b>, slowly, until it runs by itself.', '<b>Right hand alone</b>; pencil in fingers where none are printed.',
         '<b>Hands together</b>, two bars at a time, so slowly that you never have to stop.', 'All the way through. Then once more, listening only to the left hand.']
def song(title, today, job, hands, how, ready, lines, beats, ways, composer, src, note='', **g):
    S5.append(dict(title=title, today=today, job=job, hands=hands, how=how, ready=ready, lines=lines, beats=beats, ways=ways, composer=composer, src=src, note=note, g=g))
def score(js, L, P, bs, meter, rh='rh', lh='lh', lconv='lh'):
    """Both hands of a score as bars of B(); the pick-up bar padded to a full bar and marked."""
    ev = json.load(open(SCR + js)); V.warn.clear()
    R = V.bars(ev, rh, L, P, bs, 'rh'); Lh = V.bars(ev, lh, L, P, bs, lconv)
    assert not V.warn, V.warn
    out = []
    for k, (r, l) in enumerate(zip(R, Lh)):
        if P and k == 0:
            n = int(round(P / bs)); pad = ' '.join(['r'] * (meter - n))
            out.append(B(pad + ' ' + r, pad + ' ' + l, pick=n))
        else: out.append(B(r, l))
    for b in out:   # a bar of silence: one whole-bar rest
        for k in ('r', 'lp'):
            t = b.get(k, '').split()
            if t and not b.get('pick') and all(x == 'r' for x in t): b[k] = ' '.join(['r'] + ['-'] * (len(t) - 1))
    return out
def pairs(bs, first=3):
    return [bs[:first]] + [bs[i:i + 2] for i in range(first, len(bs), 2)]

# ---------------------------------------------------------------- UNIT 1 · INVERSIONS AND A WALKING BASS
# Joplin, The Entertainer (Mutopia JoplinS/entertainer, from the 1902 edition): the introduction and the first two strains with their
# repeats, and the first strain again, as printed (54 bars); read with the repeats played, then folded back into first and second time bars
en = score('entu.json', 2, 0, .25, 8, 'up', 'down')
en[4]['rs'] = 1; en[19].update(v=1, re=1); en[35]['v'] = 2; en[36]['rs'] = 1; en[51].update(v=1, re=1); en[67]['v'] = 2
en = en[:20] + [en[35]] + en[36:52] + [en[67]] + en[68:84]
song('The Entertainer', 'Inversions',
 'Scott Joplin’s rag of 1902, the first half of it as he wrote it: a four-bar introduction, the tune you know, a second tune, and the first one again. The left hand is a <b>stride</b>: a low note, then a chord in the middle, again and again. Look at its chords: <b>E G C</b> and <b>G C E</b> are both C major, with a different note at the bottom. Those are <b>inversions</b>.',
 ('Low note, chord, low note, chord: the hand jumps on every beat. Look at the chord before you jump, not at the low note; the low note is easy to find, the chord is not.',
  'Much of the tune is in octaves, thumb and 5th finger, with a middle note in between. Keep the hand shaped like the octave and let the arm carry it; play the quick notes from the fingertips.'),
 'A bar of <b>two crotchet beats</b>, <b>2 4</b>, and a box is a <b>semiquaver</b>, eight boxes a bar. Many notes are tied across the middle of the bar: that is the ragtime “kick”, a note that comes a little early. Play it with the dots: the dotted double bar lines mean repeat, and the second time play the bar marked 2.',
 'the left hand can stride through a whole strain without looking down, and the right hand’s ties kick against it.',
 pairs(en, 2), 8, ['Play only the left hand and name every chord: C, F, G7. Which shape of C does Joplin use most?', 'Play the first tune with the left hand in plain crotchet chords. What is lost?'],
 'Scott Joplin, 1902', 'Mutopia Project (Joplin, The Entertainer, from the 1902 edition): introduction and the first two strains with repeats, then the first strain again; read from the score with LilyPond',
 note='Joplin marks the repeat of the second tune an octave higher (“Repeat 8va”); play it as written first. His last two strains are for later.',
 unit='s', key=0, split=3, plast=2, time=[2, 4], beam=4, counts=['1', '', '&', '', '2', '', '&', ''], kpair=.72, tline=1)

# Bach, Air from the Orchestral Suite No. 3, BWV 1068 (Mutopia BachJS/BWV1068/bach-air, after the Bach-Gesellschaft): Bach's own top line
# (first violins) and bass line (continuo), complete, 19 bars, with the score's repeats; the inner string parts are left out
ba = score('bachair.json', 4, 0, .25, 16, 'up', 'down')
ba[5].update(v=1, re=1); ba[6]['v'] = 2; ba[7]['rs'] = 1; ba[18]['re'] = 1
song('Air', 'Walking bass',
 'Bach’s Air, often called the “Air on the G string”, played the way Bach built it: his tune on top, his bass underneath, nothing in between. The bass <b>walks</b>: steady quavers, every second one an octave jump, stepping down the scale bar after bar while the tune floats above in long notes.',
 ('Quavers all the way, low, high, low, high: the hand stretches an octave and lands on the next step down. Keep it even and quiet, like footsteps; it never stops.',
  'Long notes that grow, then a quick turn of small notes. Hold each long note for its full length and only then play the quick ones, lightly, as one gesture.'),
 'Four crotchet beats, <b>4 4</b>; a box is a <b>semiquaver</b>, sixteen boxes a bar, one bar a line. Two notes in one box are <b>demisemiquavers</b>. Ties carry a note on over the bar line. The dots at the double bar lines mean repeat.',
 'the bass walks evenly through all nineteen bars while the long notes of the tune sing over it.',
 [[b] for b in ba], 16, ['Play the bass alone and sing the tune. Then the tune alone, and hum the bass.', 'Play the bass with only the lower note of each octave. What does the jumping add?'],
 'Johann Sebastian Bach, about 1730 (BWV 1068)', 'Mutopia Project (Bach, BWV 1068, after the Bach-Gesellschaft): first violin and continuo, complete with repeats; read from the score with LilyPond',
 note='Bach’s two small grace notes (bars 2 and 13) and the trill in the last bar are left out; add them when the piece is secure.',
 unit='s', key=2, split=3, plast=2, time=[4, 4], beam=4, counts=['1', '', '&', '', '2', '', '&', '', '3', '', '&', '', '4', '', '&', ''], kpair=.72, tline=1)

# ---------------------------------------------------------------- UNIT 2 · RIGHT-HAND FILLS
# Brahms, Waltz in A-flat, Op. 39 No. 15 (Mutopia BrahmsJ/O39/waltz-op39-15, Joseffy edition): complete, 44 bars, as written
bw = score('waltz-op39-15.json', 3, 0, .5, 6, 'upper', 'lower')
song('Waltz in A-flat', 'Right-hand fills',
 'The best known of Brahms’s sixteen little waltzes. The tune is at the top of the right hand, and under it the right hand <b>fills in</b> one or two more notes of the chord, so a single hand sounds like a small choir. The left hand is the waltz: a low note, then two chords, every bar.',
 ('One low note on beat 1, then two light chords on beats 2 and 3: low, high, high. The low note jumps; the chords stay in one place for a whole bar or more.',
  'The top note is the tune: let it sing, with the 5th finger or the 4th. The notes under it are the fill, always softer. Near the end the fill turns into quick threes, a small rest and then two chords.'),
 'Three crotchet beats, <b>3 4</b>; a box is half a beat. Four flats, B♭, E♭, A♭ and D♭: the key of A-flat major. The small 3 means three notes (or two after a rest) in the time of one beat.',
 'the tune sings over its fill and the left hand keeps the waltz light and steady.',
 [bw[i:i + 2] for i in range(0, len(bw), 2)], 6, ['Play only the top notes of the right hand, with the left hand. Then add the fill back. What does it add?', 'Play the left hand alone and name the chord in each bar.'],
 'Johannes Brahms, 1865 (Op. 39 No. 15)', 'Mutopia Project (Brahms, Op. 39 No. 15, ed. Joseffy): complete, as written; read from the score with LilyPond',
 unit='e', key=-4, split=3, pages=[3, 3, 3, 3, 3, 3, 2, 2, 2], time=[3, 4], beam=2, counts=['1', '&', '2', '&', '3', '&'], kpair=.72, tline=1)

# ---------------------------------------------------------------- UNIT 3 · SECONDARY DOMINANTS (the end of the book)
# Chopin, Prelude in A, Op. 28 No. 7 (Mutopia Chop-28-7): complete, 16 bars, as written
c7 = score('chop7.json', 3, 1, .5, 6)
song('Prelude in A', 'Secondary dominants',
 'Chopin wrote 24 preludes, one in every key. This is No. 7, the shortest: sixteen bars, one gentle dance rhythm, eight times over. In bar 12 the music leans on a chord from outside the key, <b>F♯7</b>, a seventh chord that points to B minor, before it comes home.',
 ('Beat 1: the low note, alone. Beats 2 and 3: the chord above it, twice. The pedal holds the low note: press it on each beat 1.',
  'Long, short-short: a dotted quaver and a semiquaver, then two crotchet chords. Keep the top note singing; the lower notes are quieter.'),
 'Three beats in a bar; a box is half a beat. The piece starts with one note before bar 1. Three sharps: F♯, C♯ and G♯. In bar 12 every note of the big chord is played <b>spread</b>, from the bottom up, quickly, as a harp would.',
 'you can play the whole prelude slowly, with the pedal changing on every beat 1.',
 [c7[:3]] + [c7[i:i + 2] for i in range(3, 17, 2)], 6, ['Play only the left hand and sing the melody.', 'Find the bar where the music is furthest from home. What makes it sound that way?'],
 'Frédéric Chopin, 1839 (Op. 28 No. 7)', 'Mutopia Project (Chopin, Op. 28 No. 7): complete, as written; read from the score with LilyPond',
 note='The large chord in bar 12 is spread in Chopin’s score (arpeggio); play it from the lowest note upwards.',
 unit='e', key=3, split=2, time=[3, 4], beam=2, counts=['1', '&', '2', '&', '3', '&'], ped='bar')

# Chopin, Prelude in E minor, Op. 28 No. 4 (Mutopia Chop-28-4): complete, 25 bars, as written
c4 = score('chop4.json', 4, 1, .5, 8)
song('Prelude in E Minor', 'Secondary dominants',
 'Chopin’s No. 4, played at his own funeral. The right hand hardly moves: B, C, B, A. Underneath, the left hand repeats its chords and <b>changes one note at a time</b>, slipping down by a semitone, so the harmony darkens bar by bar. Twice it lands on a seventh chord that points somewhere new.',
 ('Eight soft chords in every bar. Keep the fingers on the keys and change only the note that moves: one finger at a time, almost without the hand moving.',
  'Long notes: B and C with fingers 1 and 2, then A and B. In bar 16 the melody rises and falls quickly; practise it alone, in small pieces.'),
 'A bar of <b>two minim beats</b>, eight boxes of half a beat. The time signature <b>2 2</b> means two minims in a bar. In bars 12 and 18 three notes are played in the time of two: the small 3 over them. Bar 23 is silence: hold your breath through it.',
 'the left-hand chords stay soft and even while the right hand sings above them.',
 [c4[:3]] + [c4[i:i + 2] for i in range(3, 26, 2)], 8, ['Play the left hand alone, very slowly, and listen for the one note that changes.', 'Play bars 1 to 12, then the same melody with only Block chords on each beat 1.'],
 'Frédéric Chopin, 1839 (Op. 28 No. 4)', 'Mutopia Project (Chopin, Op. 28 No. 4): complete, as written; read from the score with LilyPond',
 note='In the last three bars the lowest notes are held by the pedal while the chord is played; spread the chord if your hand cannot reach it.',
 unit='e', key=1, split=2, time=[2, 2], beam=4, counts=['1', '', '&', '', '2', '', '&', ''], kpair=.72)

# Beethoven, Für Elise, WoO 59 (Mutopia fur_Elise_WoO59, after Breitkopf & Härtel 1888): complete, with its repeats (105 bars)
fe = score('eliseu.json', 1.5, .5, .25, 6, 'up', 'down')
for k in (21, 22, 35, 36, 72, 73, 116, 117): fe[k]['lt'] = 1      # the left hand climbs into the treble clef, as in the score
for k in (101, 102): fe[k]['o8'] = 1                              # the top of the run, an octave higher than written
# folded back into the score's own repeats: first and second time bars (the score read with its repeats played, then the second passes left out)
fe[8].update(v=1, re=1); fe[16]['v'] = 2; fe[17]['rs'] = 1; fe[30].update(v=1, re=1); fe[44]['v'] = 2
fe = fe[:9] + fe[16:31] + fe[44:]
def pairs(bs, first=3):
    ln = [bs[:first]] + [bs[i:i + 2] for i in range(first, len(bs), 2)]
    return ln
song('Für Elise', 'Secondary dominants',
 'The whole piece: the tune you know (A), a sunny middle in F major (B), a stormy part over a beating low A (C), and A again after each. Part B gets to F major through <b>C7</b>, the dominant of F. In part C the chord <b>E G B♭ C♯</b> pulls towards D minor, which comes in the next bar.',
 ('Part A: broken chords from the low note up, A–E–A, then a rest; fall into the first note, lift on the rest. Part C: one low A, six times a bar, light and even.',
  'Part A: E–D♯–E–D♯ with two fingers side by side, the hand still. Part B: where two notes share a box, practise them slowly, two at a time. Part C: heavier chords, and a run that climbs in threes.'),
 'A bar of <b>three quavers</b>, <b>3 8</b>, and here a box is a <b>semiquaver</b>, six boxes a bar. Two notes in one box are <b>demisemiquavers</b>, twice as quick. The dots at a double bar line mean <b>repeat</b>: go back and play again, and the second time skip the bar marked 1. and play the bar marked 2. Where the left hand climbs high its staff changes to the treble clef for a moment; <b>8va</b> over the run means: play an octave higher than written.',
 'you can play part A from memory, parts B and C slowly from the page, and join all of it into one piece.',
 pairs(fe), 6, ['Play part A with the pedal changing on each low note, then without it. Which sounds clearer?', 'Find every bar where the music turns towards a new key. Which chord in the bar before does it?'],
 'Ludwig van Beethoven, 1810 (WoO 59)', 'Mutopia Project (Beethoven, WoO 59, after Breitkopf & Härtel 1888): complete, as written; read from the score with LilyPond',
 note='Beethoven’s two small grace notes (before bar 25) and one small note in bar 28 are left out; add them when the piece is secure.',
 unit='s', key=0, split=3, time=[3, 8], beam=6, counts=['1', '', '2', '', '3', ''], kpair=.72, tline=1)

P0 = 1
pages =lambda i: len(PdfReader(f'lesson-mi{i}.pdf').pages) if os.path.exists(f'lesson-mi{i}.pdf') else None
for i, s in enumerate(S5, 1):
    d = copy.deepcopy(base); g = d['gig']
    d.update(id=f'mi{i}', title=s['title'], lesson=i, beats=s['beats'], book="THE PIANO BUTLER'S MUSIC BOX 5", label=f'Song {i}')
    d['composer'] = {'name': s['composer'], 'years': '', 'stamp': ''}
    d['page0'] = P0; P0 += pages(i) or 3
    for k in ('shapes', 'ways', 'ways2', 'lkb_from', 'cword', 'counts', 'ready_label', 'ways_ex', 'today', 'extra', 'steps', 'song_note', 'time', 'beam', 'lclef', 'rfing', 'show_once', 'key', 'unit', 'split', 'ped', 'kpair'): g.pop(k, None)
    g.update(mb2='grand', lhrow=1, unit='q', key=0, split=3, job=s['job'], song_how=s['how'], ready=s['ready'], song_grid=s['lines'], ways_txt=s['ways'], ticks=TICKS, simple=1, grid=1, nokb=1,
             song_title=s['title'], src=s['src'], today=s['today'], steps=STEPS, barno=1, kc2=1,
             extra=['Where your hands go', f'<p><b>Left hand.</b> {s["hands"][0]}</p><p style="margin-top:6px"><b>Right hand.</b> {s["hands"][1]}</p>'])
    if s['note']: g['song_note'] = s['note']
    g.update(s['g'])
    json.dump(d, open(f'mi{i}.json', 'w'), ensure_ascii=False)
HAVE = {s['title'] for s in S5}
st = lambda t: 'in this draft' if t in HAVE else 'to come'
PLANROWS = [('Unit 1 · Inversions and a walking bass', [('Ode to Joy, walking', st('Ode to Joy, walking')), ('Air, BWV 1068 (Bach)', st('Air')), ('The Entertainer (Joplin)', st('The Entertainer'))]),
            ('Unit 2 · Right-hand fills', [('Amazing Grace, with fills', st('Amazing Grace')), ('Songs My Mother Taught Me (Dvořák)', st('Songs My Mother Taught Me')), ('Waltz, Op. 39 No. 15 (Brahms)', st('Waltz in A-flat'))]),
            ('Unit 3 · Secondary dominants', [('Prelude in A (Chopin)', st('Prelude in A')), ('Prelude in E Minor (Chopin)', st('Prelude in E Minor')), ('Für Elise, complete (Beethoven)', st('Für Elise'))])]
rows = ''.join(f'<tr class="u"><td colspan="3">{u}</td></tr>' + ''.join(f'<tr><td><b>{t}</b></td><td>{st}</td><td></td></tr>' for t, st in r) for u, r in PLANROWS)
p1 = f'''<div class="kick">Start here</div><h1>Music Box 5</h1><p class="byl">A first draft, written a piece at a time</p>
<p class="ab">Real pieces in normal notation, and three new ideas for the left hand and the right: <b>inversions and a walking bass</b>, <b>fills</b>, and <b>secondary dominants</b>, chords that borrow a pull from another key.</p>
<table class="ftb"><tr><th style="width:60%">Piece</th><th style="width:25%">State</th><th></th></tr>{rows}</table>'''
d = copy.deepcopy(base); d.update(id='mi0', title='Music Box 5', lesson=0, label='Start here', page0=0, book="THE PIANO BUTLER'S MUSIC BOX 5"); d['gig']['front'] = [p1]
for k in ('cword', 'split'): d['gig'].pop(k, None)
json.dump(d, open('mi0.json', 'w'), ensure_ascii=False)
print('book 5 draft:', len(S5), 'songs; next page', P0)
