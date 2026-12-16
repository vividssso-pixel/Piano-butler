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
 ('A', 0, bb(8, 2), 'C', 'The tune, at home'),
 ('B', bb(8, 2), bb(20, 2), 'G', 'A visit to G major'),
 ('A', bb(20, 2), bb(28, 2), 'C', 'The tune comes home'),
 ('C', bb(28, 2), bb(52, 2), 'Am', 'A visit to A minor'),
 ('A', bb(52, 2), bb(60, 2), 'C', 'Home again'),
 ('Coda', bb(60, 2), END, 'C', 'The ending'),
]
# where the music passes through D minor inside C (bars 33-34 and 46-47; read from the notes: #M9)
KEYSPANS = [(0, bb(8, 2), 'C'), (bb(8, 2), bb(20, 2), 'G'), (bb(20, 2), bb(28, 2), 'C'), (bb(28, 2), bb(33), 'Am'),
            (bb(33), bb(35), 'Dm'), (bb(35), bb(46), 'Am'), (bb(46), bb(48), 'Dm'), (bb(48), bb(52, 2), 'Am'),
            (bb(52, 2), END, 'C')]
MOMENTS = [  # (beat, short label, what) the big moments, marked on the map
 (bb(8, 2), 'Repeat', 'Back to the start once: the tune is played twice.'),
 (bb(36), 'f', 'Loud: big waves of A minor.'),
 (bb(44), 'sfp', 'A sudden strong note, then soft at once.'),
 (bb(52), 'Pause', 'Everything stops and waits. Then the tune comes home.'),
]

# The pieces, in order. 'pic' is the moving picture: roll = the notes as bars, high and low, both hands.
PIECES = [
 dict(id='p1', sec='A', title='The tune asks a question', s=0, e=bb(4, 2), bars='upbeat to bar 4',
  words=['The music starts before [bar|bar 1]: two quick [chord|chords], an [upbeat|upbeat].',
         'Then the tune: short chords, then a smooth run of fast notes.',
         'The dots mean short and light. The curved line means smooth: a [slur|slur].',
         'This little sentence is a [phrase|phrase]. It stops on G, as if asking.'],
  more='Bars 1-4 make the first four-bar phrase (#M8). The left hand plays A-C and F-A chords, then G-B and E-G: the tune sits on top of simple chords (tune and accompaniment). The phrase ends on a G chord in bar 4: a half close, which leaves the question open. Dynamics in the 1878 score: mf at the upbeat, p in bar 2, f in bar 4 (#M7).',
  terms=['upbeat', 'staccato', 'slur', 'phrase', 'semiquaver', 'dyn'], pic='roll'),
 dict(id='p2', sec='A', title='The tune answers', s=bb(4, 2), e=bb(8, 2), bars='bars 4-8',
  words=['The same two chords start the answer.',
         'This time the run comes down and lands on C, the home note.',
         'Landing on home sounds finished. Musicians call a landing a [cadence|cadence].',
         'Then the dots of the [repeat|repeat sign] say: back to the start, once more.'],
  more='Bars 5-8 answer bars 1-4 (#M8). The left hand moves G-F (a G7 chord, bar 7) to C (bar 8): a perfect cadence in C major, the home key. The repeat sign stands inside bar 8, after the first beat (#M6): the whole first A, from the upbeat to the first beat of bar 8, is played twice.',
  terms=['cadence', 'repeat', 'key'], pic='roll'),
 dict(id='p3', sec='B', title='A visit to G major', s=bb(8, 2), e=bb(12, 2), bars='bars 8-12',
  words=['New music now: part B.',
         'The left hand plays low, high, middle, high, again and again.',
         'That rocking pattern has a name: an [alberti|Alberti bass].',
         'An F sharp appears. The music is visiting a new [key|key]: G major.'],
  more='From the second beat of bar 8 the left hand plays semiquavers C-G-E-G, B-G-D-G (an Alberti bass), marked legato (#M7). F♯ (bar 8) and the G major chords tell you the key is now G major, the dominant of C (#M6). The right hand answers in the high register in bar 10.',
  terms=['alberti', 'legato', 'sharp', 'key', 'major'], pic='roll'),
 dict(id='p4', sec='B', title='The tune’s shape, in G', s=bb(12, 2), e=bb(16, 2), bars='bars 12-16',
  words=['Listen: this sounds like the tune from the start.',
         'It has the same shape, but it starts on different notes.',
         'Then a run of fast notes goes down.'],
  more='Bars 12-14 copy the shape of bars 0-2 (two upbeat chords, chord, rest, two chords) in G major, with the left hand in the treble clef. Bar 15 turns with D♯ and E, then bar 16 lands on G.',
  terms=['clefchange', 'key'], pic='roll'),
 dict(id='p5', sec='B', title='Climbing home', s=bb(16, 2), e=bb(20, 2), bars='bars 16-20',
  words=['Now three little runs climb up, one after another.',
         'Each run is a bit of a [scale|scale]: notes going up step by step.',
         'At the top, the notes slide down by the smallest steps.',
         'That slide is [chromatic|chromatic]. It leads us back home.'],
  more='From bar 16 scales climb back towards C (#M6): G-A-B-C, B-C-D-E, D-E-F-G. Bar 19 falls chromatically A-A♭-G-F♯, and F♮ in bar 20 cancels the F♯ of G major: the way home to C is open.',
  terms=['scale', 'chromatic', 'sharp'], pic='roll'),
 dict(id='p6', sec='A', title='Home: the tune again', s=bb(20, 2), e=bb(28, 2), bars='bars 20-28',
  words=['The tune comes back, just as at the start.',
         'This coming back is what makes a [rondo|rondo]: one tune keeps coming home.',
         'This time there is no repeat sign. It goes straight on.'],
  more='The tune returns from the upbeat in bar 20 (#M6): bars 21-27 have the notes of bars 1-7, with mf, p and f as before (#M7); bar 28 lands on C and goes straight on into part C.',
  terms=['rondo'], pic='roll'),
 dict(id='p7', sec='C', title='A visit to A minor', s=bb(28, 2), e=bb(32, 2), bars='bars 28-32',
  words=['Part C begins, softly. It sounds more serious.',
         'Listen for a tiny turning figure: four notes that turn around E: E, D sharp, F, E.',
         'The G sharps tell you the new key: [minor|A minor].',
         'Minor keys often sound sadder or more serious than major ones.'],
  more='Section C (#M6): A minor, with G♯ (the left hand’s G♯-B chord in bar 30). The turning figure E-D♯-F-E from bar 29 is passed from the right hand to the left hand in bars 31-32.',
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
         'The turning figure (E, D sharp, F, E) comes back, now in the left hand.',
         'The hands seem to take turns, like an echo.'],
  more='Bars 40-43: soft chords in the right hand (p, bar 40), the E-D♯-F-E figure in the left hand (bars 41-42), then in the right hand at the same pitch in bar 43: an octave lower than the right hand had it in bars 29-30.',
  terms=['dyn'], pic='roll'),
 dict(id='p11', sec='C', title='High and loud, then sighing down', s=bb(44), e=bb(48), bars='bars 44-47',
  words=['A very high note, strong and then soft at once: [sfp|sfp].',
         'Then pairs of notes walk down, step by step.',
         'Each pair is like a small sigh.'],
  more='Bar 44: sfp (#M7) on E, very high, with the turning figure; bars 45-46 fall in two-note slurs (D-C, C-B, … D-C) with a hairpin crescendo; bars 46-47 are in D minor (#M9); B♭ and G♯ in bar 47 lead back to A minor.',
  terms=['sfp', 'slur', 'hairpin'], pic='roll'),
 dict(id='p12', sec='C', title='Getting ready', s=bb(48), e=bb(52, 2), bars='bars 48-52',
  words=['The same short pattern, three times.',
         'It grows louder: [cresc|cresc.] means louder, little by little.',
         'Then everything stops on a [fermata|pause sign]. We wait.',
         'Can you guess what comes next?'],
  more='Bars 48-50 repeat one bar; bar 51 has cresc. in the left hand and turns to a G7 chord (B-F-D-B), the chord that leads home to C. The fermata is on the rest of bar 52 (#M6).',
  terms=['cresc', 'fermata'], pic='roll'),
 dict(id='p13', sec='A', title='Home, the last time', s=bb(52, 2), e=bb(60, 2), bars='bars 52-60',
  words=['Yes! The tune, home in C major, for the last time.',
         'It is marked [pocof|poco f]: a little loud.'],
  more='The last return, from the upbeat in bar 52, marked poco f (#M6, #M7); bars 53-59 have the notes of bars 1-7; bar 60 lands on C and the ending begins.',
  terms=['pocof', 'rondo'], pic='roll'),
 dict(id='p14', sec='Coda', title='The ending', s=bb(60, 2), e=END, bars='bars 60-73',
  words=['The ending of a piece has its own name: the [coda|coda].',
         'Smooth fast notes run down while the left hand rocks below.',
         'Then, loud, notes fall down a C major chord. Mozart says it twice.',
         'Some firm C major chords, and the piece is finished, at home.'],
  more='Coda from bar 60, beat 2 (#M6): the left hand marked legato with an Alberti-type pattern (F-B-G-B, E-C-G-C); bars 68-71 f: falling broken chords of C major in both hands (bars 68 and 70), each answered by a bar that climbs in thirds and steps back down (bars 69 and 71); the piece ends on C major chords in bars 72-73.',
  terms=['coda', 'legato', 'alberti', 'dyn'], pic='roll'),
]

# The five 'Know your piece' points (claude/whole-plan-2026-12-14.md), in plain words, each with its fold
KNOW = [
 ('Who and when', ['Wolfgang Amadeus Mozart wrote this music. He lived from 1756 to 1791.',
                   'In June 1788 he wrote it into his own [mozartlist|list of works].',
                   'He called it “a little keyboard sonata for beginners”.'],
  'On 26 June 1788 Mozart entered it in his catalogue as “Eine kleine klavier Sonate für anfänger” (#M1). On the same day he entered [symphony|Symphony] No. 39; Nos. 40 and 41 followed on 25 July and 10 August (#M2). Who it was written for, and why, is not known (#M3). First printed in 1805; often called the “Sonata facile” (#M4).'),
 ('What it is', ['A [sonata|sonata] is a piece in several parts. Each part is a [movement|movement].',
                 'This [rondo|rondo] is the third and last movement.'],
  'Sonata in C, K. 545: three movements; this is the third, Rondo, Allegretto, 2/4, 73 bars in the 1878 score (#M6).'),
 ('Its style', ['Mozart lived in the [classical|Classical] time of music.',
                'Music from that time likes a clear tune on top.',
                'Its musical sentences are short and tidy.'],
  'Classical period, about 1750-1820 (#P1). In this rondo: four-bar phrases that ask and answer; the tune over a simple accompaniment; clear keys and clear returns; contrast between short and smooth notes, soft and loud (#M6, #M7, #M8).'),
 ('Its plan', ['One tune, A, keeps coming home.',
               'In between come visits: B in G major, C in A minor.',
               'The plan is A B A C A, then an ending, the [coda|coda].'],
  'A: upbeat-bar 8 (repeated); B: bar 8-20 (G major); A: bar 20-28; C: bar 28-52 (A minor, through D minor); A: bar 52-60; coda: bar 60-73 (#M6).'),
 ('At the piano', ['Play dots short and light. Play curved lines smooth.',
                   'Keep the left hand quieter than the tune.',
                   'Count two beats in a bar. Keep the fast notes even.'],
  '[allegretto|Allegretto]: fairly fast, a little slower than allegro. 2/4: two crotchet beats in a bar; count the upbeat. Staccato against slurs; the left hand below the tune; even semiquavers in the runs, with the same fingering every time.'),
]

# New cards (the others come from terms.py); plain words first ('kid'), the fuller line in 'what'
NEW_TERMS = {
 'chord': dict(name='Chord', kid='Two or more notes played at the same time.',
               what='Notes sounded together; most chords here are built from every other note (C-E-G).',
               src='the 1878 score (bars 1-2: two-note chords in both hands)', piece=(0, bb(2)), where='The first notes of the piece'),
 'bar': dict(name='Bar', kid='Music is cut into small equal boxes, called bars. Here each bar has two beats.',
             what='A measure: the notes between two bar lines. 2/4 puts two crotchet beats in each bar.',
             src='the 1878 score: 2/4, 73 bars (source list M6)', piece=(1, bb(3)), where='Bar 1 starts after the two upbeat chords'),
 'alberti': dict(name='Alberti bass', kid='A rocking left-hand pattern: low, high, middle, high.',
                 what='A broken-chord accompaniment that plays the lowest, the highest, the middle and the highest note of a chord in turn (C-G-E-G). Named after Domenico Alberti, who used it a lot.',
                 src='bars 8-11 and 60-67 of the 1878 score', piece=(bb(8, 2), bb(10, 2)), where='Bars 8-11, the left hand'),
 'cadence': dict(name='Cadence', kid='The way a phrase lands at its end, like a full stop.',
                 what='The chords that close a phrase. Ending on the home chord (here G7 to C) sounds finished; stopping on another chord sounds open, like a question.',
                 src='bars 7-8 and 4 of the 1878 score', piece=(bb(7), bb(8, 2)), where='Bars 7-8: G7, then C'),
 'key': dict(name='Key', kid='The home note of the music, and the notes that belong with it.',
             what='The scale a passage is built on. Its first note is the home note (the tonic); the music sounds settled when it lands there.',
             src='Piano Butler sheet “Signs” (key signature); #M6', piece=None, where='C major at the start; G major in B; A minor in C'),
 'major': dict(name='Major', kid='One of the two main kinds of key. It often sounds bright.',
               what='A key built on the major scale: tone, tone, semitone, tone, tone, tone, semitone.',
               src='Piano Butler Learn, S1 (major scales)', piece=None, where='C major and G major in this piece'),
 'minor': dict(name='Minor', kid='The other main kind of key. It often sounds sadder or more serious.',
               what='A key built on a minor scale; in A minor the G is often raised to G♯.',
               src='Piano Butler Learn, S2 (minor scales); #M6', piece=(bb(28, 2), bb(30, 2)), where='A minor in part C, from bar 28'),
 'scale': dict(name='Scale', kid='Notes going up or down step by step.',
               what='A row of notes in step order, from one note to the same note higher or lower.',
               src='Piano Butler Learn, S1', piece=(bb(16, 2), bb(19)), where='Bars 16-18, climbing'),
 'chromatic': dict(name='Chromatic', kid='Moving by the smallest steps, a semitone at a time.',
                   what='Using semitones in a row, including notes outside the key (here A, A♭, G, F♯, F).',
                   src='bar 19 of the 1878 score; tone / semitone: Piano Butler app', piece=(bb(19), bb(20, 2)), where='Bar 19'),
 'arpeggio': dict(name='Arpeggio', kid='The notes of a chord played one at a time.',
                  what='A broken chord spread over a wide range, up or down.',
                  src='bars 36-39 of the 1878 score', piece=(bb(36), bb(40)), where='Bars 36-39'),
}

# ---- page parameters (16 Dec 2026: the generator takes the piece as a module; text moved here unchanged) ----
BPB, PICK = 2, 1                      # two crotchet beats a bar; one beat of upbeat before bar 1
NOTES_FILE = 'rondo/notes.json'
PADS = ((46, 27), (36, 20))           # p. 180: keep 'Allegretto.', not 'RONDO.'; above the plate line; p. 181: not the page number
HOLDS = [(bb(52), 2)]                 # the rest under the pause in bar 52 lasts 1 + 2 beats
HEARD = [(0, REPEAT[1]), (0, REPEAT[1]), (REPEAT[1], END)]   # the first A twice, then the rest
RULER = [1, 20, 40, 60, 73]
PAGE = dict(
 held_note='THE MODEL piece analysis (16 Dec 2026, Director\'s note 16 Dec 00:37)',
 title='Mozart: Rondo from Sonata in C K. 545 — analysis, piece by piece, with score and sound',
 desc='Mozart’s Rondo from the Sonata in C, K. 545, piece by piece: each part on the 1878 score, played and lit as you listen, explained in plain words, then the whole piece on one map.',
 period_term='classical', period='Classical', h1='Rondo from the Sonata in C, K. 545', by='Wolfgang Amadeus Mozart (1756-1791)',
 lead='A tune that keeps running home.',
 listen_sub='The Butler and Clara play the tune and talk you through it, in three short parts.',
 pieces_intro='Fourteen small pieces, in order. Press ▶ to hear one: its bars light up on the score, and the picture below moves with the sound.',
 whole_btn='▶ Play the whole Rondo', home='A',
 map_note='The map runs in the order you hear it. The boxes 1 to 14 are the pieces above. The small numbers along the bottom are bar numbers. The score has 73 bars, but you hear 81: the first 8 bars are played twice (the repeat), so bar 1 shows twice. Tap a part or a box to go to its piece.',
 whole_shows='The tune keeps coming home to C major. Each time, it has just been away: to G major, then to A minor. Those visits are what make coming home feel like home.',
 always_cards=['sonata', 'movement', 'rondo', 'coda', 'classical', 'mozartlist', 'allegretto', 'key', 'major', 'minor', 'alberti', 'cadence', 'scale', 'chromatic', 'arpeggio'],
 qs=[('What is a rondo? Show it in this piece.', ['One tune keeps coming home, with other music in between.', 'Here: A, B, A, C, A, then the coda. The tune is A.']),
     ('Where does the music visit other keys?', ['B visits G major (bars 8-20).', 'C visits A minor (bars 28-52), passing through D minor.']),
     ('Mozart called it a sonata “for beginners”. Is it easy?', ['Those are his own words, in his list of works (June 1788).', 'The notes lie well under the hands. The hard part is evenness: steady fast notes, light dots, a quiet left hand.'])],
 credit_html=f'''<p>The score is the public-domain 1878 edition: Mozarts Werke, Serie 20 (Breitkopf &amp; Härtel), pp. 180-181, from the scan at IMSLP (#56442, PDF scanned by PL-LZu; Public Domain).</p>
<p><a href="media/{SLUG}/score-{SLUG}.pdf">Download the score (PDF)</a> · <a href="media/{SLUG}/score-{SLUG}-notes.pdf">With our bar numbers (PDF)</a></p>
<p>The sound: we typed every note of that edition ourselves, bar by bar, and checked it against the scan. The page plays those notes with our piano samples. Tempo: {TEMPO} beats a minute (the score asks only for Allegretto). The Butler and Clara are computer voices.</p>''')
