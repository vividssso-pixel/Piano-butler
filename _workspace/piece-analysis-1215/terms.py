"""Dictionary cards for the piece-analysis pages (16 Dec 2026 nightly; Director's note 15 Dec 23:29, her 23:26
"지그도 스토리에 나오던데 설명은 없네 아주 디테일하게"). Every term or name in a page's text or audio has a card:
what it is, its other name, metre / tempo / where it sits when that applies, a short sound where a sound can show it,
and its source. Definitions are the site's own checked reference sheets, word for word where possible:
  WH = sheet "Words for how to play" (printables/italian-music-terms.html, sheets/how-to-play.pdf)
  SG = sheet "Signs" (printables/music-signs-and-symbols.html, sheets/signs.pdf)
  OR = sheet "Ornaments" (printables/ornaments-chart.html)   KP = sheet "Kinds of pieces"
  FT = sheet "Form and texture"   RW = sheet "Rhythm words"   PE = sheet "The periods of music"
  EXP = Bach's own table of ornaments, 1720 (CCARH transcription; _workspace/period-styles/SOURCES.md)
  B1..C11, M1..M8, P1 = rows of _workspace/piece-analysis-1215/SOURCES.md; cite.py turns codes into sources' names
  on the Mozart model page (no code reaches the reader).
A sound is a list of (midi, start beat, length in beats, loudness 0-1) played at 'bpm' with the site's piano samples
(audio/piano), or {'ex': id} for one of the page's own engraved examples. A list of two sounds is a comparison."""

def seq(notes, start, step, dur=None, vel=.6):
    dur = dur or step
    return [(m, start + i * step, dur, vel) for i, m in enumerate(notes)]

C_UP = [60, 62, 64, 65, 67]
SND = {
 'triplet': [('Two to a beat', 80, seq([60, 64, 67, 72], 0, .5)), ('Three to a beat (a triplet)', 80, seq([60, 64, 67, 72, 67, 64], 0, 1 / 3))],
 'common': [('Four beats in a bar, twice', 96, [(48, b, .9, .95 if b % 4 == 0 else .45) for b in range(8)] + [(60, b, .9, .9 if b % 4 == 0 else .4) for b in range(8)])],
 'twofour': [('Two beats in a bar, four times', 96, [(48, b, .9, .95 if b % 2 == 0 else .4) for b in range(8)] + [(64, b, .9, .9 if b % 2 == 0 else .4) for b in range(8)])],
 'cut': [('Two minim beats in a bar, twice', 60, [(41, b, 1.9, .95 if b % 4 == 0 else .5) for b in range(0, 8, 2)] + [(65, b, 1.9, .9 if b % 4 == 0 else .45) for b in range(0, 8, 2)])],
 'trill': [('Trill on C, from the note above', 90, seq([74, 72] * 4, 0, .25) + [(72, 2, 1, .6)])],
 'hooktrill': [('From the note below, then the trill', 90, seq([71, 72, 74, 72, 74, 72, 74, 72], 0, .25) + [(72, 2, 1, .6)])],
 'turn': [('Turn on C: above, the note, below, the note', 80, seq([74, 72, 71, 72], 0, .25) + [(72, 1, 1, .6)])],
 'mordent': [('Mordent on C: the note, below, the note', 80, seq([72, 71], 0, .2) + [(72, .4, 1.2, .6)])],
 'staccato': [('Staccato: short and detached', 100, seq(C_UP, 0, 1, .22)), ('Legato: smoothly joined', 100, seq(C_UP, 0, 1, 1.08))],
 'legato': [('Detached', 100, seq(C_UP, 0, 1, .4)), ('Legato: smoothly joined', 100, seq(C_UP, 0, 1, 1.08))],
 'dyn': [('p, soft', 100, seq([60, 64, 67, 72], 0, .5, .5, .22)), ('mf, half loud', 100, seq([60, 64, 67, 72], 0, .5, .5, .5)), ('f, loud', 100, seq([60, 64, 67, 72], 0, .5, .5, .95))],
 'pocof': [('p, then poco f: a little loud', 100, seq([60, 64, 67, 72], 0, .5, .5, .25) + seq([60, 64, 67, 72], 2, .5, .5, .62))],
 'cresc': [('Getting louder, little by little', 100, [(m, i * .5, .5, .12 + i * .11) for i, m in enumerate([60, 62, 64, 65, 67, 69, 71, 72])])],
 'dim': [('cresc.: louder little by little', 100, [(m, i * .5, .5, .12 + i * .11) for i, m in enumerate([60, 62, 64, 65, 67, 69, 71, 72])]),
         ('dim.: softer little by little', 100, [(m, i * .5, .5, .9 - i * .11) for i, m in enumerate([72, 71, 69, 67, 65, 64, 62, 60])])],
 'sfp': [('A strong accent, then soft at once', 92, [(60, 0, 1, 1.0), (64, 0, 1, 1.0), (67, 0, 1, 1.0)] + seq([64, 65, 67, 65, 64], 1, .5, .5, .2))],
 'rf': [('One note reinforced', 92, seq([65, 67, 68, 70], 0, .5, .5, .35) + [(72, 2, 1, .95)] + seq([70, 68], 3, .5, .5, .35))],
 'fermata': [('Four beats, then a held note', 92, seq([60, 62, 64, 65], 0, 1, .9) + [(67, 4, 4, .6)])],
 'rit': [('Gradually slower', 100, [(m, sum(.5 * (1 + .14 * k) for k in range(i)), .5 * (1 + .14 * i), .55) for i, m in enumerate([72, 71, 69, 67, 65, 64, 62, 60])])],
 'ped': [('Without the pedal', 100, seq([48, 55, 60, 64, 67, 72], 0, .5, .35)), ('With the pedal: every note rings on', 100, [(m, i * .5, 3.4 - i * .5, .55) for i, m in enumerate([48, 55, 60, 64, 67, 72])])],
 'sharp': [('C D E F G', 100, seq(C_UP, 0, .5)), ('C D E F♯ G: the sharp raises F by a semitone', 100, seq([60, 62, 64, 66, 67], 0, .5))],
 'cminor': [('C minor: C E♭ G, then C', 80, seq([60, 63, 67, 72], 0, .5, 2.2 - 0))],
 'threefour': [('Three (right hand) against four (left hand), half a bar, three times', 36,
                [(m, h + k / 3, 1 / 3, .65) for h in (0, 1, 2) for k, m in enumerate([72, 75, 77])] + [(m, h + k / 4, 1 / 4, .4) for h in (0, 1, 2) for k, m in enumerate([41, 48, 53, 56])])],
 'tempi': [('lento: slow', 50, seq(C_UP, 0, 1, .9)), ('andantino: a little faster than andante', 84, seq(C_UP, 0, 1, .9)), ('allegretto: fairly fast', 112, seq(C_UP, 0, 1, .9)), ('allegro: fast and lively', 140, seq(C_UP, 0, 1, .9))],
}
TEMPI_NOTE = 'The speeds here only compare the words: a tempo word gives no number.'

T = {}
def t(key, name, what, src, other='', facts=(), sound=None, note=''):
    T[key] = {'name': name, 'what': what, 'src': src, 'other': other, 'facts': list(facts), 'sound': sound, 'note': note}

# ---- forms and kinds of piece
t('fantasia', 'Fantasia', 'A piece free in form, as if made up while playing.', 'KP; B8',
  other='fantasy; Fantasie (German, the 1890 heading)',
  facts=[('Here', 'This one sounds free, but has a clear plan: two halves, each played twice (bars 1-16, 17-40).')], sound={'ex': 'bach-ex1'})
t('fugue', 'Fugue', 'A subject taken up by each voice in turn, with episodes between.', 'FT; B2, B3',
  facts=[('Where it sits', 'Often after a free opening piece. In Bach’s copy of about 1738 a fugue follows this fantasia; it stops, unfinished, in the middle of a page.')])
t('sonata', 'Sonata', 'A work in several movements for one or two players.', 'KP; AMA', other='sonatina: a small, light sonata',
  facts=[('K. 545', 'Three movements; this rondo is the third and last (Mozarts Werke, 1878, pp. 174-181).')])
t('movement', 'Movement', 'One of the separate pieces that together make a sonata, a symphony or a suite.', 'KP (sonata: “several movements”); AMA',
  facts=[('Here', 'The rondo is the third and last movement of K. 545.')])
t('rondo', 'Rondo', 'A refrain that keeps coming back between episodes: A B A C A.', 'FT; M6',
  facts=[('Where it sits', 'Often the last movement of a sonata, as here: K. 545 ends with it.'), ('This one', 'A (upbeat-8), B (8-20), A (20-28), C (28-52), A (52-60), coda (60-73).')], sound={'ex': 'mozart-ex1'})
t('coda', 'Coda', 'The ending: the music added after the last return, to close the piece.', 'SG (“coda: the sign where the ending starts”); M6',
  facts=[('Here', 'From bar 60 to bar 73, the left hand marked legato.')])
t('etude', 'Étude', 'A study of one technique.', 'KP; C1, C6', other='study; étude (French)',
  facts=[('This one', 'Trains three against four, legato and a singing tune over a quiet accompaniment. Written in 1839 for the Méthode des méthodes (1840).')])
t('symphony', 'Symphony', 'An extended piece of music, most often for orchestra, usually in several movements.', 'en.wikipedia.org “Symphony” (read 16 Dec 2026); M1, M2',
  facts=[('Here', 'Mozart entered his Symphony No. 39 in his list on the same day as this sonata, 26 June 1788; Nos. 40 and 41 followed on 25 July and 10 August.')])
t('facile', 'Sonata facile', 'Italian for “easy sonata”: the nickname K. 545 is often given.', 'M4',
  facts=[('Who named it', 'Not known: sources differ, so the page does not say.')])

# ---- tempo
t('allegretto', 'Allegretto', 'Fairly fast, a little slower than Allegro.', 'WH', facts=[('Pulse', 'In 2/4, feel two beats in a bar.')], sound=SND['tempi'], note=TEMPI_NOTE)
t('allegro', 'Allegro', 'Fast and lively.', 'WH; B5', facts=[('Here', 'Forkel (1802) called this fantasia “rather the Allegro of a Sonata”: a sonata’s quick movement.')], sound=SND['tempi'], note=TEMPI_NOTE)
t('andante', 'Andante', 'At a walking pace.', 'WH', sound=SND['tempi'], note=TEMPI_NOTE)
t('andantino', 'Andantino', 'A little faster than Andante.', 'WH; C5', other='literally “a little andante”', facts=[('Pulse', 'In cut time (¢), feel two beats in a bar, not four.')], sound=SND['tempi'], note=TEMPI_NOTE)
t('lento', 'lento', 'Slow.', 'WH; C8', facts=[('Here', 'Bar 66, with pp: the last two bars, slowly and very quietly.')], sound=SND['tempi'], note=TEMPI_NOTE)
t('rit', 'rit. (ritardando)', 'Gradually slower.', 'WH; C8', other='rall. (rallentando) means the same', facts=[('Here', 'Bar 62, the dashes show how long it lasts.')], sound=SND['rit'])
t('tempo', 'Tempo', 'The speed of the music.', 'WH (“Speed, slow to fast”); B14', facts=[('Here', 'This 1890 score prints no tempo word: the player chooses.')])

# ---- time and rhythm
t('common', 'C (common time)', 'The same as 4/4: four crotchets in a bar.', 'SG; B8', other='4/4', sound=SND['common'])
t('twofour', '2/4', 'Two crotchet beats in a bar: the top number counts the beats, the bottom (4) says a crotchet gets one count.', 'SG; M6', sound=SND['twofour'])
t('cut', '¢ (cut time)', 'Cut common time: the same as 2/2, two minims in a bar.', 'SG; C5', other='alla breve; 2/2', sound=SND['cut'])
t('upbeat', 'Upbeat (anacrusis)', 'Notes before the first full bar.', 'RW; M6', other='anacrusis, pick-up',
  facts=[('Here', 'Two chords before bar 1. The tune returns from an upbeat in bars 20 and 52 too.')], sound={'ex': 'mozart-ex1'})
t('triplet', 'Triplet (3)', 'Three equal notes in the time of two, marked 3.', 'SG; RW; B9', sound=SND['triplet'])
t('triplet3', 'Triplet (3 with a bracket)', 'Three equal notes in the time of two, marked 3: here three crotchets in the time of two.', 'SG; C6', sound=SND['triplet'])
t('threefour', 'Three against four', 'Two rhythms at once: in each half-bar the right hand plays three notes and the left hand four.', 'RW (polyrhythm); C6', other='a polyrhythm; 3 against 4',
  facts=[('Where they meet', 'At the start of each half-bar, unless one hand rests there: in bar 9 the right hand begins with a rest.')], sound=SND['threefour'])
t('semiquaver', 'Semiquavers', 'Notes a quarter of a crotchet long: four to a crotchet beat.', 'Piano Butler Handbook, dictionary (semiquaver)', other='sixteenth notes')

# ---- loud and soft
t('dyn', 'Loud and soft: p · mf · f · pp', 'p piano: soft · mf mezzo-forte: half loud · f forte: loud · pp pianissimo: very soft.', 'WH; SG', other='dynamics', sound=SND['dyn'])
t('pocof', 'poco f', 'poco: a little; f: loud. A little loud.', 'WH (“poco · a little”); M7', facts=[('Here', 'Bar 52, as the tune comes back.')], sound=SND['pocof'])
t('cresc', 'cresc. (crescendo)', 'Getting louder, little by little.', 'WH; M7', sound=SND['cresc'])
t('dim', 'cresc. · dim.', 'crescendo: getting louder, little by little · diminuendo: getting softer, little by little.', 'WH; C8', other='dim. = diminuendo = decrescendo', sound=SND['dim'])
t('sfp', 'sfp (sforzando-piano)', 'A strong accent, then soft at once.', 'WH; M7', facts=[('Here', 'Bar 44.')], sound=SND['sfp'])
t('rf', 'rf (rinforzando)', 'Reinforced: a sudden stress on a note or a short group.', 'WH; C8', other='rfz', facts=[('Here', 'Bar 49.')], sound=SND['rf'])
t('piu', 'più cresc. · più f', 'più: more. More crescendo · louder still.', 'WH (“più · more”); C8', facts=[('Here', 'più cresc. bar 45; più f bar 51.')])

# ---- touch, mood
t('staccato', 'Dot over or under a note (staccato)', 'Short and detached: let go early.', 'SG; WH', sound=SND['staccato'])
t('slur', 'Curved line (slur)', 'Join the notes smoothly, no gap (legato).', 'SG', other='a long slur over a line of tune is a phrase mark', sound=SND['legato'])
t('legato', 'legato', 'Smoothly joined.', 'WH; M7', facts=[('Here', 'Printed in the left hand in bar 8, after the repeat sign, and in bar 60, where the coda begins.')], sound=SND['legato'])
t('semprelegato', 'sempre legato', 'sempre: always; legato: smoothly joined. Always smooth.', 'WH; C8', facts=[('Here', 'Bar 5, where the left hand begins.')], sound=SND['legato'])
t('legatissimo', 'sempre legatissimo', 'Always very smoothly: as smooth as possible.', 'WH; C8', facts=[('Here', 'From bar 13.')])
t('dolce', 'dolce', 'Sweetly.', 'WH; C8', facts=[('Here', 'Bar 33, in D♭ major.')])
t('agitato', 'agitato', 'Agitated, restless.', 'WH; C8', facts=[('Here', 'Bar 41, with f: the start of the loudest, most restless part.')])

# ---- signs on the staff
t('cminor', 'C minor (c-moll)', 'The home key: key signature of three flats, B♭ E♭ A♭.', 'SG (key signature); B8', other='c-moll (German, the 1890 heading)', sound=SND['cminor'])
t('keysig', 'Key signature', 'The sharps or flats at the start of every line: they hold until the key signature changes.', 'SG')
t('acc', '♮ ♯ ♭ in the music', 'Sharp: a semitone higher · flat: a semitone lower · natural: cancels a sharp or flat.', 'SG', other='accidentals', sound=SND['sharp'])
t('sharp', '♯ ♮', 'Sharp: one key to the right, a semitone higher · natural: cancels a sharp or flat.', 'SG; M6',
  facts=[('Here', 'F♯ belongs to G major (the B part, from bar 8); G♯ and D♯ appear in A minor (the C part).')], sound=SND['sharp'])
t('repeat', 'Repeat signs', 'Play the bars between them twice; with only the end sign, go back to the start.', 'SG')
t('fermata', 'Fermata (pause)', 'Hold the note or rest longer than written, then go on.', 'SG; WH', sound=SND['fermata'])
t('ledger', 'Ledger lines', 'Short lines for notes above or below the staff.', 'SG', facts=[('Here', 'Bar 1: the top note and the lowest bass note.')])
t('trebleclef', 'Treble clef in the left hand (bars 28-32)', 'The treble clef (G clef) curls round line 2: that line is the G above middle C. The left hand’s staff changes to it because the left hand plays high.', 'SG; B12',
  facts=[('Here', 'From the last beat of bar 28 to the end of bar 32, where the bass clef returns.')])
t('ped', 'Ped. · ✻', 'Sustain pedal: down at Ped., up at the star.', 'SG; C8', other='the right pedal, the damper pedal', facts=[('Here', 'Printed in almost every bar: one pedal for each harmony.')], sound=SND['ped'])
t('small', 'Small notes (bars 57-58)', 'A small-print alternative: notes the player may choose instead.', 'C10', other='ossia (Italian: “or”)')

# ---- ornaments
t('ornament', 'Ornament', 'A few quick notes around a main note, asked for by a small sign.', 'OR; period-styles SOURCES row 1')
t('trill', 'Trill (w)', 'The note and the one above, back and forth, fast. In Bach’s own table the trill starts on the note above: on C, D C D C D C.', 'OR; EXP (Trillo)', other='Trillo (Bach’s table); tr', sound=SND['trill'])
t('hooktrill', 'Trill with a hook at its start', 'In Bach’s own table (1720) a trill sign that begins with a hook from below starts on the note below, then trills: on C, B C D C D C.', 'EXP (Doppelt-Cadence: realised starting on the note below)', other='Doppelt-Cadence (Bach’s table)',
  facts=[('Here', 'Bar 1, right hand, over the dotted note; the same sign comes back in bars 2, 17, 18, 34, 35 and 37.')], sound=SND['hooktrill'])
t('bracket', 'Small accidental in brackets under a sign', 'Printed between the ornament sign and the note: the 1890 editor’s suggestion for the ornament’s other note: raise it, lower it or make it natural.', 'B13', facts=[('Here', 'Under the trills in the left hand of bars 1, 2 and 4, and under the two signs in bar 37.')])
t('turn', 'Turn (∽)', 'Above, the note, below, the note: on C, D C B C.', 'OR; EXP (Cadence)', other='Cadence (Bach’s table)', facts=[('Here', 'Bar 37, with a (♮) under it.')], sound=SND['turn'])
t('mordent', 'Mordent', 'The note, the one below, the note: on C, C B C.', 'OR (lower mordent); EXP (Mordant)', other='Mordant (Bach’s table); lower mordent', sound=SND['mordent'])

# ---- texture, period, keys
t('crossing', 'Crossing hands', 'One hand passes over the other to play on the far side.', 'B10', facts=[('Here', 'Bars 9-13: the left hand plays a low note, then crosses over the right hand for chords on top.')])
t('broken', 'Broken chords', 'The notes of a chord played one after another.', 'Piano Butler Handbook, dictionary (arpeggio, broken chord); C6', other='arpeggio', sound=[('A broken chord, up and down', 100, seq([41, 48, 53, 56, 60, 56, 53, 48], 0, .5, .5, .5))])
t('phrase', 'Phrase', 'A musical sentence.', 'SG (phrase mark: “one musical sentence”); M8', facts=[('Here', 'Bars 1-4 ask, bars 5-8 answer.')])
t('accomp', 'Tune and accompaniment', 'The tune on top, a pattern underneath.', 'FT (melody and accompaniment)')
t('baroque', 'Baroque', 'Music of about 1600-1750: several independent lines at once (counterpoint).', 'PE; P1', facts=[('Composers', 'Vivaldi, Bach, Handel, Scarlatti.')])
t('classical', 'Classical', 'Music of the time of Haydn and Mozart: a clear tune with a light accompaniment.', 'PE', facts=[('Composers', 'Haydn, Mozart, Clementi, Beethoven.')])
t('romantic', 'Romantic', 'Music of about 1820-1900: long, singing melodies full of feeling.', 'PE; P1', facts=[('Composers', 'Schubert, Chopin, Schumann, Clara Schumann.')])
t('harpsichord', 'Harpsichord (cembalo)', 'A keyboard instrument in which a quill plucks the string; pressing harder does not make a note louder.', 'F8 SOURCES 1.2; B16', other='cembalo (Italian); clavicembalo',
  facts=[('Here', 'Bach’s heading: “Fantasia per il Cembalo”, a fantasia for the harpsichord.')])
t('autograph', 'In his own hand (autograph)', 'A copy written by the composer himself.', 'B1, B2', facts=[('Here', 'Two copies of this piece in Bach’s handwriting survive.')])

# ---- names, places, books
t('leipzig', 'Leipzig', 'The city where Bach worked from 1723 to 1750.', 'B7')
t('dresden', 'Dresden', 'The city Bach visited in 1738; Hans-Joachim Schulze links the second copy of this piece to that visit.', 'B2, P2')
t('schulze', 'Hans-Joachim Schulze', 'A Bach scholar. He links Bach’s 1738 copy of this piece to Bach’s visit to Dresden that year: one scholar’s view.', 'B2, P2')
t('forkel', 'Johann Nikolaus Forkel', 'Wrote a book about Bach (1802). He called this fantasia “rather the Allegro of a Sonata”.', 'B5')
t('nbs', 'Netherlands Bach Society', 'A Dutch ensemble and society devoted to Bach. Its notes on BWV 906 say the piece might have been credited to one of Bach’s sons if the two copies were not in his hand.', 'B3, B4')
t('sons', 'Carl Philipp Emanuel and Wilhelm Friedemann Bach', 'Two of J. S. Bach’s sons, both composers. Running triplets and crossing hands were features of their music.', 'B4; PE (C. P. E. Bach, Galant)')
t('bga', 'Bach-Gesellschaft edition', 'The first complete edition of Bach’s works, printed in Leipzig by Breitkopf & Härtel; this fantasia is in volume 36 (1890), edited by Ernst Naumann.', 'BGA (IMSLP #03273)')
t('mozartlist', 'Mozart’s list of works', 'The catalogue Mozart kept of his own pieces from 1784 to 1791, writing in each new work with its date.', 'M1 (British Library Zweig MS 63)')
t('methode', 'Méthode des méthodes de piano', 'A big piano method by Ignaz Moscheles and François-Joseph Fétis, published in November 1840. Chopin wrote three studies for it in 1839.', 'C1, C2')
t('moscheles', 'Moscheles and Fétis', 'Ignaz Moscheles and François-Joseph Fétis: the two authors of the Méthode des méthodes de piano (1840).', 'C1')
t('sand', 'George Sand', 'Writer; she wrote that Chopin had promised to write a piano method of his own.', 'C3 (Sand, Impressions et souvenirs, 1896)')
t('bb', 'Bote & Bock edition', 'Oeuvres complètes de Frédéric Chopin, Band 1: Etudes, edited by Karl Klindworth, Berlin: Bote & Bock, [1880]. The score on this page.', 'BB (IMSLP #534803)')
t('ama', 'Mozarts Werke', 'The complete edition of Mozart’s works by Breitkopf & Härtel, Leipzig; the piano sonatas are in Series 20 (1878). The score on this page.', 'AMA (IMSLP #56442)')

# ---- other printed signs (added after the fresh review, 16 Dec): on the score, no circle
t('hairpin', 'Hairpins (< and >)', 'Wedges under or over the notes: opening, getting louder little by little; closing, getting softer.', 'SG (crescendo, diminuendo)', other='crescendo and diminuendo signs', sound=SND['dim'])
t('fingering', 'Small numbers over or under notes', 'Finger numbers: the same in both hands, the thumb is 1, the little finger 5.', 'SG (finger numbers)', facts=[('Here', 'The 1880 editor’s fingering, printed all through the study.')])
t('tenuto', 'Short dash over or under a note', 'Tenuto: hold the full length, leaning a little.', 'SG; WH', facts=[('Here', 'Printed over many notes from bar 13.')])
t('accent', 'Accent (>)', 'A stronger start to the note.', 'SG')
t('sf', 'sf (sforzando)', 'One note made suddenly strong.', 'WH; SG', other='sfz', facts=[('Here', 'Bar 35.')])
t('tie', 'Slur or tie', 'A slur joins different notes smoothly; a tie joins two notes of the same pitch into one longer sound.', 'SG (quick answer: slur and tie)')
t('clefchange', 'A clef in the middle of a line', 'The staff changes clef from that point: the hand has moved high or low.', 'SG (treble clef, bass clef)', facts=[('Here', 'The left hand moves into the treble clef and back several times, for example in bar 8 after the repeat sign.')])
t('footnote', 'The star (*) by the title', 'The 1890 footnote: “Die zu dieser Fantasie gehörende unvollendete Fuge wird im Anhang II mitgetheilt”: the unfinished fugue that belongs to this fantasia is printed in Appendix II.', 'BGA p. 145 (read on the scan); B3')
