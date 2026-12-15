"""Piece analysis (15 Dec 2026): the storybook audio, three short clips per piece, the Butler ('B') and Clara ('P') in the
book's voices. The fun rule (claude/fun-rule-2026-12-15.md): a hook first, Clara cheeky or literal, the Butler dry with the
last word, a call and response, 'True or not?'. Every fact: SOURCES.md (row ids in the comments). ('ex', id) plays an
engraved example (engrave.py). No new metaphors; no joke at anyone's expense."""
CLIPS = {
'bach-fantasia-c-minor-bwv-906': [
 ('Listen first', [
  ('B', 'Piece analysis, Clara. Today: Bach’s Fantasia in C minor. Listen first.'),
  ('ex', 'bach-ex1'),                                                   # B9
  ('P', 'It keeps falling! Three times!'),
  ('B', 'Three times, each time on a new chord. Bar one, bar two, bar three: the same falling shape.'),
  ('P', 'Who wrote it?'),
  ('B', 'Johann Sebastian Bach, in Leipzig. On one copy, in his own hand, the heading says: Fantasia per il Cembalo. A fantasia for the harpsichord.'),  # B1 B7
  ('P', 'Not for the piano?'),
  ('B', 'Not for the piano. We shall come back to that.')]),
 ('Two copies and a mystery', [
  ('B', 'Two copies in Bach’s own handwriting survive. The first has the fantasia alone. The second, from about seventeen thirty-eight, adds a fugue.'),  # B2
  ('P', 'And the fugue is amazing?'),
  ('B', 'The fugue stops. In the middle of a page.'),                  # B3
  ('P', 'It just… stops?'),
  ('B', 'It just stops. And here is the surprise. Without Bach’s own handwriting, the Netherlands Bach Society says, people might have thought one of his sons wrote it.'),  # B4
  ('P', 'Too modern for their dad?'),
  ('B', 'The running triplets and the hands crossing over were features of his sons’ music. In eighteen-oh-two, Forkel, who wrote a book about Bach, said it was rather the Allegro of a sonata.')]),  # B4 B5
 ('The plan and the hands', [
  ('B', 'The plan: two halves, and each half is played twice. The first half ends in bar sixteen. The second begins in bar seventeen, with the falling shape again, now from G.'),  # B8 B11
  ('P', 'Does C minor ever come home?'),
  ('B', 'In bar thirty-four. The opening comes back, as it began.'),  # B11
  ('B', 'Now the hands. In bars nine to thirteen, the left hand plays a low note, then crosses over the right hand to play the chords on top.'),  # B10
  ('P', 'Over the right hand? Without crashing?'),
  ('B', 'With practice. Left hand alone first: low note, cross, chord. Eyes on where you land.'),
  ('B', 'One more thing. On a harpsichord, pressing harder does not make a note louder. This score prints no louds or softs at all.'),  # B14 B16
  ('P', 'So I’m in charge of the louds and softs?'),
  ('B', 'Entirely. And you must explain yourself, which is the hard part. That is knowing your piece.')]),
],
'mozart-rondo-sonata-c-major-k545': [
 ('Listen first', [
  ('B', 'Piece analysis, Clara. Today: the last movement of Mozart’s Sonata in C, K five four five. Listen first.'),
  ('ex', 'mozart-ex1'),                                                 # M6 M7
  ('P', 'That tune is so tidy!'),
  ('B', 'Four bars ask, four bars answer. Very tidy.'),  # M8
  ('P', 'Who was it for?'),
  ('B', 'On the twenty-sixth of June, seventeen eighty-eight, Mozart wrote it into his own list of works as a little keyboard sonata for beginners.'),  # M1
  ('P', 'For beginners! Then it’s for me.'),
  ('B', 'On the very same day, he wrote a symphony into the same list. Number thirty-nine.'),  # M1
  ('P', 'A symphony and a beginners’ sonata on one day?'),
  ('B', 'And two more symphonies by the tenth of August.'),
  ('P', 'When did he sleep?'),
  ('B', 'The list does not say.')]),  # M2
 ('The rondo plan', [
  ('B', 'This movement is a rondo. The tune you just heard, call it A, keeps coming home.'),
  ('P', 'How many times?'),
  ('B', 'Count with me. A. Then B, in G major. A again. Then C, in A minor: the serious part. A once more. Then a short ending, the coda.'),  # M6
  ('P', 'Say it with me: A, B, A, C, A, coda!'),
  ('B', 'A, B, A, C, A, coda. And listen for the stop. In bar fifty-two everything waits on a pause sign, the fermata, and then A comes back.')]),  # M6
 ('At the piano', [
  ('B', 'At the piano: a dot means short and light. A curved line means smooth. The tune lives on that difference.'),  # M6 M7
  ('P', 'Short and light. Smooth. Short and light. Smooth.'),
  ('B', 'Precisely. And keep the left hand quieter than the tune.'),
  ('B', 'True or not? Mozart wrote this sonata for one of his pupils.'),
  ('P', 'True! For beginners means a pupil.'),
  ('B', 'Not known. His list says for beginners, but not for whom.'),  # M3
  ('P', 'So the honest answer is: nobody knows.'),
  ('B', 'The honest answer. The best kind.')]),
],
'chopin-nouvelle-etude-1-f-minor': [
 ('Listen first', [
  ('B', 'Piece analysis, Clara. Today: Chopin’s first Nouvelle Étude, in F minor. Listen first.'),
  ('ex', 'chopin-ex1'),                                                 # C7
  ('P', 'The left hand is late!'),
  ('B', 'On purpose. For four bars the right hand sings alone. Then the left hand plays alone. In bar nine they play together.'),  # C7
  ('P', 'One hand, the other hand, then both. Like a lesson.'),
  ('B', 'It is a lesson. In eighteen thirty-nine Chopin wrote three studies for a big piano method by Moscheles and Fétis. It came out in November eighteen forty.')]),  # C1 C2
 ('Three against four', [
  ('B', 'Now the puzzle. In each half of the bar, the right hand plays three notes, and the left hand plays four.'),  # C6
  ('ex', 'chopin-ex2'),
  ('P', 'Three and four at the same time? That doesn’t add up!'),
  ('B', 'The beats line up at the start of each half-bar, and nowhere else. Practise the hands alone first, just as Chopin begins. Then together, very slowly.'),
  ('B', 'Chopin even planned a piano method of his own. Only the sketches of its beginning survive.'),  # C3
  ('P', 'So we only have the first page?'),
  ('B', 'The first steps. Which is exactly where we are.')]),
 ('How it moves', [
  ('B', 'The words tell you how to play. Sempre legato: always smooth. Sempre legatissimo: smoother still.'),
  ('P', 'Smoother than always smooth? Is that allowed?'),
  ('B', 'From bar thirteen, it is required. And dolce, in bar thirty-three: sweetly.'),  # C8
  ('P', 'And then agitato?'),
  ('B', 'Bar forty-one. Forte, agitato: stirred up. The loudest, most restless part of the piece.'),  # C8
  ('P', 'And after that?'),
  ('B', 'Bar fifty-seven: home in F, softly. At the very end, lento: slowly, very quietly, and a pause.'),  # C8
  ('B', 'Your turn, Clara. In your own words: who, when, what you hear, the plan, and how you play it.'),
  ('P', 'All that, in one minute?'),
  ('B', 'Fifty-nine seconds, if you skip the sighing. Begin.')]),
],
}
