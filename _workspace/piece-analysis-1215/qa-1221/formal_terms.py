#!/usr/bin/env python3
"""Rondo (her 21 Dec 20:52 "다 정식용어로 써줘"): every informal stand-in on the page becomes the formal term:
plan -> form, tune (rondo A) -> theme, tune (texture) -> melody, visit -> episode / modulation, home -> tonic / home key,
musical sentence -> phrase, turning figure -> neighbour-note figure, the ending -> coda, dots / curved lines -> staccato / slurs,
loud and soft -> dynamics. The recorded talk is unchanged (its captions are its spoken words). Exact counts; stops on any miss."""
import os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def patch(path, pairs):
    p = os.path.join(HERE, path); s = open(p, encoding='utf-8').read()
    for item in pairs:
        a, b = item[0], item[1]; n = item[2] if len(item) > 2 else 1
        if s.count(a) != n: sys.exit(f'{path}: expected {n}, found {s.count(a)}: {a[:80]!r}')
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); print('patched', path)

patch('model_mozart.py', [
 ("'The tune, at home'", "'The theme, in the home key'"),
 ("'A visit to G major'", "'First episode, in G major'", 2),
 ("'The tune comes home'", "'The theme returns'"),
 ("'A visit to A minor'", "'Second episode, in A minor'", 2),
 ("'Home again'", "'The theme returns again'"),
 ("'The ending'", "'Coda'", 2),
 ("Back to the start once: the tune is played twice.", "Back to the start once: the theme is played twice."),
 ("Everything stops and waits. Then the tune comes home.", "A pause on a rest. Then the theme returns."),
 ("'The tune asks a question'", "'The theme: the question'"),
 ("Then the tune: short chords, then a smooth run of [semiquaver|fast notes].", "Then the theme: short chords, then a smooth run of [semiquaver|semiquavers]."),
 ("The dots mean short and light: [staccato|staccato]. The curved line means smooth: a [slur|slur].",
  "Dots over or under the notes are [staccato|staccato]: short and light. A curve over different notes is a [slur|slur]: smooth."),
 ("This little sentence is a [phrase|phrase]. It stops on G, as if asking.", "These four bars are a [phrase|phrase]. It stops on G, as if asking."),
 ("the tune sits on top of simple chords (tune and accompaniment)", "the melody sits on top of simple chords (melody and accompaniment)"),
 ("'The tune answers'", "'The theme: the answer'"),
 ("This time the run comes down and lands on C, the home note.", "This time the run comes down and lands on C, the tonic."),
 ("Landing on home sounds finished.", "Landing on the tonic sounds finished."),
 ("From the chord of G in [[7|bar 7]] home to the chord of C", "From the chord of G in [[7|bar 7]] to the chord of C"),
 ("The music is visiting a new [key|key]: [major|G major].", "The music moves to a new [key|key], [major|G major]: a modulation."),
 ("Listen: this sounds like the tune from the start.", "Listen: this sounds like the theme from the start."),
 ("'The tune’s shape, in G'", "'The theme’s shape, in G'"),
 ("'Climbing home'", "'Back to C major'"),
 ("It leads us back home.", "It leads back to C major."),
 ("leads home to C.", "leads back to C.", 2),
 ("'Home: the tune again'", "'The theme returns'"),
 ("The tune comes back, just as at the start.", "The theme comes back, just as at the start."),
 ("This coming back is what makes a [rondo|rondo]: one tune keeps coming home.", "This return is what makes a [rondo|rondo]: one theme keeps returning."),
 ("The tune that comes back ([[20|bar 20]])", "The theme that returns ([[20|bar 20]])"),
 ("The tune returns from the upbeat in bar 20", "The theme returns from the upbeat in bar 20"),
 ("Listen for a tiny turning figure: four notes that turn around E: E, D sharp, F, E.",
  "Listen for a small figure around E: E, its lower and upper neighbour notes D sharp and F, then E again."),
 ("The turning figure E-D♯-F-E from bar 29", "The neighbour-note figure E-D♯-F-E from bar 29"),
 ("The turning figure (E, D sharp, F, E) comes back", "The neighbour-note figure (E, D sharp, F, E) comes back"),
 ("with the turning figure;", "with the neighbour-note figure;"),
 ("It pulls us home to C.", "It pulls back to C."),
 ("'Home, the last time'", "'The theme, the last time'"),
 ("Yes! The tune, home in C major, for the last time.", "The theme returns in C major, for the last time."),
 ("bar 60 lands on C and the ending begins.", "bar 60 lands on C and the coda begins."),
 ("The ending of a piece has its own name: the [coda|coda].", "The last section of a piece is the [coda|coda]."),
 ("Some firm C major chords, and the piece is finished, at home.", "Some firm C major chords end the piece in the home key."),
 ("'Music from that time likes a clear tune on top.'", "'Its music often has a clear melody on top.'"),
 ("'Its musical sentences are short and tidy.'", "'Its phrases are short and balanced, often four bars long.'"),
 ("the tune over a simple accompaniment", "the melody over a simple accompaniment"),
 ("contrast between short and smooth notes, soft and loud", "contrast between staccato and legato, piano and forte"),
 ("('Its plan', ['One tune, A, keeps coming home.',", "('Its form', ['One theme, A, keeps returning in the home key.',"),
 ("'In between come visits: B in G major, C in A minor.',", "'In between come other sections: B in G major, C in A minor.',"),
 ("'These visits are called **[episode|episodes]**", "'These are called **[episode|episodes]**"),
 ("'The plan is A B A C A, then an ending, the [coda|coda].'", "'The form is A B A C A, then a [coda|coda]: rondo form.'"),
 ("'Play dots short and light. Play curved lines smooth.'", "'Play staccato notes short and light. Play slurred notes smoothly.'"),
 ("'Keep the left hand quieter than the tune.'", "'Keep the left hand quieter than the melody.'"),
 ("the left hand below the tune;", "the left hand below the melody;"),
 ("kid='The chord on note 5 goes home to the chord on note 1.", "kid='The chord on note 5 (the dominant) moves to the chord on note 1 (the tonic)."),
 ("The second comes home.'", "The second closes on the tonic.'"),
 ("the second closes on the home note (C).", "the second closes on the tonic (C)."),
 ("kid='A part of a rondo between two returns of the main tune.'", "kid='A section of a rondo between two returns of the theme.'"),
 ("It wants to go home.'", "It wants to move to the tonic chord.'"),
 ("Ending on the home chord (here G7 to C)", "Ending on the tonic chord (here G7 to C)"),
 ("kid='The home note of the music, and the notes that belong with it.'", "kid='The tonic of the music (its home note), and the notes that belong with it.'"),
 ("Its first note is the home note (the tonic);", "Its first note is the tonic;"),
])

patch('model_page.py', [
 ("'phrase': 'A musical sentence: a few bars that belong together.',", "'phrase': 'A group of bars that belong together, like a sentence in words.',"),
 ("'coda': 'The ending part of a piece.',", "'coda': 'The last section of a piece.',"),
 ("'rondo': 'A piece where one tune keeps coming back, with other music in between.',", "'rondo': 'A form where one theme keeps coming back, with other sections in between.',"),
 ("'classical': 'The time of Haydn and Mozart: clear tunes, tidy phrases.',", "'classical': 'The period of Haydn and Mozart: clear melodies, balanced phrases.',"),
 ("'rondo': 'The tune comes back in bar 20'", "'rondo': 'The theme returns in bar 20'"),
 ("if k == 'dyn': t.update(name='Loud and soft: p · mf · f',", "if k == 'staccato': t.update(name='Staccato')\n    if k == 'slur': t.update(name='Slur')\n    if k == 'dyn': t.update(name='Dynamics: p · mf · f',"),
 ("(RL, 2 * RL, lab, c, 'The tune again')", "(RL, 2 * RL, lab, c, 'The theme again')"),
 ('{i + 1}. {E(c["t"])} ·', '{i + 1}. {E({"The plan": "The form"}.get(c["t"], c["t"]))} ·'),
 ('<p class="sm">The Butler and Clara play the tune and talk you through it, in three short parts.</p>',
  '<p class="sm">The Butler and Clara play the theme and talk you through it, in three short parts.</p>'),
 ('<div class="bar">The tune keeps coming home to C major. Each time, it has just been away: to G major, then to A minor. Those visits are what make coming home feel like home.</div>',
  '<div class="bar">The theme keeps returning in C major, the home key. Each time, the music has just been in another key: G major, then A minor. Those episodes make each return sound settled.</div>'),
 ('The tune comes first, twice.', 'The theme comes first, twice.'),
 ("('The plan', [", "('The form', ["),
 ("'Can you say the plan with letters?', 'A B A C A, then a coda. A is the tune.'", "'Can you say the form with letters?', 'A B A C A, then a coda. A is the theme.'"),
 ("'Episodes: the music between the returns of the tune.", "'Episodes: the sections between the returns of the theme."),
 ("'A clear tune on top with a light accompaniment, in tidy four-bar phrases.'", "'A clear melody with a light accompaniment, in balanced four-bar phrases.'"),
])
