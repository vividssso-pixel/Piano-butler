"""Debussy, Clair de lune (Suite bergamasque, 3rd piece) on THE MODEL (MODEL.md), nightly rooms run 16 Dec 2026
(her yes 16 Dec 16:20-16:21: "리듬설명도 곁들면 좋을 듯. 리듬이 어렵게 보일 수 있으니"). Built by debussy_page.py /
debussy_practice.py / debussy_audio.py. Everything the reader sees and hears comes from this file and from the score
data in debussy/score/ (our engraving source clair.ly, checked against the 1905 Fromont first edition; notes.json,
pedal.json, tempo.json, rhythm.json, counting.md). Until those exist the build uses debussy/prov/ (part B's provisional
set made from the Mutopia encoding of the same edition), and every page says so in a comment.

Times are in dotted-crotchet beats of the score: three in a 9/8 bar, bar 1 starts at beat 0, bar b at 3 * (b - 1).
Markup: [key|words] opens the term card `key`. #D1 etc. are SOURCES.md rows; cite.py turns them into the real source's
name on the page and lists them under Sources (never a code on the page). Plain words (fun rule, her 15 Dec 23:31):
about 12 words a sentence, one idea each, every music word a card; 'more' is the fold for adults.
"""
import os, json

def bb(b, beat=1):
    """Score beat of bar b (1-72), big beat 1-3."""
    return 3 * (b - 1) + (beat - 1)

SLUG = 'debussy-clair-de-lune'
HERE = os.path.dirname(os.path.abspath(__file__))
_SC = os.path.join(HERE, 'debussy', 'score')
_FULL = all(os.path.exists(os.path.join(_SC, f)) for f in ('clair.ly', 'notes.json', 'pedal.json', 'tempo.json', 'tempo-steady.json', 'rhythm.json'))
DATA = os.environ.get('PB_CDL_DATA') or (_SC if _FULL else os.path.join(HERE, 'debussy', 'prov'))
PROVISIONAL = os.path.basename(DATA.rstrip('/')) == 'prov'
END = bb(73)          # 72 bars of 9/8 (#D1)
SLOW = 0.6
BPB = 3               # big beats in a bar
def J(name):
    p = os.path.join(DATA, name)
    return json.load(open(p)) if os.path.exists(p) else None
TEMPO = J('tempo.json'); STEADY = J('tempo-steady.json'); PEDAL = J('pedal.json'); RHYTHM = J('rhythm.json')
BASE = TEMPO['base_bpm']

KEYS = {'Db': ('D-flat major (five flats)', '#dfe1f4'), 'Csm': ('four sharps', '#f4d3da')}

# Sections: our reading of the notes (debussy/score/notes.json): bars 51-58 bring back the opening's tune over
# flowing notes, bars 59-62 are bars 9-12 again note for note, bar 66 brings back the flowing figure of bar 27.
SECTIONS = [  # (label, start, end, key, plain name)
 ('A', 0, bb(15), 'Db', 'The floating tune'),
 ('A′', bb(15), bb(27), 'Db', 'The tune in chords, climbing'),
 ('B', bb(27), bb(43), 'Db', 'The water flows'),
 ('C', bb(43), bb(51), 'Db', 'Calm'),
 ('A', bb(51), bb(66), 'Db', 'The tune comes home'),
 ('Coda', bb(66), END, 'Db', 'Fading away'),
]
KEYSPANS = [(0, bb(37), 'Db'), (bb(37), bb(43), 'Csm'), (bb(43), END, 'Db')]
MOMENTS = [  # (beat, label, what)
 (bb(15), 'rubato', 'Tempo rubato: the time may stretch a little.'),
 (bb(25), 'top', 'The top of the climb: big rolled chords.'),
 (bb(41), 'f', 'The loudest moment of the piece.'),
 (bb(51), 'home', 'The opening tune comes home.'),
 (bb(66), 'morendo', 'Dying away, to the end.'),
]

PIECES = [
 dict(id='p1', sec='A', title='The tune floats down', s=0, e=bb(5), bars='bars 1-4',
  goal='The tune starts just after the beat, so it seems to float.',
  words=['[andante|Andante]: at a walking pace. Very soft: [pp|pp] and [consordina|con sordina].', 'First a short rest. Then the first notes come in, just after the beat.',
         'A [tie|tie] holds them over the next beat. Nothing new is played on it.',
         'Some later notes do start on a beat. But the beat never feels heavy. The tune seems to float.'],
  more='9/8 (#D1): three dotted-crotchet beats a bar. Bar 1 opens with a quaver rest; the left hand’s F-A♭ enters on the second quaver and the right hand’s F-A♭ on the third, tied over beat 2 (syncopation: nothing is struck on beat 2). D♭-F then comes ON beat 3 and is tied over the bar line into bar 2, where C-E♭ comes on beat 2. Bar 3 has two duplets (two quavers in the time of three). con sordina and pp under bar 1 (#D1).',
  terms=['pp', 'tie', 'syncopation', 'consordina', 'andante', 'ninee'], pic='roll'),
 dict(id='p2', sec='A', title='The tune goes lower', s=bb(5), e=bb(9), bars='bars 5-8',
  goal='The same floating tune goes on, lower, over slow chords.',
  words=['The tune keeps floating, a little lower now.',
         'Under it, the left hand plays slow, quiet [chord|chords].',
         'Here the tune moves mostly in small, even notes, three to a big beat.'],
  more='Bars 5-8 continue the line downwards in the same rhythm of tied notes, with a second voice in the right hand and held chords in the left hand (#D1).',
  terms=['chord', 'tie'], pic='roll'),
 dict(id='p3', sec='A', title='The first tune, fuller', s=bb(9), e=bb(11), bars='bars 9-10',
  goal='The first tune comes back, now with a deep bass and fuller chords.',
  words=['The first tune comes back, with a deep bass under it.',
         'Then both hands fill in rich chords. It glows.'],
  more='Bar 9 brings back the opening thirds (F-A♭, then D♭-F) at the same height as bar 1, now entering on beat 2, over a deep D♭ bass on the downbeat, with the left hand doubling the thirds below; bar 10 adds full chords in both hands (#D1).',
  terms=['chord', 'tie'], pic='roll'),
 dict(id='p4', sec='A', title='A soft landing', s=bb(11), e=bb(15), bars='bars 11-14',
  goal='Part A swells a little, then sinks to a soft landing.',
  words=['The tune swells a little, then gets softer again: look for the [hairpin|long wedges].',
         'It sinks down slowly and comes to rest.'],
  more='Hairpins in bars 13-14 (#D1): a small swell and a fall; the phrase settles at the end of bar 14, closing the first section.',
  terms=['hairpin', 'duplet'], pic='roll'),
 dict(id='p5', sec='A′', title='The tune in chords', s=bb(15), e=bb(19), bars='bars 15-18',
  goal='Now the tune is played in thick chords, and the time may bend.',
  words=['Now the tune is played as thick chords, still very soft.',
         'Debussy writes [temporubato|Tempo rubato]: you may [rubato|stretch the time] a little.',
         'It starts with a [duplet|duplet]: a rest and a chord, two even steps in the time of three.'],
  more='Tempo rubato at bar 15 (#D1). The melody moves in chords in both hands, with tenuto lines in bars 15-16; bar 15 opens with a duplet (a quaver rest and a chord, two even quavers in the time of three) (#D1).',
  terms=['temporubato', 'rubato', 'duplet', 'chord'], pic='roll'),
 dict(id='p6', sec='A′', title='Little by little, louder', s=bb(19), e=bb(23), bars='bars 19-22',
  goal='Little by little the music gets louder and livelier.',
  words=['Debussy writes [anime|peu à peu cresc. et animé]: little by little, louder and livelier.',
         'Listen for six notes spread evenly over a whole bar.',
         'Then a bar of chords, three in each beat.'],
  more='Bars 19 and 21: a group of six quavers spread over the whole bar (Fromont prints a 6-note group; Schirmer prints them as duplets) against the 9/8 pulse; bars 20 and 22: repeated quaver chords, three a beat (#D1).',
  terms=['anime', 'cresc', 'compound'], pic='roll'),
 dict(id='p7', sec='A′', title='The top, then quiet', s=bb(23), e=bb(27), bars='bars 23-26',
  goal='The climb reaches the top with big rolled chords, then fades.',
  words=['The climb goes on, higher and higher. An 8 with a dotted line means: play one [octave|octave] higher.',
         'At the top: big [rolled|rolled chords], with a wavy line before each one.',
         'A wavy line before a chord means: play its notes one after another, very fast, from the bottom up (arpeggiato).',
         'Then the words [dim|dim. molto]: get much softer.'],
  more='Bars 25-26: arpeggiated chords (wavy lines) under an octave sign, marked dim. molto (#D1).',
  terms=['rolled', 'dim', 'octave'], pic='roll'),
 dict(id='p8', sec='B', title='The water starts to flow', s=bb(27), e=bb(31), bars='bars 27-30',
  goal='The left hand starts flowing notes, like water, under a slow tune.',
  words=['[unpocomosso|un poco mosso]: a little more moving.',
         'The left hand runs up in fast notes, six in each beat.',
         'Those notes are a chord, one note at a time: an [arpeggio|arpeggio].',
         'Above them, the right hand sings long, slow notes.'],
  more='From bar 27 (#D1): un poco mosso, pp; left-hand semiquaver arpeggios, six to each dotted-crotchet beat, under a melody in long values.',
  terms=['unpocomosso', 'arpeggio', 'pedal', 'pp'], pic='roll'),
 dict(id='p9', sec='B', title='The tune over the water', s=bb(31), e=bb(35), bars='bars 31-34',
  goal='The slow tune sings on top while the water keeps flowing.',
  words=['The water keeps flowing below.',
         'The tune on top climbs, slowly, to a high note.'],
  more='Bars 31-34 (#D1): the arpeggios continue; bars 31-32 repeat a bar; the melody rises to the B♭ of bar 34.',
  terms=['arpeggio', 'pedal'], pic='roll'),
 dict(id='p10', sec='B', title='Growing', s=bb(35), e=bb(37), bars='bars 35-36',
  goal='The music grows louder, ready for a new key.',
  words=['[cresc|cresc.]: louder, little by little.',
         'At the end of bar 36, four sharps appear. A new [keysig|key signature].'],
  more='cresc. in bar 35; the key signature changes to four sharps at the end of bar 36 (#D1).',
  terms=['cresc', 'keysig'], pic='roll'),
 dict(id='p11', sec='B', title='A new colour', s=bb(37), e=bb(41), bars='bars 37-40',
  goal='Four sharps appear: a new key, a new colour, livelier and louder.',
  words=['[enanimant|En animant]: getting livelier.',
         'Four sharps appear in the [keysig|key signature]: a new key, a new colour.',
         'Four sharps can mean [csminor|C-sharp minor] or E major. The music moves between such colours here.',
         '[cresc|più cresc.]: louder still.'],
  more='En animant, più cresc. at bar 37; a key signature of four sharps (C♯ minor or E major) for bars 37-42 (#D1). The harmony moves through several keys here (bar 41 is built on F♯); the page names only the key signature.',
  terms=['enanimant', 'csminor', 'keysig', 'cresc'], pic='roll'),
 dict(id='p12', sec='B', title='The loudest moment', s=bb(41), e=bb(43), bars='bars 41-42',
  goal='This is the loudest moment; then it calms down.',
  words=['[f|f]: loud. This is the loudest moment of the piece.',
         'Then [dim|dim.]: softer, step by step.'],
  more='f in bar 41, dim. in bar 42 (#D1); the four flats... five flats return at bar 43.',
  terms=['f', 'dim'], pic='roll'),
 dict(id='p13', sec='C', title='Calm', s=bb(43), e=bb(47), bars='bars 43-46',
  goal='Back to D-flat: calm, with a gently rocking left hand.',
  words=['[calmato|Calmato]: calm. Back to the [dflat|five flats] of the start.',
         'The left hand rocks gently in fast, even notes.',
         'Slow, soft chords move above it.'],
  more='Calmato, pp, key signature of D♭ major again (#D1); left-hand semiquavers, six a beat, under slow right-hand chords.',
  terms=['calmato', 'dflat', 'keysig'], pic='roll'),
 dict(id='p14', sec='C', title='Rippling up', s=bb(47), e=bb(51), bars='bars 47-50',
  goal='Ripples rise up the piano and lead the way home.',
  words=['The right hand ripples round and round.',
         'Then the flowing notes sweep up, higher and higher.',
         'Where is it going? Listen to the next piece.'],
  more='Bars 47-48: right-hand semiquaver figures; bars 49-50: left-hand arpeggios rising high, leading to bar 51 (#D1).',
  terms=['arpeggio'], pic='roll'),
 dict(id='p15', sec='A', title='The tune comes home', s=bb(51), e=bb(55), bars='bars 51-54',
  goal='The floating tune of the start comes back, over flowing notes.',
  words=['[atempo|a Tempo 1°]: back to the first speed.',
         'Hear it? The floating tune from the start!',
         'Now the flowing notes of the middle run underneath. [ppp|ppp]: softer than ever.'],
  more='a Tempo 1°, ppp (#D1): the opening melody in thirds returns (rhythm shifted: it enters after a dotted-crotchet rest), over left-hand semiquaver arpeggios.',
  terms=['atempo', 'ppp', 'arpeggio'], pic='roll'),
 dict(id='p16', sec='A', title='Home, and floating on', s=bb(55), e=bb(59), bars='bars 55-58',
  goal='The tune keeps floating on, with soft rolled chords below.',
  words=['The tune floats on, high and soft.',
         'Below it, soft [rolled|rolled chords] and flowing notes.'],
  more='Bars 55-58 (#D1): the melody continues in thirds and sixths; rolled chords in the left hand in bars 55 and 57.',
  terms=['rolled', 'arpeggio', 'tie'], pic='roll'),
 dict(id='p17', sec='A', title='High up, as before', s=bb(59), e=bb(63), bars='bars 59-62',
  goal='These bars are almost bars 9-12 again: music you have heard comes back.',
  words=['Listen: you have heard this before.',
         'These bars are almost the same as bars 9 to 12.'],
  more='Bars 59-60 have the right-hand notes of bars 9-10 exactly; bars 61-62 differ from 11-12 by a note or two (#D1, our comparison of the notes).',
  terms=['chord'], pic='roll'),
 dict(id='p18', sec='A', title='A new landing', s=bb(63), e=bb(66), bars='bars 63-65',
  goal='This time the tune lands in a new, softer way.',
  words=['This time the tune lands in a new way.',
         'Long, low notes hold it up from below.'],
  more='Bars 63-65 (#D1): a new close, over low held notes in the left hand.',
  terms=['tie'], pic='roll'),
 dict(id='p19', sec='Coda', title='Fading away', s=bb(66), e=END, bars='bars 66-72',
  goal='The flowing notes come back and the piece fades to nothing.',
  words=['This is the [coda|coda], the ending. [morendo|morendo jusqu’à la fin]: dying away, to the end.',
         'The flowing notes of the middle part come back, very soft.',
         'One last soft [rolled|rolled chord], and the moonlight is gone.'],
  more='pp, morendo jusqu’à la fin at bar 66 (#D1); the left-hand arpeggio figure of bar 27 returns; the piece ends on two arpeggiated D♭ chords in bars 71-72... (#D1).',
  terms=['morendo', 'pp', 'arpeggio', 'rolled', 'coda'], pic='roll'),
]
PIECES[11]['more'] = 'f in bar 41, dim. in bar 42 (#D1); the five flats of D♭ major return at bar 43.'
PIECES[18]['more'] = 'pp, morendo jusqu’à la fin at bar 66 (#D1); the left-hand arpeggio figure of bar 27 returns; the piece ends on one rolled D♭ major chord in both hands (#D1).'

# PRACTICE in PHRASES: the pieces above are already one phrase or one gesture each (they start and end at bar lines:
# every phrase here begins after the beat inside its first bar and its last note is held to the bar line), except the
# coda, which is split where the flowing figure changes (bar 69).
PHRASES = [dict(id=p['id'], piece=p['id'], s=p['s'], e=p['e']) for p in PIECES[:-1]] + [
 dict(id='p19', piece='p19', s=bb(66), e=bb(69)), dict(id='p19b', piece='p19', s=bb(69), e=END)]
_PT = {}
for _p in PHRASES: _PT.setdefault(_p['piece'], []).append(_p)
for _k, _l in _PT.items():
    _t = next(x['title'] for x in PIECES if x['id'] == _k)
    for _i, _p in enumerate(_l): _p['title'] = _t if len(_l) == 1 else f'{_t} ({_i + 1} of {len(_l)})'
assert PHRASES[0]['s'] == 0 and PHRASES[-1]['e'] == END and all(a['e'] == b['s'] for a, b in zip(PHRASES, PHRASES[1:]))
assert PIECES[0]['s'] == 0 and PIECES[-1]['e'] == END and all(a['e'] == b['s'] for a, b in zip(PIECES, PIECES[1:]))

# THE RHYTHM LAYER (her 16:20): four parts, one goal each. Spans from rhythm.json (part A) or the provisional set.
RH = RHYTHM or {}
def _span(k, s, e):
    """the example span of part k: part A's rhythm.json gives 'examples' as [first bar, last bar] (the first one is used;
    for compound time its 'plainest' bar 20, a quaver rest then quaver chords in threes, fits the three-cell grid best);
    the provisional set gives s / e in beats."""
    v = RH.get(k) or {}
    if 's' in v: return (v['s'], v['e'])
    if k == 'compound':
        for x in v.get('plainest', []):
            if x.get('bars') == [20]: return (bb(20), bb(21))
    if v.get('examples'):
        a, z = v['examples'][0]; return (bb(a), bb(z + 1))
    return (s, e)
RHYTHM_PARTS = [
 dict(id='r1', key='compound', title='Three big beats, each made of three', span=_span('compound', bb(20), bb(21)), cells=3,
  goal='9/8 means three big beats in a bar, and each big beat holds three small ones.',
  words=['The time signature says [ninee|9/8]. Nine small notes fit in a bar.',
         'But we feel them in threes: three [dottedbeat|big beats], each made of three.',
         'This is called [compound|compound time]. Watch the grid: three big columns, three cells in each.'],
  terms=['ninee', 'compound', 'dottedbeat']),
 dict(id='r2', key='floating', title='The floating tune', span=_span('floating', 0, bb(3)), cells=3,
  goal='The first notes start after the beat and are held across the next one, so the tune floats.',
  words=['Count the big beats. Now watch where the tune’s first notes start.',
         'They start just after beat 1. Then a [tie|tie] holds them right over beat 2.',
         'A note that starts off the beat and is held over it is a [syncopation|syncopation].',
         'Later notes do start on a beat, like beat 3. But they are held too, so the tune floats on.'],
  terms=['tie', 'syncopation']),
 dict(id='r3', key='duplets', title='Two in the time of three', span=_span('duplets', bb(3), bb(4)), cells=6,
  goal='A duplet puts two even notes where three would normally fit.',
  words=['Usually a big beat holds three small notes, like beat 1 here.',
         'On beats 2 and 3, Debussy puts just two notes, evenly spaced. That is a [duplet|duplet].',
         'The first note is on the beat. The second comes exactly halfway: count “and”.'],
  terms=['duplet']),
 dict(id='r4', key='arpeggio', title='The flowing arpeggios', span=_span('arpeggio', bb(27), bb(29)), cells=6,
  goal='In the middle, the left hand plays six quick notes in each big beat.',
  words=['In the middle part, the left hand flows.',
         'Six quick notes fill each big beat: two for each small beat.',
         'They are the notes of a chord, one at a time: an [arpeggio|arpeggio].'],
  terms=['arpeggio']),
]
for _r in RHYTHM_PARTS:
    if RH.get(_r['key'], {}).get('cells'): _r['cells'] = RH[_r['key']]['cells']

# her counting words (counting.md, from her Handbook's rhythm chapters, part A). None until it exists: the page shows a
# TODO line and no words are invented.
# From counting.md (part A, 16 Dec): the Handbook (pp. 51-52) counts compound quavers "1 & a, 2 & a" ("&" as printed;
# read "and"); for 9/8 that is "1 & a 2 & a 3 & a" (part A marks the 9/8 extension a proposal for her yes). The Handbook
# has no words for duplets or for six semiquavers in a beat, so the six-cell grids show the same quaver words on every
# other cell and a dot between: nothing is invented.
_CM = os.path.join(DATA, 'counting.md')
_F3 = ['1', '+', 'a', '2', '+', 'a', '3', '+', 'a']                       # at speed: the three big beats, "+" said "and"
_S3 = [str(k) for k in range(1, 10)]                                    # slowly: every small beat, 1 to 9
def _six(w): return [x for v in w for x in (v, '·')]                    # six-cell grids: a word on every other cell
# per rhythm part and speed: the word under each cell of one bar. Bar 3 (duplets): beat 1 three quavers; beats 2 and 3 two
# even notes, the second exactly halfway ("+" there, as the text says: count "and").
COUNT = {'fast': {'r1': _F3, 'r2': _F3, 'r4': _six(_F3),
                  'r3': _six(_F3[:3]) + ['2', '·', '·', '+', '·', '·', '3', '·', '·', '+', '·', '·']},
         'slow': {'r1': _S3, 'r2': _S3, 'r3': _six(_S3), 'r4': _six(_S3)}}
COUNT_NOTE = 'Slowly, count every small beat. At speed, count the three big beats. Say “and” for +.'

KNOW = [
 ('Who and when', ['Claude Debussy wrote it. He lived from 1862 to 1918.',
                   'He began the set of pieces about 1890. It was printed in 1905, fifteen years later.',
                   'At first it had another name: “Promenade sentimentale”, a sentimental walk.'],
  'Debussy lived from 1862 to 1918 (#D6). Lesure: Debussy dated the suite 1890 on the galley proofs; the final version went to Fromont in April 1905 and was printed in June 1905, plate E. 1404 F.; the third piece was first entitled “Promenade sentimentale” (#D4, #D1). When Clair de lune itself, as distinct from the suite, was written, and how much of the first version was kept: not known (#D4).'),
 ('What it is', ['A piece for piano, called [clair|Clair de lune]: French for moonlight.',
                 'It is the third of four pieces in a set called Suite bergamasque.',
                 'It is often linked with poems by Paul Verlaine.'],
  'Suite bergamasque: Prélude, Menuet, Clair de lune, Passepied (#D1). The usual view links the suite with Verlaine’s poems, Fêtes galantes (1869); one of them is called “Clair de lune”, and its second line has “masques et bergamasques”: people in masks dancing bergamasques. Another idea, more recent, points to Albert Giraud’s Pierrot lunaire (1884) instead (#D4, #D5).'),
 ('How it moves', ['It is in [ninee|9/8]: three big beats in each bar.',
                   'The tune often starts just after the beat, so it seems to float.',
                   'In the middle, flowing notes run like water.'],
  'D♭ major, 9/8, 72 bars; a C♯ minor key signature in bars 37-42 (#D1). Syncopated, tied melody in the outer sections; left-hand semiquaver arpeggios, six to a big beat, in bars 27-42 and 66-71 (#D1).'),
 ('At the piano', ['Count three big beats, even when the tune floats.',
                   'Keep it very soft: most of it is [pp|pp] or softer.',
                   'Hold the [pedal|sustain pedal] so the sound rings, and change it cleanly.'],
  'Dynamics: pp at the start, ppp at bar 51, pp again at bars 59 and 66, f only at bar 41 (#D1). The first edition prints no metronome number and no pedal marks (#D1): the speed and the pedalling you hear on this page are our suggestion.'),
]

def T(name, kid, what, src, where, piece=None, other=''):
    return dict(name=name, kid=kid, what=what, src=src, where=where, piece=piece, other=other)
NEW_TERMS = {
 'compound': T('Compound time', 'Time where each big beat splits into three small beats.',
   'A metre whose beat is a dotted note, divided into three: 6/8, 9/8, 12/8.', 'Piano Butler Learn (time signatures); #D1: 9/8', 'The whole piece is in 9/8', (bb(20), bb(21))),
 'ninee': T('Nine-eight (9/8)', 'Nine quavers in a bar, felt as three big beats of three.',
   'Time signature 9/8: three dotted-crotchet beats in a bar, each divided into three quavers.', '#D1', 'At the start of the piece, and every bar', (0, bb(2))),
 'dottedbeat': T('Dotted crotchet beat', 'The big beat here is a crotchet with a dot: three quavers long.',
   'In compound time the beat is a dotted crotchet (crotchet + quaver = three quavers).', 'Piano Butler Learn (note values)', 'Every big beat of the piece', (bb(20), bb(21))),
 'tie': T('Tie', 'A curved line joining two same notes: play once, hold for both.',
   'A tie joins two notes of the same pitch: the second is not played again; their lengths add up.', 'Piano Butler Learn (ties and slurs)', 'The tune in bars 1-8', (0, bb(3))),
 'syncopation': T('Syncopation', 'A note that starts off the beat and is held over it.',
   'Accent or onset placed between beats, often held across the next beat, so the beat is felt less.', 'Piano Butler Learn (rhythm)', 'The tune in bars 1-4', (0, bb(3))),
 'duplet': T('Duplet', 'Two even notes in the time of three. The first is on the beat, the second exactly halfway.',
   'Two notes of equal length occupying the time normally divided into three (marked 2), common in compound time.', '#D1: bars 3, 8, 13-18 and later; bars 19, 21, 23 are a 6-note group over the whole bar instead', 'Bars 3, 8, 13-18, 30, 33, 41, 53, 58, 65', (bb(3), bb(4))),
 'rubato': T('Rubato', 'Stretching the time a little, then catching up.',
   'Flexible tempo: some notes a little longer, others a little shorter, around a steady pulse.', 'Piano Butler Learn (tempo words)', 'From bar 15 (Tempo rubato); the whole piece is played with some', (bb(15), bb(17))),
 'temporubato': T('Tempo rubato', 'Words over bar 15: the time may bend a little.',
   'Tempo rubato: “robbed time”, a flexible tempo.', '#D1, bar 15', 'Bar 15', (bb(15), bb(17))),
 'arpeggio': T('Arpeggio', 'The notes of a chord played one at a time, not together.',
   'A broken chord: its notes one after another. A rolled chord (a wavy line before it) is the quickest kind.', '#D1: bars 27-42 (left hand)', 'Bars 27-42 and 66-71', (bb(27), bb(29))),
 'rolled': T('Rolled chord (arpeggiato)', 'A wavy line before a chord means: play its notes one after another, very fast, from the bottom up (arpeggiato).',
   'Arpeggiato: the chord is spread from its lowest note to its highest, quickly; the notes are held. On this page every chord with a wavy line sounds rolled, and its notes light one after another.', '#D1: wavy lines in bars 25-26 (both hands), 55 and 57 (left hand), 72 (both hands)', 'Bars 25-26, 55, 57 and 72', (bb(25), bb(27)), other='arpeggiated chord, spread chord'),
 'pedal': T('Sustain pedal', 'The right-hand pedal: notes keep ringing after you let go.',
   'The damper pedal lifts all the dampers, so strings keep sounding until the pedal is released.', 'Piano Butler Learn (the pedals); the first edition prints no pedal marks (#D1)', 'Everywhere here: our suggestion, as you hear on this page', (bb(27), bb(29))),
 'pp': T('pp (pianissimo)', 'Very soft.', 'pp = pianissimo, very soft.', '#D1, bar 1', 'Bars 1, 15, 27, 43, 59 and 66', (0, bb(3))),
 'ppp': T('ppp', 'Softer still: as soft as you can.', 'ppp = pianississimo, extremely soft.', '#D1, bar 51', 'Bar 51: the softest mark of the piece', (bb(51), bb(53))),
 'f': T('f (forte)', 'Loud.', 'f = forte, loud.', '#D1, bar 41', 'Bar 41: the only f of the piece', (bb(41), bb(42))),
 'cresc': T('cresc.', 'Get louder, little by little.', 'crescendo: gradually louder.', '#D1, bars 19, 35, 37', 'Bars 19-24, 35-40', (bb(35), bb(37))),
 'dim': T('dim. (diminuendo)', 'Get softer, little by little.', 'diminuendo: gradually softer. molto = very much.', '#D1, bars 25 and 42', 'Bars 25-26 (dim. molto), bar 42', (bb(25), bb(27))),
 'hairpin': T('Hairpin', 'A long wedge: opening means louder, closing means softer.',
   'Crescendo and diminuendo signs.', '#D1, bars 13-14', 'Bars 13-14', (bb(13), bb(15))),
 'consordina': T('con sordina', 'Words under the first bar. In Italian they mean “with the mute”: play it muted, very softly.',
   'Italian: with the mute. Exactly what Debussy wanted the pianist to do here is not known from our sources.', '#D1, bar 1', 'Under bar 1', (0, bb(2))),
 'andante': T('Andante', 'At a walking pace.', 'Andante: at a walking pace. Here: “Andante très expressif”, very expressive.', '#D1, bar 1', 'Over bar 1', (0, bb(3))),
 'anime': T('animé', 'Livelier: moving on a little.', 'peu à peu cresc. et animé: little by little, louder and livelier (French).', '#D1, bar 19', 'Bar 19', (bb(19), bb(21))),
 'enanimant': T('En animant', 'Getting livelier.', 'En animant (French): becoming more animated.', '#D1, bar 37', 'Bar 37', (bb(37), bb(39))),
 'unpocomosso': T('un poco mosso', 'A little more moving.', 'un poco mosso (Italian): a little more moving, a little faster.', '#D1, bar 27', 'Bar 27', (bb(27), bb(29))),
 'calmato': T('Calmato', 'Calm.', 'Calmato (Italian): calmed, quiet.', '#D1, bar 43', 'Bar 43', (bb(43), bb(45))),
 'morendo': T('morendo', 'Dying away: softer and slower, to nothing.', 'morendo jusqu’à la fin: dying away to the end.', '#D1, bar 66', 'Bar 66 to the end', (bb(66), bb(69))),
 'atempo': T('a Tempo', 'Back to the speed from before.', 'a Tempo 1° (primo): back to the first tempo.', '#D1, bar 51', 'Bar 51', (bb(51), bb(53))),
 'keysig': T('Key signature', 'The flats or sharps at the start of each line. They count for the whole piece, until they change.',
   'The sharps or flats after the clef, valid for every note of that letter until changed.', 'Piano Butler Learn (key signatures)', 'Five flats at the start; four sharps in bars 37-42', None),
 'dflat': T('D-flat major', 'The home key of this piece. It has five flats.',
   'D♭ major: key signature B♭, E♭, A♭, D♭, G♭.', '#D1', 'Bars 1-36 and 43-72', None),
 'csminor': T('Four sharps (C-sharp minor or E major)', 'Four sharps in the key signature: the sign of C-sharp minor, or of E major.',
   'Key signature F♯, C♯, G♯, D♯: shared by C♯ minor and E major. In bars 37-42 the music moves through several keys under it.', '#D1, bars 37-42', 'Bars 37-42', (bb(37), bb(39))),
 'chord': T('Chord', 'Two or more notes played at the same time.', 'Notes sounded together.', 'Piano Butler Learn (chords)', 'Bars 9-10, both hands', (bb(9), bb(11))),
 'octave': T('Octave sign (8)', 'An 8 with a dotted line: play these notes one octave higher.',
   '8va: sound an octave above the written notes.', '#D1, bars 25-26 and 51-54', 'Bars 25-26 and 51-54', (bb(25), bb(26))),
 'coda': T('Coda', 'The ending part of a piece.', 'Coda: a closing section.', 'Piano Butler Learn (form words)', 'Bars 66-72', (bb(66), bb(69))),
 'clair': T('Clair de lune', 'French for “moonlight”. The name of this piece.', 'Clair de lune: moonlight (literally, light of the moon). Verlaine’s Fêtes galantes (1869) has a poem with the same name.', '#D1, title; #D5', 'The title', (0, bb(3))),
}
# terms always listed on the page (used in the rhythm layer, KNOW, map words)
ALWAYS = ['compound', 'ninee', 'dottedbeat', 'tie', 'syncopation', 'duplet', 'rubato', 'arpeggio', 'rolled', 'pedal', 'pp', 'ppp',
          'consordina', 'andante', 'temporubato', 'anime', 'enanimant', 'calmato', 'morendo', 'atempo', 'keysig', 'dflat', 'csminor']

TITLE = 'Debussy: Clair de lune — analysis, piece by piece, with score and sound'
DESC = 'Debussy’s Clair de lune piece by piece: each part on our own engraving, played and lit as you listen, the floating rhythm made easy, then the whole piece on one map.'
BYLINE = 'Claude Debussy (1862-1918) · the third piece of Suite bergamasque · printed in 1905'
WHOLE_LINE = 'The floating tune of the start comes home at the end, now floating over the flowing water of the middle.'
QS = [('Why does the tune seem to float?', ['It starts just after the big beat.', 'Ties hold it over the next beat, so you hardly feel the beat.']),
      ('What is 9/8?', ['Nine quavers in a bar.', 'Felt as three big beats, each made of three: compound time.']),
      ('Where does the tune come back?', ['At bar 51 (a Tempo 1°).', 'Now the flowing notes of the middle run underneath.'])]
