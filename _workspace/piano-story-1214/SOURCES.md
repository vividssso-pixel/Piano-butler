# The piano's story (F8): every fact and its source

Rule (Director's note, 14 Dec 13:57): facts only from `_workspace/concept-book-kit/sc/research33-2-piano.md` (R33),
including its list "Already in the app (PIANO_TIMELINE, checked earlier)" (R33-app). Facts that list does not hold are
marked **NEW SOURCE** below: they come from The Met (the source R33 already uses for Vienna) and are **for the Director to
confirm** (see README, "For the Director").

| # | Fact as said on the pages or in the audio | Source |
|---|---|---|
| F1 | Cristofori, Florence, the first piano about 1700 (lead, audio "around seventeen hundred"); "a court musician’s note gives the year … 1700" | R33-app ("Cristofori c. 1700 in Florence"); the note: **NEW SOURCE** The Met, "The Piano: The Pianofortes of Bartolomeo Cristofori (1655–1731)" (Meccoli's note: first made by Cristofori in 1700) https://www.metmuseum.org/essays/the-piano-the-pianofortes-of-bartolomeo-cristofori-1655-1731 |
| F2 | He looked after the harpsichords of the Medici court in Florence | **NEW SOURCE** The Met essay above (appointed 1688 to the Florentine court of Grand Prince Ferdinando de' Medici to care for its harpsichords) |
| F3 | In 1711 a writer called it "gravicembalo col piano e forte", a harpsichord with soft and loud: pianoforte | **NEW SOURCE** The Met essay above (Scipione Maffei, 1711) |
| F4 | Three Cristofori pianos survive: 1720, 1722, 1726 | R33-app |
| F5 | Harpsichord: a quill plucks the string (jack and quill) | **NEW SOURCE** The Met essay above ("jack and quill action of the harpsichord"); The Met, "Spotlight: Inventing the Piano" https://www.metmuseum.org/perspectives/inventing-cristofori-piano ("little quills to pluck the strings") |
| F6 | Harpsichord: little change of loudness from the finger | **NEW SOURCE** The Met essay above (Giustini's 1732 sonatas ask for "più forte and più piano, fine dynamic gradations impossible to execute on a harpsichord") |
| F7 | Clavichord: a brass tangent presses up against the string and stays on it while the key is held; very quiet; a narrow range of softer and louder | **NEW SOURCE** The Met, Clavichord attributed to Christian Kintzing, 1763 (object 503271) https://www.metmuseum.org/art/collection/search/503271 ; Wikipedia, "Clavichord" (brass tangent stays in contact as long as the key is held) |
| F8 | Piano: a hammer strikes the string and falls straight back (escapement); soft to loud from the finger | **NEW SOURCE** The Met essay above (escapement lets the hammer fall away from the string instantly; hammer action capable of gradations of soft and loud) |
| F9 | Mozart's own piano was made in Vienna by Anton Walter (about 1782-1785; he bought it about 1783), about sixty years after 1720 | R33 §1 (Walter in Vienna; Mozart bought a Walter about 1783) and §3 (his own Walter, c. 1782-1785) |
| F10 | 61 keys, five octaves, the common compass to about 1790 (audio: "by Mozart’s time"); Mozart all his life | R33 §2 table (F1-F6, 61 keys, to c. 1790, "Mozart all his life") |
| F11 | 85 keys about 1850 | R33 §2 table (A0-A7, 85, grands c. 1850 to the late 20th century) |
| F12 | 88 keys by the 1880s, as today | R33-app ("88 keys by the 1880s"); R33 §2 (A0-C8, 88, modern instruments) |
| F13 | the keyboard grew at both ends (lower bass, higher treble) | R33 §2 table (F1-F6 → A0-C8) |
| F14 | a hand stop, then a knee lever lifted the dampers; the knee lever about 1765 | R33 §3 (in Germany a knee lever replaced the hand stop about 1765); page and audio both say "in Germany" |
| F15 | after 1810 pedals for the feet replaced knee levers | R33 §3 ("After 1810 pedals replaced knee levers", Fortepian) |
| F16 | Mozart's piano had knee levers (two), a light touch | R33 §3 (his Walter had two knee levers); R33 §1 (Viennese action, "pleasant light elastic touch", the pianos of Haydn, Mozart, Beethoven) |
| F17 | Erard's double escapement, patented 1821; repeating notes quickly; still used today in a modified form | R33 §1 (repetition lever "facilitated rapidly repeating notes"; patented 1808 and 1821) and §4 ("used till today in a modified form") |
| F18 | Henri Pape patented felt hammers in 1826 | R33 §4 |
| F19 | Chickering, a one-piece iron frame for the grand, 1843 | R33 §4 |
| F20 | Keep Mozart light and clear, with little pedal; "as the Musical periods page says" | Handbook p. 125 (Classical: pedal light, time steady, touch neat), not a new fact |

## Left out (asked for in the note, but not in R33 and not found well enough)
- **"The singing tone"** from iron and felt: R33 says felt "prevailed" and gives the iron-frame dates, but nothing about
  the tone they gave. Left out of the page and the audio.
- Why an iron frame matters (string tension): not in R33. Left out.
- Una corda and sostenuto history (R33 §3 has them): not used, to keep two pages to one idea each.

## Sounds
- Harpsichord: FluidSynth, FluidR3_GM program 6 (Harpsichord), the same SoundFont the book audio uses for its piano
  (audio.py `_pnote`). Not a recording of a real instrument.
- Piano soft / loud, pedal off / on, fast repeated note: the book audio's own piano (audio.py `piano`, `piano_ped`).
