"""THE MODEL piece analysis (nightly run 16 Dec 2026; Director's note 16 Dec 00:37, her 15 Dec 23:30-23:35):
Mozart, Rondo from the Sonata in C K. 545, piece by piece, then the whole. Everything a reader sees and hears here comes
from this file and from the notes typed in rondo/body.ly (Mozarts Werke, Serie 20, 1878, pp. 180-181; SOURCES.md AMA).

Times are in crotchet beats of the SCORE (no repeat): the upbeat starts at 0, bar b (1-73) starts at 1 + 2 * (b - 1).
Markup in texts: [key|words] opens the term card `key`; {s-e|words} plays and lights score beats s to e.
Plain words (fun rule, her 23:31): short sentences of about 12 words, everyday words, one idea each, every music word
explained the first time (on the page and on its card). 'more' is the fold for adults. Sources: SOURCES.md rows in #.
"""

def bb(b, beat=1):
    """Score beat of bar b, beat 1 or 2 (bar 0 = the upbeat)."""
    return 0 if b == 0 else 1 + 2 * (b - 1) + (beat - 1)

SLUG = 'mozart-rondo-sonata-c-major-k545'
TEMPO = 104          # crotchets a minute for Listen (Allegretto: fairly fast; no number is printed, #M6)
SLOW = 0.6           # the 'slow' switch plays at 60 % of that
END = 146            # last beat of the score (bar 73 ends at 145; the final rest ends at 146)
REPEAT = (0, bb(8, 2))   # the repeat sign stands in the middle of bar 8 (#M6, #M7)

# Keys: colour on the map (light tints so the black text stays readable)
KEYS = {'C': ('C major', '#dfe1f4'), 'G': ('G major', '#d3ead6'), 'Am': ('A minor', '#f4d3da'), 'Dm': ('D minor', '#f1e0b8')}

# The map rows (book rule 11, 'map of a piece': piece, sections, phrases, bars)
SECTIONS = [  # (label, start, end, key, plain name)
 ('A', 0, bb(8, 2), 'C', 'The theme, in the home key'),
 ('B', bb(8, 2), bb(20, 2), 'G', 'First episode, in G major'),
 ('A', bb(20, 2), bb(28, 2), 'C', 'The theme returns'),
 ('C', bb(28, 2), bb(52, 2), 'Am', 'Second episode, in A minor'),
 ('A', bb(52, 2), bb(60, 2), 'C', 'The theme returns again'),
 ('Coda', bb(60, 2), END, 'C', 'Coda'),
]
# where the music passes through D minor inside C (bars 33-34 and 46-47; read from the notes: #M9)
KEYSPANS = [(0, bb(8, 2), 'C'), (bb(8, 2), bb(20, 2), 'G'), (bb(20, 2), bb(28, 2), 'C'), (bb(28, 2), bb(33), 'Am'),
            (bb(33), bb(35), 'Dm'), (bb(35), bb(46), 'Am'), (bb(46), bb(48), 'Dm'), (bb(48), bb(52, 2), 'Am'),
            (bb(52, 2), END, 'C')]
MOMENTS = [  # (beat, short label, what) the big moments, marked on the map
 (bb(8, 2), 'Repeat', 'Back to the start once: the theme is played twice.'),
 (bb(36), 'f', 'Loud: big waves of A minor.'),
 (bb(44), 'sfp', 'A sudden strong note, then soft at once.'),
 (bb(52), 'Pause', 'A pause on a rest. Then the theme returns.'),
]

# The pieces, in order. 'pic' is the moving picture: roll = the notes as bars, high and low, both hands.
PIECES = [
 dict(id='p1', sec='A', title='The theme: the question', s=0, e=bb(4, 2), bars='upbeat to bar 4',
  words=['The music starts before [bar|bar 1]: two quick [chord|chords], an [upbeat|upbeat].',
         'Then the theme: short chords, then a smooth run of [semiquaver|semiquavers].',
         'Dots over or under the notes are [staccato|staccato]: short and light. A curve over different notes is a [slur|slur]: smooth.',
         'These four bars are a [phrase|phrase]. It stops on G, as if asking.',
         'The last two chords of a phrase are its **[cadence|cadence]**.',
         'This one stops on the chord of G ([[4|bar 4]]). It is an **[imperfect|imperfect cadence]**: a comma, not a full stop.'],
  more='Bars 1-4 make the first four-bar phrase (#M8). The left hand plays A-C and F-A chords, then G-B and E-G: the melody sits on top of simple chords (melody and accompaniment). The phrase ends on a G chord in bar 4: a half close, which leaves the question open. Dynamics in the 1878 score: mf at the upbeat, p in bar 2, f in bar 4 (#M7).',
  terms=['upbeat', 'staccato', 'slur', 'phrase', 'semiquaver', 'dyn'], pic='roll'),
 dict(id='p2', sec='A', title='The theme: the answer', s=bb(4, 2), e=bb(8, 2), bars='bars 4-8',
  words=['The same two chords start the answer.',
         'This time the run comes down and lands on C, the tonic.',
         'Landing on the tonic sounds finished.',
         'From the chord of G in [[7|bar 7]] to the chord of C in [[8|bar 8]]: that is a **[perfect|perfect cadence]**, a full stop.',
         'Pieces 1 and 2 belong together. They are a **[qa|question and answer]**.',
         'Then the dots of the [repeat|repeat sign] say: back to the start, once more.'],
  more='Bars 5-8 answer bars 1-4 (#M8). The left hand moves G-F (a G7 chord, bar 7) to C (bar 8): a perfect cadence in C major, the home key. The repeat sign stands inside bar 8, after the first beat (#M6): the whole first A, from the upbeat to the first beat of bar 8, is played twice.',
  terms=['cadence', 'repeat', 'key'], pic='roll'),
 dict(id='p3', sec='B', title='First episode, in G major', s=bb(8, 2), e=bb(12, 2), bars='bars 8-12',
  words=['New music now: part B.',
         'The left hand plays low, high, middle, high, smoothly joined ([legato|legato]), again and again.',
         'That rocking pattern has a name: an [alberti|Alberti bass].',
         'An [sharp|F sharp] appears. The music moves to a new [key|key], [major|G major]: a modulation.',
         'G is note 5 of C major. So G major ([[9|bar 9]]) is the **[dominant|dominant]** key.'],
  more='From the second beat of bar 8 the left hand plays semiquavers C-G-E-G, B-G-D-G (an Alberti bass), marked legato (#M7). F♯ (bar 8) and the G major chords tell you the key is now G major, the dominant of C (#M6). The right hand answers in the high register in bar 10.',
  terms=['alberti', 'legato', 'sharp', 'key', 'major'], pic='roll'),
 dict(id='p4', sec='B', title='The theme’s shape, in G', s=bb(12, 2), e=bb(16, 2), bars='bars 12-16',
  words=['Listen: this sounds like the theme from the start.',
         'It has the same shape, but it starts on different notes.',
         'The left hand moves up, so it has a [clefchange|new clef].', 'Then a run of fast notes goes down.'],
  more='Bars 12-14 copy the shape of bars 0-2 (two upbeat chords, chord, rest, two chords) in G major, with the left hand in the treble clef. Bar 15 turns with D♯ and E, then bar 16 lands on G.',
  terms=['clefchange', 'key'], pic='roll'),
 dict(id='p5', sec='B', title='Back to C major', s=bb(16, 2), e=bb(20, 2), bars='bars 16-20',
  words=['Now three little runs climb up, one after another.',
         'The same shape comes again, each time higher: a **[sequence|sequence]** (bars [[16|16]], [[17|17]] and [[18|18]]).',
         'Each run is a bit of a [scale|scale]: notes going up step by step.',
         'At the top, the notes slide down by the smallest steps.',
         'That slide is [chromatic|chromatic]. It leads back to C major.'],
  more='From bar 16 scales climb back towards C (#M6): G-A-B-C, B-C-D-E, D-E-F-G. F♮ is back in bar 18, so G major is over. Bar 19 falls chromatically A-A♭-G-F♯, and F♮ in bar 20 leads back to C.',
  terms=['scale', 'chromatic', 'sharp'], pic='roll'),
 dict(id='p6', sec='A', title='The theme returns', s=bb(20, 2), e=bb(28, 2), bars='bars 20-28',
  words=['The theme comes back, just as at the start.',
         'This return is what makes a [rondo|rondo]: one theme keeps returning.',
         'The theme that returns ([[20|bar 20]]) is called the **[refrain|refrain]**.',
         'This time there is no repeat sign. It goes straight on.'],
  more='The theme returns from the upbeat in bar 20 (#M6): bars 21-27 have the notes of bars 1-7, with mf, p and f as before (#M7); bar 28 lands on C and goes straight on into part C.',
  terms=['rondo'], pic='roll'),
 dict(id='p7', sec='C', title='Second episode, in A minor', s=bb(28, 2), e=bb(32, 2), bars='bars 28-32',
  words=['Part C begins, softly. It sounds more serious.',
         'Listen for a small figure around E: E, its lower and upper neighbour notes D sharp and F, then E again.',
         'The G sharps tell you the new key: [minor|A minor].',
         'A minor has the same key signature as C major. It is the **[relminor|relative minor]** ([[29|bar 29]]).',
         'Minor keys often sound sadder or more serious than major ones.'],
  more='Section C (#M6): A minor, with G♯ (the left hand’s G♯-B chord in bar 30). The neighbour-note figure E-D♯-F-E from bar 29 is passed from the right hand to the left hand in bars 31-32.',
  terms=['minor', 'key', 'sharp', 'dyn'], pic='roll'),
 dict(id='p8', sec='C', title='Travelling', s=bb(32, 2), e=bb(36), bars='bars 32-35',
  words=['The music goes on a short trip.',
         'In each pair, the first note is a bit stronger. The second is softer.',
         'Then one note is suddenly strong: [sf|sf].'],
  more='Bars 33-34 pass through D minor (the left hand’s D-F chords; C♯ in bar 33; #M9). Two-note slurs lean on the first note. The sf on the high C in bar 35 is printed in the 1878 score; bar 35 then turns towards E, back to A minor.',
  terms=['slur', 'sf', 'minor'], pic='roll'),
 dict(id='p9', sec='C', title='Big waves of A minor', s=bb(36), e=bb(40), bars='bars 36-39',
  words=['Now it is loud: [dyn|f].',
         'Both hands go up and down in big waves.',
         'The waves are the notes of a chord, one at a time: an [arpeggio|arpeggio].'],
  more='Bars 36-39: the right hand plays arpeggios of E (B-G♯-E-D) and A minor (C-E-A); the left hand rocks between low E and the notes above, in semiquavers (#M9).',
  terms=['dyn', 'arpeggio', 'semiquaver'], pic='roll'),
 dict(id='p10', sec='C', title='Quiet echoes', s=bb(40), e=bb(44), bars='bars 40-43',
  words=['Suddenly soft again.',
         'The neighbour-note figure (E, D sharp, F, E) comes back, now in the left hand.',
         'The hands take turns, like an echo: the left in [[41|bar 41]], the right in [[43|bar 43]].',
         'One hand copying the other is called **[imitation|imitation]**.'],
  more='Bars 40-43: soft chords in the right hand (p, bar 40), the E-D♯-F-E figure in the left hand (bars 41-42), then in the right hand at the same pitch in bar 43: an octave lower than the right hand had it in bars 29-30.',
  terms=['dyn'], pic='roll'),
 dict(id='p11', sec='C', title='High and loud, then sighing down', s=bb(44), e=bb(48), bars='bars 44-47',
  words=['A very high note, strong and then soft at once: [sfp|sfp].',
         'Then pairs of notes walk down, step by step.',
         'Each pair is like a small sigh. The [hairpin|long wedges] say: get louder, then softer.'],
  more='Bar 44: sfp (#M7) on E, very high, with the neighbour-note figure; bars 45-46 fall in two-note slurs (D-C, C-B, … D-C) with a hairpin crescendo; bars 46-47 are in D minor (#M9); B♭ and G♯ in bar 47 lead back to A minor.',
  terms=['sfp', 'slur', 'hairpin'], pic='roll'),
 dict(id='p12', sec='C', title='Getting ready', s=bb(48), e=bb(52, 2), bars='bars 48-52',
  words=['The same short pattern, three times.',
         'It grows louder: [cresc|cresc.] means louder, little by little.',
         'At the end of [[51|bar 51]] the chord is G7, the **[dom7|dominant seventh]**. It pulls back to C.',
         'Then everything stops on a [fermata|pause sign]. We wait.',
         'Can you guess what comes next?'],
  more='Bars 48-50 repeat one bar; bar 51 has cresc. in the left hand and turns to a G7 chord (B-F-D-B), the chord that leads back to C. The fermata is on the rest of bar 52 (#M6).',
  terms=['cresc', 'fermata'], pic='roll'),
 dict(id='p13', sec='A', title='The theme, the last time', s=bb(52, 2), e=bb(60, 2), bars='bars 52-60',
  words=['The theme returns in C major, for the last time.',
         'It is marked [pocof|poco f]: a little loud.'],
  more='The last return, from the upbeat in bar 52, marked poco f (#M6, #M7); bars 53-59 have the notes of bars 1-7; bar 60 lands on C and the coda begins.',
  terms=['pocof', 'rondo'], pic='roll'),
 dict(id='p14', sec='Coda', title='Coda', s=bb(60, 2), e=END, bars='bars 60-73',
  words=['The last section of a piece is the [coda|coda].',
         'Smooth fast notes run down while the left hand rocks below.',
         'Then, loud, notes fall down a C major chord. Mozart says it twice.',
         'Some firm C major chords end the piece in the home key.'],
  more='Coda from bar 60, beat 2 (#M6): the left hand marked legato with an Alberti-type pattern (F-B-G-B, E-C-G-C); bars 68-71 f: falling broken chords of C major in both hands (bars 68 and 70), each answered by a bar that climbs in thirds and steps back down (bars 69 and 71); the piece ends on C major chords in bars 72-73.',
  terms=['coda', 'legato', 'alberti', 'dyn'], pic='roll'),
]

# PRACTICE in PHRASES (Director's note 16 Dec 15:03; her 13:53 "프레이징마다 나눠지면 더 좋을 것 같아", "엇 다음것에 붙어있네"):
# each chunk is one whole phrase, from its first note (an upbeat belongs to the phrase it leads into) to its cadence;
# its score strip, picture and sound hold exactly its own notes (model_page.rows_for cuts a bar at beat 2 on the scan).
# A piece above that holds two phrases is split (the returns of A, the coda); ids keep the piece's id for its first
# phrase, so "Practise this piece" links still land. Read from rondo/notes.json: the phrases land on C on beat 1 of bars
# 8, 28 and 60 and on the second quaver of bar 64; the questions run down to G inside beat 1 of bars 4, 24 and 56; the
# coda's second phrase runs straight into the loud falling C chord of bar 68 (no landing of its own: cut at bar 68);
# the big waves end on the E of bar 40, beat 1 (the slur from bar 38 ends there), and the quiet echoes start on beat 2.
# Titles: the piece's own title; a piece of two or three phrases adds (1 of 2) etc. (reviewer 16 Dec: one name per place).
PHRASES = [
 dict(id='p1', piece='p1', s=0, e=bb(4, 2)),
 dict(id='p2', piece='p2', s=bb(4, 2), e=bb(8, 2)),
 dict(id='p3', piece='p3', s=bb(8, 2), e=bb(12, 2)),
 dict(id='p4', piece='p4', s=bb(12, 2), e=bb(16, 2)),
 dict(id='p5', piece='p5', s=bb(16, 2), e=bb(20, 2)),
 dict(id='p6', piece='p6', s=bb(20, 2), e=bb(24, 2)),
 dict(id='p6b', piece='p6', s=bb(24, 2), e=bb(28, 2)),
 dict(id='p7', piece='p7', s=bb(28, 2), e=bb(32, 2)),
 dict(id='p8', piece='p8', s=bb(32, 2), e=bb(36)),
 dict(id='p9', piece='p9', s=bb(36), e=bb(40, 2)),
 dict(id='p10', piece='p10', s=bb(40, 2), e=bb(44)),
 dict(id='p11', piece='p11', s=bb(44), e=bb(48)),
 dict(id='p12', piece='p12', s=bb(48), e=bb(52, 2)),
 dict(id='p13', piece='p13', s=bb(52, 2), e=bb(56, 2)),
 dict(id='p13b', piece='p13', s=bb(56, 2), e=bb(60, 2)),
 dict(id='p14', piece='p14', s=bb(60, 2), e=bb(64, 2)),
 dict(id='p14b', piece='p14', s=bb(64, 2), e=bb(68)),
 dict(id='p14c', piece='p14', s=bb(68), e=END),
]
_PT = {}
for _p in PHRASES: _PT.setdefault(_p['piece'], []).append(_p)
for _k, _l in _PT.items():
    _t = next(x['title'] for x in PIECES if x['id'] == _k)
    for _i, _p in enumerate(_l): _p['title'] = _t if len(_l) == 1 else f'{_t} ({_i + 1} of {len(_l)})'
assert PHRASES[0]['s'] == 0 and PHRASES[-1]['e'] == END and all(a['e'] == b['s'] for a, b in zip(PHRASES, PHRASES[1:]))

# The five 'Know your piece' points (claude/whole-plan-2026-12-14.md), in plain words, each with its fold
KNOW = [
 ('Who and when', ['Wolfgang Amadeus Mozart wrote this music. He lived from 1756 to 1791.',
                   'This Rondo is the last part of his Sonata in C, known as K. 545.'],
  'Mozart, 1756-1791 (#MB). The 1878 edition prints the sonata with the number 545 (plate W. A. M. 545, #AMA).'),
 ('What it is', ['A [sonata|sonata] is a piece in several parts. Each part is a [movement|movement].',
                 'This [rondo|rondo] is the third and last movement.'],
  'Sonata in C, K. 545: three movements; this is the third, Rondo, Allegretto, 2/4, 73 bars in the 1878 score (#M6).'),
 ('Its style', ['Mozart lived in the [classical|Classical] time of music.',
                'Its music often has a clear melody on top.',
                'Its phrases are short and balanced, often four bars long.'],
  'In this rondo: four-bar phrases that ask and answer; the melody over a simple accompaniment; clear keys and clear returns; contrast between staccato and legato, piano and forte (#M6, #M7, #M8).'),
 ('Its form', ['One theme, A, keeps returning in the home key.',
               'In between come other sections: B in G major, C in A minor.',
               'These are called **[episode|episodes]** (from [[8|bar 8]] and [[28|bar 28]]).',
               'The form is A B A C A, then a [coda|coda]: rondo form.'],
  'A: upbeat-bar 8 (repeated); B: bar 8-20 (G major); A: bar 20-28; C: bar 28-52 (A minor, through D minor); A: bar 52-60; coda: bar 60-73 (#M6).'),
 ('At the piano', ['Play staccato notes short and light. Play slurred notes smoothly.',
                   'Keep the left hand quieter than the melody.',
                   'Count two beats in a bar. Keep the fast notes even.'],
  '[allegretto|Allegretto]: fairly fast, a little slower than allegro. 2/4: two crotchet beats in a bar; count the upbeat. Staccato against slurs; the left hand below the melody; even semiquavers in the runs, with the same fingering every time.'),
]

# New cards (the others come from terms.py); plain words first ('kid'), the fuller line in 'what'
# How to count, at the top of "Piece by piece" (MODEL.md 13)
COUNT_HOW = ['Two beats in every bar (2/4). Slowly, count 1 e + a 2 e + a. At speed, just feel 1 2.',
             'The music starts before bar 1: the first two chords are on 2 +.',
             'In [[3|bar 3]] the right hand plays four even notes in each beat.']

NEW_TERMS = {
 'imperfect': dict(name='Imperfect cadence (half close)', kid='A phrase stops on the chord on note 5. It sounds like a comma.', what='A cadence that ends on V, the chord on the 5th note of the key (here G in C major).',
                   src='Piano Butler Handbook (cadences); #AMA: bar 4', piece=(bb(2, 2), bb(4, 2)), where='Bar 4, on the chord of G'),
 'perfect': dict(name='Perfect cadence', kid='The chord on note 5 (the dominant) moves to the chord on note 1 (the tonic). It sounds like a full stop.', what='V (or V7) to I: here G7 to C.',
                 src='Piano Butler Handbook (cadences); #AMA: bars 7-8', piece=(bb(7), bb(8, 2)), where='Bars 7-8: G7, then C'),
 'qa': dict(name='Question and answer', kid='Two phrases that belong together. The first stops on an open note. The second closes on the tonic.', what='Two matching phrases: the first ends open (here on G), the second closes on the tonic (C).',
            src='Piano Butler Handbook (phrases); #AMA: bars 1-8', piece=(0, bb(8, 2)), where='Bars 1-4 ask, bars 5-8 answer'),
 'dominant': dict(name='Dominant', kid='Note 5 of a key. Also the chord and the key on that note.', what='The 5th note of the scale; in C major it is G. Its key, G major, has one sharp more.',
                  src='Piano Butler Handbook (chords in a key); our count of the scale', piece=(bb(8, 2), bb(10, 2)), where='G major, from bar 8'),
 'sequence': dict(name='Sequence', kid='The same shape again, starting on a higher or lower note.', what='A pattern repeated at another pitch, here one third higher each time.',
                  src='Piano Butler Handbook (repetition, sequence and imitation); #AMA: bars 16-18', piece=(bb(16, 2), bb(19)), where='Bars 16, 17 and 18: runs from G, B and D'),
 'refrain': dict(name='Refrain', kid='The part of a rondo that keeps coming back.', what='The main section of a rondo, heard again after every episode.',
                 src='Piano Butler sheet “Form”; #M6', piece=(bb(20, 2), bb(24, 2)), where='Part A: bars 1-8, 20-28 and 52-60'),
 'episode': dict(name='Episode', kid='A section of a rondo between two returns of the theme.', what='The contrasting music between two refrains.',
                 src='Piano Butler sheet “Form”; #M6', piece=None, where='B (bars 8-20) and C (bars 28-52)'),
 'relminor': dict(name='Relative minor', kid='The minor key with the same key signature as a major key.', what='It starts on the 6th note of the major scale: A minor for C major. Neither has a sharp or a flat in its signature.',
                  src='Piano Butler Handbook (relative minor)', piece=(bb(28, 2), bb(30, 2)), where='Part C, from bar 28'),
 'imitation': dict(name='Imitation', kid='One hand copies what the other has just played.', what='A short idea repeated by another voice.',
                   src='Piano Butler Handbook (repetition, sequence and imitation); #AMA: bars 41-43', piece=(bb(41), bb(44)), where='E D♯ F E: left hand in bars 41-42, right hand in bar 43'),
 'dom7': dict(name='Dominant seventh', kid='The chord on note 5, with one more note on top. It wants to move to the tonic chord.', what='V7: in C major G, B, D and F. The F falls to E, the B rises to C.',
              src='Piano Butler Handbook (seventh chords); #AMA: bar 51', piece=(bb(51), bb(52)), where='The second beat of bar 51'),
 'chord': dict(name='Chord', kid='Notes played together, usually three or more.',
               what='Notes sounded together; most chords here are built from every other note (C-E-G).',
               src='the 1878 score (bars 1-2: two-note chords in both hands)', piece=(0, bb(2)), where='The first notes of the piece'),
 'bar': dict(name='Bar', kid='Music is cut into small equal boxes, called bars. Here each bar has two beats.',
             what='A measure: the notes between two bar lines. 2/4 puts two crotchet beats in each bar.',
             src='#AMA: 2/4, 73 bars', piece=(1, bb(3)), where='Bar 1 starts after the two upbeat chords'),
 'alberti': dict(name='Alberti bass', kid='A rocking left-hand pattern: low, high, middle, high.',
                 what='A broken-chord accompaniment that plays the lowest, the highest, the middle and the highest note of a chord in turn (C-G-E-G).',
                 src='bars 8-11 and 60-67 of the 1878 score', piece=(bb(8, 2), bb(10, 2)), where='Bars 8-11, the left hand'),
 'cadence': dict(name='Cadence', kid='The last two chords of a phrase. They can sound like a full stop or like a comma.',
                 what='The chords that close a phrase. Ending on the tonic chord (here G7 to C) sounds finished; stopping on another chord sounds open, like a question.',
                 src='bars 7-8 and 4 of the 1878 score', piece=(bb(7), bb(8, 2)), where='Bars 7-8: G7, then C'),
 'key': dict(name='Key', kid='The tonic of the music (its home note), and the notes that belong with it.',
             what='The scale a passage is built on. Its first note is the tonic; the music sounds settled when it lands there.',
             src='Piano Butler sheet “Signs” (key signature); #M6', piece=None, where='C major at the start; G major in B; A minor in C'),
 'major': dict(name='Major', kid='One of the two main kinds of key. It often sounds bright.',
               what='A key built on the major scale: tone, tone, semitone, tone, tone, tone, semitone.',
               src='Piano Butler Learn (major scales)', piece=None, where='C major and G major in this piece'),
 'minor': dict(name='Minor', kid='The other main kind of key. It often sounds sadder or more serious.',
               what='A key built on a minor scale; in A minor the G is often raised to G♯.',
               src='Piano Butler Learn (minor scales); #M6', piece=(bb(28, 2), bb(30, 2)), where='A minor in part C, from bar 28'),
 'scale': dict(name='Scale', kid='Notes going up or down step by step.',
               what='A row of notes in step order, from one note to the same note higher or lower.',
               src='Piano Butler Learn (major scales)', piece=(bb(16, 2), bb(19)), where='Bars 16-18, climbing'),
 'chromatic': dict(name='Chromatic', kid='Moving by the smallest steps, a semitone at a time.',
                   what='Using semitones in a row, including notes outside the key (here A, A♭, G, F♯, F).',
                   src='bar 19 of the 1878 score; tone / semitone: Piano Butler app', piece=(bb(19), bb(20, 2)), where='Bar 19'),
 'arpeggio': dict(name='Arpeggio', kid='A chord spread up or down the piano, one note at a time.',
                  what='A broken chord spread over a wide range, up or down.',
                  src='bars 36-39 of the 1878 score', piece=(bb(36), bb(40)), where='Bars 36-39'),
}
