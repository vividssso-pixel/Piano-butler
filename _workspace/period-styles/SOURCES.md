# Styles through time: sources (season 1, Baroque; episode 1 built 14 Dec 2026)

Rule (Director's note 14 Dec 18:53; her 14:45 "사실에 근거 꼭"): every fact and anecdote on the pages and in the audio
comes from a source below, opened by this run on 14 Dec 2026 (the fetched wording in quotation marks where it matters).
Anything that could not be checked is left out (list at the end). No new metaphors. Syllabus files are read from the repo.

## Syllabus sources (PLAN.md)
| Key | Source |
|---|---|
| AMEB-M | `AMEB Syllabus/2026 AMEB Manual of Syllabuses (Music) (digital).pdf`, section 23 "General Knowledge Test Requirements", p. xii (pdftotext 14 Dec): Level 3, Associate Diploma and Licentiate Diploma: "Historical and stylistic context: how each work relates to the period from which it arises, considering both its compositional style and the performance conventions of the time"; Grade 7 on: style = "texture, phrasing, articulation, use of dynamics, motif, harmony, ornamentation, tempo etc." |
| AMEB-P | `AMEB Syllabus/Piano Syllabus 2026.pdf`, contents: Level 3 AMusA p. 79, LMusA p. 81 |
| ABRSM-L | `ABRSM/Syllabus/Performance LRSM and FRSM Qualification Specification from 2024 English.pdf` (Version 1, November 2023), Unit 2 "Performance in Context" topics, pp. 14-15: 2000 words (± 10%) or 10 minutes; Option 1 includes "supporting detail concerning musical periods and styles" |
| TCL-D | `Trinity/Syllabus/Classical Music Performance Diplomas Syllabus.pdf` (© 2024): ATCL/LTCL written programme ("detailed notes on the pieces are not required"), FTCL programme notes 1,200-1,600 words ("the musical and historical context of the pieces, their structure and form, and significant musical elements"); assessment "stylistic use of articulation, phrasing and detail" |

## Episode sources
| Key | Source |
|---|---|
| EXP | J. S. Bach, "Explication unterschiedlicher Zeichen, so gewisse manieren artig zu spielen, andeuten", in the *Clavier-Büchlein vor Wilhelm Friedemann Bach* (1720). Transcription of the realizations by S. Rasmussen, CCARH (Center for Computer Assisted Research in the Humanities, Stanford), MuseData: https://esf.ccarh.org/MuseData-Ed-202003/baroque/bach/rasmuss/doc/explicat (gloss "Explanation of various signs, suggesting how to play certain ornaments nicely"; "The original is written on a double staff, with a quarter note marked with the sign for each ornament in the upper staff and a written-out realization of the ornament in the lower"; 13 ornaments in this order: Trillo, Mordant, Trillo u. Mordant, Cadence, Doppelt-Cadence, …). Realizations read from the encoded data: Trillo D5 C5 D5 C5 D5 C5; Mordant C5 B4 C5; Cadence D5 C5 B4 C5 (all on the written note C5). The autograph scan: IMSLP "Explication unterschiedlicher Zeichen (Bach, Johann Sebastian)", "PDF scanned by Yale University", https://imslp.org/wiki/Explication_unterschiedlicher_Zeichen_(Bach,_Johann_Sebastian) |
| PENN | University of Pennsylvania Libraries, catalogue record of the facsimile *Clavier-Büchlein vor Wilhelm Friedemann Bach*, ed. Ralph Kirkpatrick (1959), https://find.library.upenn.edu/catalog/99626953503681: "Reproduced from the holograph, principally in the hand of J. S. Bach, in the Library of the School of Music, Yale University"; "on t.p. of holograph: 'angefangen in Cöthen den 22. Januar Aō. 1720.'" |
| NDB | Deutsche Biographie (Neue Deutsche Biographie), "Bach, Wilhelm Friedemann", https://www.deutsche-biographie.de/118505548.html: "* 22.11.1710 Weimar". So on 22 January 1720 he was nine (also the Wolff edition's catalogue note, UNT Libraries, "compiled for the nine-year-old W. F. Bach", seen in the search result for https://discover.library.unt.edu/catalog/b7444415) |
| HEN-INV | G. Henle Verlag, Bach, *Inventions and Sinfonias*, ed. Ullrich Scheideler (Berlin, autumn 2014), preface / sources, https://www.henle.de/media/0c/f0/d2/1697725683/1592-1697725683-sync.pdf: source A1 "Autograph version of almost all of the individual pieces, contained within the Clavier-Büchlein vor Wilhelm Friedemann Bach"; "The Clavier-Büchlein was begun in 1720, and the Inventions and Sinfonias were probably entered around 1722/23"; the autograph at Yale University (New Haven) |
| MUT | Bach, Invention No. 1, BWV 772, Mutopia Project LilyPond source after the Bach-Gesellschaft edition, https://www.mutopiaproject.org/ftp/BachJS/BWV772/bach-invention-01/bach-invention-01.ly: upper voice bar 1 `r16 c[ d e] f[ d e c] g'8[ c b^\prall c]` (= C4 D4 E4 F4 D4 E4 C4, then G4 C5 B4 C5 with a short trill sign on the B); bar 5 `a8[ d,] c'8.[^\mordent d16] b[ a g fis] …` (a mordent on the dotted-quaver C5) |
| CPEB1 | C. P. E. Bach, *Versuch über die wahre Art das Clavier zu spielen*, Part 1 (Berlin 1753), ch. 2 "Von den Manieren", section 1, §1, German text and English translation, C. P. E. Bach: The Complete Works (Packard Humanities Institute), https://versuch.cpebach.org/v-html/part-I/chapter-2/section-1/I-2-1-p1.html: ornaments are indispensable; "they connect the notes, animate them, lend special emphasis and weight to them if needed" |
| CPEB5 | The same, ch. 2, section 3 "Von den Trillern", §5, https://versuch.cpebach.org/v-html/part-I/chapter-2/section-3/I-2-3-p5.html: "Er nimmt allezeit seinen Anfang von der Secunde über den Ton" (the trill always begins on the second above the note). That C. P. E. Bach is J. S. Bach's son: F8's source (SOURCES.md of `_workspace/piano-story-1214/`, CPEB row) |
| CPEB30 | The same, ch. 2, section 3, §30 (the half trill, Pralltriller), https://versuch.cpebach.org/v-html/part-I/chapter-2/section-3/I-2-3-p30.html: in its example the notes before the short trill are tied, "connected by ties", so the upper note is not struck again. Used for Invention No. 1 bar 1 (the C before the B is held on as the trill's upper note) |
| DIRST | Matthew Dirst, *Engaging Bach: The Keyboard Legacy from Marpurg to Mendelssohn* (Cambridge University Press), excerpt https://assets.cambridge.org/97805216/51608/excerpt/9780521651608_excerpt.pdf: in May 1737 an anonymous letter in Scheibe's *Critischer Musikus*, written by Scheibe himself, said the "most eminent of the music makers" had little "natural melody", and that his thick counterpoint and written-out ornaments obscured the beauty of the music (paraphrased, not quoted beyond the two short phrases) |
| BPMD | Bach Printed Music Database (Baldwin Wallace University Riemenschneider Bach Institute), record 13565, https://bachbib.bw.edu/script/bach2.pl?23=13565: Scheibe, "Letter from an Able Musikant Abroad", *Critische Musicus*, vol. 1, no. 6 (14 May 1737), pp. 46-47. Also Chapin (Cardiff, ORCA 15039): the sixth issue of 14 May 1737 criticized J. S. Bach |
| NBS | Netherlands Bach Society, "Minuet in G major and G minor, BWV Anhang 114-115", https://www.bachvereniging.nl/en/bwv/bwv-114-115-anhang: "Anna Magdalena copied two minuets (BWV Anhang 114 & 115) from an extensive suite by Christian Petzold, a man you could safely call a confidant of the Bachs"; "These minuets have long been attributed to Johann Sebastian Bach, but were composed by Christian Petzold (1677 - 1733)"; the notebook series "Notenbüchlein für Anna Magdalena Bach" |

## Facts, as said on the pages and in the audio
| # | Fact | Source |
|---|---|---|
| 0 | (cut after the review: "the player knew what each sign meant", no source) | — |
| 1 | Baroque music is full of small signs over the notes; each asks for an ornament, a few quick notes around the main note | EXP (the table pairs each sign with its notes); CPEB1 |
| 2 | 1753, C. P. E. Bach (J. S. Bach's son): ornaments are indispensable; they connect the notes, bring them to life, and give them weight where needed | CPEB1 (paraphrase of the PHI translation) |
| 3 | 22 January 1720, Köthen (Bach wrote "Cöthen"): Bach began a keyboard book for his eldest son Wilhelm Friedemann; Friedemann was nine | PENN (date, place); NDB (born 22 Nov 1710); "eldest son": note A |
| 4 | In it: a table, "Explanation of various signs, showing how to play certain ornaments nicely"; each sign over a note, the notes to play written out below it | EXP (CCARH gloss "suggesting how to play"; double staff, sign above, realization below). ("Near the front" was cut after the review: only a search result supported it) |
| 5 | Probably around 1722-23, early versions of the Inventions went into the same book | HEN-INV |
| 6 | The book is at Yale University | PENN; HEN-INV |
| 7 | Bach's table: trill on C = D C D C D C (starts on the note above); mordent = C B C (the note, one step down, back); "cadence" (a turn) = D C B C | EXP |
| 8 | C. P. E. Bach, 1753: a trill always begins on the note above | CPEB5 |
| 9 | So in Bach we start a trill on the upper note | 7 + 8 (the episode's good-to-know; stated as how we play it, from the two sources) |
| 10 | Invention No. 1: bar 1 right hand C D E F D E C, then G C B C with a short trill sign on the B; the C before it is already the note above, so it is held on into the trill: (C) B C B, then C | MUT (notes and sign); 7, 8 and CPEB30 (the upper note tied, not struck again); the exact number of quick notes is the run's example |
| 11 | Bar 5: a dotted C with a mordent sign: C B C quickly, then hold | MUT; 7 |
| 12 | 14 May 1737: Johann Adolph Scheibe, critic, in an unsigned letter in his magazine *Der critische Musicus* (the database's spelling), about "the most eminent of the music makers", meaning Bach | BPMD; DIRST; Chapin |
| 13 | One complaint: Bach wrote his ornaments out in full notes; this, with his thick counterpoint, hid the beauty of the music | DIRST ("thick counterpoint and written-out ornaments obscured the beauty and perfection of a more natural art") |
| 14 | True or not: "Bach wrote the Minuet in G major". Not true: Anna Magdalena Bach copied it into her notebook from a suite by Christian Petzold, a musician the Bach family knew well; long thought to be Bach's | NBS ("confidant of the Bachs"; "long been attributed") |
| 15 | (15 Dec, audio only) C. P. E. Bach's book's title in English: *Essay on the True Art of Playing Keyboard Instruments* | W. J. Mitchell's translation (New York 1949), the title as given in F8's CPEB row (Bilson 1995; The Spectator 1950 review of the translation) and on versuch.cpebach.org (CPEB1) |
| 16 | (15 Dec, audio only) Bach's table has thirteen signs; three are shown | EXP ("13 ornaments in this order") |
| 17 | (15 Dec, audio only) The Scheibe story told as a riddle: an unsigned letter in a magazine; about "the most eminent of the music makers", meaning Bach; written by the critic Scheibe in his own magazine | DIRST ("an anonymous letter in Scheibe's Critischer Musikus, written by Scheibe himself"); BPMD (date, issue) |

Note A: "eldest son": Wilhelm Friedemann was J. S. Bach's eldest son: Deutsche Biographie (NDB genealogy, "ältester Sohn" in the ADB entry https://www.deutsche-biographie.de/sfz1706.html, "Joh. Seb. Bach's ältester Sohn"). (The ADB of 1875 also says his birthday was not known; the NDB gives 22 Nov 1710; the age "nine" follows NDB and the Wolff edition's "nine-year-old".)
Note B: Petzold's post (organist in Dresden, Wikipedia) is not said: only NBS's "confidant of the Bachs" is used ("a musician the Bach family knew well").

## Left out (not checked, or not needed)
- Forkel's story that the Goldberg Variations were written for a sleepless count (a doubtful famous story; not needed here).
- That Scheibe had been Bach's pupil (sources differ; Chapin says "former teacher"; left out).
- That Baroque trills start "on the beat" and that later (Classical, Romantic) trills start on the main note: not checked in a source this run; left for the Classical season.
- Couperin's and Rameau's ornament tables (season 1, episode 6).

## 15 Dec 2026: the fun rewrite (Director's note 13:17; claude/fun-rule-2026-12-15.md)
Every added line is Clara's question, guess or opinion, or a Butler reply that adds no fact, except rows 15-17. "Poor
Petzold" / "Lucky Petzold. Now you know his name." rest on row 14; "Blink and you miss it" on row 10 (a short trill).

## 15 Dec 2026 17:06: version B, the bold version (Director's note 17:06; her 17:05-17:06 "B")
Same facts as rows 1-17; the structure changes (riddle first and answered at the end; guess games; 'play it wrong' demos;
the Butler's dramatic pause as a running gag; a cliffhanger). Script: build_audio_b.py (clips_b.txt). The fresh review's
fixes (17:50) are applied: the riddle promises the twist, not a name; "wrong" only "for Bach" / "in Bach's table"; the pedal demo
described as a sound only; "counterpoint" not said; the cliffhanger from NBS, not a list of dances.
| # | Fact or line | Source |
|---|---|---|
| 18 | The riddle: "In 1737, someone wrote in a magazine that Bach's music hid its own beauty"; "someone who wrote a letter to his own magazine, without signing it"; answered at the end: the critic Johann Adolph Scheibe | rows 12, 13, 17 (DIRST, BPMD) |
| 19 | The 'wrong' demos, each said against Bach's table only: the trill started on its main note C ("the wrong way, for Bach"; the table starts above: EXP; "always": CPEB5); the mordent upside down (the table's Mordant goes down: EXP); the turn backwards (Bach's cadence sign starts above: EXP); bar 1 under a held pedal (said only as what is heard: "every note rings into the next") | EXP, CPEB5, MUT; the pedal line describes the sound, no claim about instruments or history |
| 20 | Practise a trill slowly, then faster | the episode's own task (A, "Your little task"), not a historical claim |
| 21 | Cliffhanger: "Petzold's minuet came from a suite" | NBS ("copied two minuets … from an extensive suite by Christian Petzold"); episode two (suites) is PLAN.md's plan, said as a teaser only |
Not said in B (was in A): "with his thick counterpoint" (B says "this, the letter said, hid the beauty of the music", row 13 shortened).
