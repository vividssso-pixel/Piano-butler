# Styles through time: series plan (Learn Part XI; working title)

Library, rooms run fired by the Director's note of 14 Dec 2026 18:53 (her "시작" 18:52; her 14:45 "응 너무 좋다 ! 이런게
필요했어 곡의 전반적인 배경 이해도를 높여주는 상식적인거나 작곡가 이야기 캐주얼 일화라던지 재밌게 설명 최대한", "사실에 근거 꼭").
Decisions behind it: Project docs claude/decision-learn-opening-2026-12-14.md and claude/whole-plan-2026-12-14.md.
Everything here is HELD: nothing is public, linked, priced or sent.

## Where the series sits (three layers, nothing twice)
1. Part VIII card 7, Musical periods (F7): the map of the periods.
2. Part VIII card 8, The piano's story (F8, 7033e5a): five episodes on the instrument of each time (harpsichord,
   clavichord, Viennese piano, the growing piano, pedals and colour) with one composer story each (Bach and Silbermann,
   Mozart and Stein, Beethoven's Broadwood, Chopin at Pleyel's, Debussy's titles). **This series does not repeat those
   instruments, those stories, or F8's good-to-know points** (Baroque detached touch; keep Mozart light; Beethoven's
   pedal marks; singing legato and rubato; pedal Debussy as marked). Where a season needs one of them, it links to F8.
3. Part XI, Styles through time (this plan): one row of cards per season, 5-6 episodes each, for diploma candidates and
   adult learners; each episode ONE topic of period style, with the composer stories of that period inside it.

## What the diploma boards ask about period style (read from the syllabus files in the repo, 14 Dec 2026)
| Board, level | Where | What a candidate must know about period and style |
|---|---|---|
| AMEB AMusA, LMusA (Level 3) | `AMEB Syllabus/2026 AMEB Manual of Syllabuses (Music) (digital).pdf`, "23. General Knowledge Test Requirements", p. xii | General knowledge is a spoken test. Questions on: (1) terminology, titles and every marking in the score; (2) composers: biography, influences, impact on later composers, output; (3) **historical and stylistic context: how each work relates to its period, "considering both its compositional style and the performance conventions of the time"**; (4) structure: form, keys, melodic and harmonic language, climax points; (5) the construction and development of the instrument and what it means for the repertoire (covered by F8). From Grade 7 on, "style" is defined as "texture, phrasing, articulation, use of dynamics, motif, harmony, ornamentation, tempo etc." |
| AMEB Piano Syllabus 2026 | `AMEB Syllabus/Piano Syllabus 2026.pdf`, AMusA p. 79, LMusA p. 81 | points to the Manual's general-knowledge section for Level 3 |
| ABRSM LRSM (Performance) | `ABRSM/Syllabus/Performance LRSM and FRSM Qualification Specification from 2024 English.pdf`, Unit 2 "Performance in Context", pp. 14-15 | No viva. A 2000-word written submission or a 10-minute video on ONE of four options: informing your audience (composer background, the work's place in the composer's output, "supporting detail concerning musical periods and styles", structure, character); detailed programme analysis (context and analysis; performance history; the instrument's development); programming (contrasts of periods and styles); preparation (research that informed the interpretation). The performance itself is marked for "stylistic awareness". DipABRSM / ARSM: only the ARSM repertoire list is in the repo; DipABRSM is not (its viva, if still offered, not checked: 모름) |
| Trinity ATCL, LTCL, FTCL | `Trinity/Syllabus/Classical Music Performance Diplomas Syllabus.pdf` (2024), pp. 19-21 and the marking scheme | No viva. ATCL / LTCL: a written programme (titles, timings; "detailed notes on the pieces are not required"), 4 marks for programme and planning (balance, "a contrast of styles"); the performance marked for "stylistic use of articulation, phrasing and detail". FTCL: programme notes of 1,200-1,600 words: "the musical and historical context of the pieces, their structure and form, and significant musical elements" |

**What this means for every episode:** one style point a candidate can (a) hear, (b) explain in a sentence, (c) show in
their own piece, (d) say what it changes in their playing ("the performance conventions of the time"), and (e) write up for
a programme note or a Unit 2 submission. Hence the fixed parts below.

The app's own diploma rooms are reused, not repeated: drills' "Knowing Your Pieces, Grade 8 and Diplomas"
(`_workspace/concept-book-kit/sc/pieces8.code.js`: the viva card "Which performance conventions of the time shape how you
play it?" with "ornaments, pedal, rubato, touch, repeats"; the era traits; the diploma sheet per piece) and "The Piano's
Story, Grade 8 and Diplomas" (`sc/ps8.code.js`, `sc/research33-2-piano.md`). Each episode's viva questions are written so
they slot into that room's viva cards later (Dollhouse's call).

## The fixed parts of an episode (same in every season)
1. **Listen first** (sound before words): one short sound example, a question.
2. **Background** that helps understand pieces of the period (a few sentences).
3. **Good to know** (ONE fact) leading to **"so we play it like this"**.
4. **Composer stories**: one or two casual anecdotes, told with fun, each from a checked source.
5. **True or not?** where a popular myth fits (the answer with its source).
6. **Worked examples** from real public-domain pieces, step by step, with sound.
7. **Say it in your own words**, with a short model answer.
8. **Viva / programme-note questions**: two or three likely questions with answer outlines.
Format: two Handbook-look pages (the Handbook's own head and fit script), storybook audio with the Handbook voices
(Kokoro bm_george 0.98 the Butler, bf_isabella 1.06 Clara, en-gb; FluidR3 piano and GM harpsichord), phrase
highlights by forced alignment, a held Learn page per episode. Rules: every fact and anecdote from a checked source in
`SOURCES.md` (period treatises, museums, universities, published scholarship, the composer's own manuscripts); anything
unchecked is left out; a doubtful famous story only if a source itself says it may not be true, and then said plainly; no
new metaphors; her book rules (navy and coral, Clara and the Butler, short lines).

## The seasons (29 episodes)
| Season | # | Episode (one topic) | Worked examples (public domain) | Not F8 |
|---|---|---|---|---|
| **1 Baroque** (about 1600-1750) | 1 | **The little signs: ornaments** (SAMPLE, built) | Bach's own ornament table (1720); Invention No. 1 BWV 772 | F8 has touch, not ornaments |
| | 2 | Dances in a suite: allemande, courante, sarabande, gigue; minuet, bourrée, gavotte | French Suites, Partitas | |
| | 3 | Voices that chase: invention and fugue (subject, answer, episode) | Inventions, WTC Book 1 | |
| | 4 | One mood a movement: the "affections", steady pulse, terraced contrasts | Handel suites, Bach | |
| | 5 | The bass that never stops: figured bass and continuo | a Handel or Corelli movement | |
| | 6 | France, Italy, Spain: Couperin's named pieces, Rameau, Scarlatti's sonatas | Couperin, Scarlatti | |
| **2 Classical** (about 1750-1820) | 1 | Tune and accompaniment: the galant style and the Alberti bass | Mozart K. 545, Clementi sonatinas | |
| | 2 | Sonata form: a drama of two keys | Haydn, Mozart, early Beethoven | |
| | 3 | Slurs and dots: articulation as written in the Classical phrase | Mozart, Haydn | F8 ep. 2 says "light and clear" only |
| | 4 | Haydn's jokes: surprise, silence, the false ending | Haydn sonatas, the "Surprise" | |
| | 5 | The piano sings opera: Mozart's melodies and their ornaments | Mozart sonatas, variations | |
| | 6 | Beethoven's contrasts: sf, sudden p, the long crescendo | Pathétique, op. 49 | F8 ep. 3 has his pedal only |
| **3 Romantic** (about 1820-1900) | 1 | Pictures and poems: the character piece and its title | Schumann, Mendelssohn Songs without Words | |
| | 2 | Stolen time: rubato, in the sources | Chopin nocturnes, mazurkas | F8 ep. 4 names rubato only |
| | 3 | Music of nations: mazurka, polonaise, Norwegian dances | Chopin, Grieg | |
| | 4 | The virtuoso: Liszt and the recital | Liszt consolations, études | |
| | 5 | The song at the piano: Schubert and the Lied | Schubert impromptus | |
| | 6 | Old forms, new heart: Brahms | Brahms intermezzi | |
| **4 Impressionism to 20th century** (about 1890-1950) | 1 | New scales: whole tone, pentatonic, modes | Debussy Préludes | F8 ep. 5 has titles and pedal only |
| | 2 | Clockwork and lace: Ravel's precision | Ravel (public domain in Australia; check elsewhere) | |
| | 3 | Simple and strange: Satie | Gymnopédies, Gnossiennes | |
| | 4 | Folk songs collected: Bartók and Kodály | Bartók For Children, Mikrokosmos (check copyright per country) | |
| | 5 | Machines and wit: Prokofiev, Shostakovich | short pieces (check copyright per country) | |
| | 6 | Jazz meets the concert hall: ragtime, Gershwin, Debussy's Cakewalk | Joplin, Debussy | |
| **5 Contemporary, with Australian composers** (about 1950-today) | 1 | Repetition that moves: minimalism | described in words (works in copyright) | |
| | 2 | Inside the piano: prepared piano, plucked strings | described in words | |
| | 3 | Australian voices I: Miriam Hyde, Margaret Sutherland, Dulcie Holland | words + a few bars only with a licence; else described | |
| | 4 | Australian voices II: Peter Sculthorpe, Ross Edwards, Carl Vine, Elena Kats-Chernin | as above | |
| | 5 | Reading a modern score: no key signature, changing metre, new signs | invented examples in her own notation | |
Australian composers and AMEB lists: each name to be checked against the AMEB 2026 Piano Syllabus lists (`AMEB
Syllabus/Piano Syllabus 2026.pdf`) when the season is built; the names above are candidates, not claims.

## Size of the whole series
- 29 episodes. Each: 2 Handbook-look pages, 7 clips, about 5-7 minutes of audio (the sample: see README), 4-8 sound
  examples, one held Learn page.
- About 58 pages and about 3 hours of audio in all; 29 sources sections (SOURCES.md grows by season).
- Work: one episode per run (research + build + fresh review + checks), so about 29 runs; seasons 1-4 can use
  public-domain scores; season 5 mostly words (copyright).
- Order: Baroque first (diploma candidates come for the lists; the sample is Baroque), then Classical, Romantic,
  Impressionism to 20th century, Contemporary.

## Later candidate: "Harmony by hand" (same episode format)
Built on Learn Parts VI (chords, 10 chapters), VII (harmony, 7) and X (non-chord notes). Each episode one progression: hear
it in a known public-domain piece; why it sounds so (short definition); play it at the keys (smooth voice leading, right
hand chord + left hand bass: keyboard harmony); move it to other keys; worked examples from real pieces, step by step;
"say it in your own words" (her 14:59: make every term your own, for viva voce and essays); viva questions only where a
syllabus asks them. First episode: **I-IV-V-I by hand**. Not started; after her review of the Baroque sample.

## Questions for the Director
1. The series name: "Styles through time" (working title) or another? Rec. keep.
2. Two pages per episode (the eight fixed parts do not fit one). Rec. keep two.
3. Season 5 (contemporary, Australian): mostly words, since the scores are in copyright. Rec. yes; a licence later only
   if she wants score extracts.
4. DipABRSM: its syllabus is not in the repo; checked boards are AMEB, ABRSM LRSM/FRSM and Trinity. Rec. add the
   DipABRSM PDF to `ABRSM/Syllabus/` if she teaches it.
