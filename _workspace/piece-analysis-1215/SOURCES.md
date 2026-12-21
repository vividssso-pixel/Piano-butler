# Piece analysis: sources (15 Dec 2026)

Every fact on the three held pages and in their audio, with where it was read. All opened on 15 Dec 2026.
Bar numbers were counted on the cited public-domain score (rendered page by page in her Chrome, read-only) and,
for Mozart and Chopin, also computed by LilyPond from the Mutopia Project transcriptions of the same notes
(`count-bars.txt`). Anything that could not be checked was left out (list at the end).

## Scores (the examples are engraved by us from these; nothing is copied from a modern edition)
| Id | Score | Where |
|---|---|---|
| BGA | J. S. Bach, *Fantasie* c-moll, Bach-Gesellschaft Ausgabe Bd. 36 (ed. Ernst Naumann), Leipzig: Breitkopf & Härtel, 1890, pp. 145-147, plate B.W. XXXVI | IMSLP #03273, file IMSLP03273-Bach_-_BGA_-_BWV_906_Fantasie.pdf (3 pp.), "PDF scanned by Unknown", uploaded by Peter (2007/1/16); IMSLP's copyright line: **Public Domain** (imslp.org/wiki/Fantasia_and_Fugue_in_C_minor,_BWV_906_(Bach,_Johann_Sebastian), read 16 Dec 2026). Shown whole on the page since 16 Dec |
| AMA | W. A. Mozart, Sonata in C, K. 545, *Mozarts Werke* Serie 20, Leipzig: Breitkopf & Härtel, 1878, pp. 174-181 (Rondo pp. 180-181), plate W.A.M. 545 | IMSLP #56442, file IMSLP56442-PMLP01855-Mozart_Werke_Breitkopf_Serie_20_KV545.pdf (8 pp.), "PDF scanned by PL-LZu", uploaded by piupianissimo (2010/2/18); **Public Domain** (imslp.org/wiki/Piano_Sonata_No.16_in_C_major,_K.545_(Mozart,_Wolfgang_Amadeus), read 16 Dec 2026). Its pages 7-8 (pp. 180-181) shown whole |
| BB | F. Chopin, *Trois Nouvelles Études* No. 1, *Oeuvres complètes* Bd. 1 (ed. Karl Klindworth), Berlin: Bote & Bock, [1880], pp. 128-129, plate 12212a-c | IMSLP #534803, file IMSLP534803-PMLP2634-Chopin_-_3NEW_1_(etc).pdf (6 pp.), "PDF scanned by Unknown", listed with Feldmahler (2006/2/20) on the work page (copied as IMSLP prints it; the index number is later than that date); **Public Domain** (imslp.org/wiki/3_Nouvelles_études,_B.130_(Chopin,_Frédéric), read 16 Dec 2026). Its pages 1-2 (pp. 128-129) shown whole, deskewed 0.1° and 0.4° |
| MUT-M | Mutopia Project, Mozart K. 545 third movement (LilyPond, CC BY-SA; used only to count bars, not copied) | github.com/MutopiaProject, ftp/MozartWA/KV545/K545-3 |
| MUT-C | Mutopia Project, Chopin Trois Nouvelles Études No. 1, typeset from BB (LilyPond, CC0) | ftp/ChopinFF/B130 |

## Bach, Fantasia in C minor, BWV 906
| # | Fact | Source |
|---|---|---|
| B1 | Autograph headed "Fantasia per il Cembalo di G. S. Bach"; dated between 1726 and 1731; Bach Choir of Bethlehem's copy, at the Morgan Library | Morgan Library record 114170 (themorgan.org/node/1219831) |
| B2 | Two autographs survive: one with the fantasia alone (dated by watermarks to about 1728-1730), one of about 1738 with the fugue, which is incomplete; the second is a fair copy, nearly without corrections; Schulze links it to Bach's 1738 Dresden visit | en.wikipedia.org "Fantasia and Fugue in C minor, BWV 906" (citing Bach Digital); Deutsche Digitale Bibliothek, SLUB Dresden Mus.2405-T-52, "[ca. 1738]" |
| B3 | The fugue's manuscript "ends abruptly in the middle of a page" | Netherlands Bach Society, bachvereniging.nl/en/bwv/bwv-906 |
| B4 | Had it not survived in two manuscripts in Bach's own hand, it might have been attributed to C. P. E. or W. F. Bach; triplets and hand crossings were features of the sons' music | Netherlands Bach Society, as B3 |
| B5 | Forkel (1802) called it "rather the Allegro of a Sonata" | Forkel, tr. Terry (1920) pp. 127-128, via Wikipedia (as B2) |
| B6 | Cast in a three-part sonata form; hand-crossing figures and running triplets; highly chromatic | Schulenberg, *The Keyboard Music of J. S. Bach* (2006) pp. 153-154, via Wikipedia (as B2) |
| B7 | Bach worked in Leipzig from 1723 | Wikipedia (as B2: "during his tenure in Leipzig (1723-1750)") |
| B8 | Common time; C minor ("C-moll"); 40 bars; repeat signs at the end of bar 16 and bar 40, the second half starts at bar 17; bar 16 ends on G (right hand G, left hand G with B♮ D) | BGA, counted |
| B9 | Bars 1, 2, 3 open with the same falling shape: C G E♭, C G E♭, C (bar 1; corrected 16 Dec by the fresh reviewer, was "A♭ G E♭"); B♭ G E♮, C G E♮, C (bar 2); A♭ F D, B♮ F D, B♮ (bar 3) | BGA p. 145 |
| B10 | Bars 9-13: quaver chords written on top of the treble staff over running semiquavers, single bass notes below (the hand-crossing figure) | BGA pp. 145-146 |
| B11 | Bar 17: the falling opening again, from G (G D B♭, G D B♭, G); bar 34: the opening back in C minor (bars 34-35 = bars 1-2) | BGA pp. 146-147 |
| B12 | From the last beat of bar 28 to the end of bar 32 both staves are in the treble clef (corrected 16 Dec: the clef stands before bar 28's last left-hand note); the left hand back in the bass clef at the end of bar 32 | BGA p. 147 |
| B13 | Ornament signs: trills (w) and trills with a hook at the start (bars 1, 2, 17, 18, 34, 35, 37); small accidentals in brackets printed under some signs (between sign and note: left hand bars 1, 2, 4; bar 37); a turn sign in bar 37 | BGA (corrected 16 Dec: "above" to under) |
| B14 | No dynamics and no tempo word in this score | BGA, read |
| B15 | Bach's table of ornaments (Clavier-Büchlein for W. F. Bach, 1720): the trill starts on the note above | `_workspace/period-styles/SOURCES.md` (Baroque 1) |
| B16 | On a harpsichord, pressing harder does not make a note louder | `_workspace/piano-story-1214/SOURCES.md` (F8) |

## Mozart, Sonata in C, K. 545, third movement (Rondo)
| # | Fact | Source |
|---|---|---|
| M1 | Entered in Mozart's own catalogue on 26 June 1788 as "Eine kleine klavier Sonate für anfänger" (a little keyboard sonata for beginners); the same date as Symphony No. 39 | en.wikipedia.org "Piano Sonata No. 16 (Mozart)"; the catalogue is British Library Zweig MS 63 (searcharchives.bl.uk, Verzeichnüss 1784-1791) |
| M2 | Symphonies 39, 40, 41 entered on 26 June, 25 July and 10 August 1788 | en.wikipedia.org "Mozart's personal catalog of works" |
| M3 | Who it was written for, and why, is not known | Wikipedia (as M1: "the circumstances of its composition are unknown") |
| M4 | First published in 1805; nicknamed "Sonata facile" | Wikipedia (as M1); IMSLP lists Mainz: Zulehner, [1805] |
| M6 | Rondo, Allegretto, 2/4, C major; 73 bars; A: upbeat to bar 1 - bar 8 (with repeat); B: bar 8 - bar 20 (G major from bar 8, F♯; scales climbing back from bar 16); A: upbeat in bar 20 - bar 28; C: bar 28 - bar 52 (A minor, G♯; the turning figure E D♯ F E from bar 29); fermata in bar 52; A: upbeat in bar 52 - bar 60, "poco f"; coda bar 60 - bar 73, "legato" printed in bar 60 (beat 2, where the coda's left-hand semiquavers begin; corrected 16 Dec from "from bar 61") | AMA pp. 180-181, counted; MUT-M bar numbers by LilyPond (count-bars.txt) |
| M7 | Dynamics and words in AMA: mf (upbeat), p (bar 2), f (bar 4); cresc.; sfp (bar 44); poco f (bar 52); legato (left hand, bar 8 after the repeat sign, where B begins; and bar 60) | AMA (corrected 16 Dec: the earlier "bar 9" was the bar after; checked on the scan by the run and a fresh reviewer) |
| M7b | The 1878 score's dynamics and words above were read on its pp. 180-181; other editions differ (the Mutopia transcription, from an unnamed edition, has p at the start, mp at bar 44 and no sfp or legato) | AMA vs MUT-M |
| M8 | The tune's phrases: bars 1-4 and 5-8 | AMA (the slur and the f in bar 4; the same upbeat chords start bar 5) |
| M9 | Our note-for-note encoding of AMA pp. 180-181 (rondo/body.ly, 16 Dec 2026), checked system by system against the scan by the run (cmp images) and by a fresh reviewer (review-3.md: 3 notes and a missing cresc. fixed). Keys read from those notes: G major bars 8-20 (F♯, G major chords); A minor bars 28-52 (G♯, E and A minor chords); D minor bars 33-34 and 46-47 (left hand D-F and A chords, C♯, B♭); bar 19 chromatic A-A♭-G-F♯; arpeggios of E and A minor bars 36-39; Alberti bass bars 8-11 (C-G-E-G) and 60-67 | AMA; rondo/body.ly |
| M10 | The 1878 score: the Andante (p. 177) is in 3/4 with one sharp, p dolce, beginning on B over a G major left hand (G major); in the Rondo the coda begins in bar 60 | AMA (BSB bsb11363278 scan 187, read 21 Dec in her Chrome); M6 |
| KV | KV 545: Vienna, 26 June 1788; movements Allegro, Andante, Allegretto; first print Vienna 1805 | Köchel Catalogue online, Mozarteum, kv.mozarteum.at/en/work/sonata-in-c-for-clavier-6255 (read 21 Dec) |
| KVS | The symphony the most important orchestral genre of the Classical period; three symphonies in summer 1788, among them the Jupiter Symphony, KV 551 | Köchel Catalogue online, kv.mozarteum.at/en/work/symphony-in-g-minor-6309 |
| KVQ | Mozart dedicated six string quartets (Opus 10) to Haydn; a string quartet is for 2 violins, viola and violoncello | Köchel Catalogue online, kv.mozarteum.at/en/work/5855 and KV 428 (…-5183) |
| MB+ | Born Salzburg 27 Jan 1756, died Vienna 5 Dec 1791; composer, pianist, violinist, organist and conductor | BnF catalogue authority record ark:/12148/cb14027233b (read 21 Dec) |

## Chopin, Trois Nouvelles Études No. 1 in F minor
| # | Fact | Source |
|---|---|---|
| C1 | Written in 1839 for the *Méthode des méthodes de piano* of Ignaz Moscheles and François-Joseph Fétis | en.wikipedia.org "Trois nouvelles études" (citing AllMusic); Eigeldinger, "Frédéric Chopin, Sketches for a Piano Method", Dicteco (dicteco.huma-num.fr/en/document/29771) |
| C2 | The *Méthode des méthodes* was published in November 1840 | Eigeldinger, Dicteco (as C1) |
| C3 | Chopin meant to write a piano method of his own; only sketches of its beginning survive; George Sand wrote that he promised to write one | Eigeldinger, Dicteco (as C1), citing Sand, *Impressions et souvenirs* (1896) p. 88 |
| C4 | Heading in BB: "Etudes de Perfection de la Méthode des Méthodes de Moscheles et Fétis" | BB p. 128 |
| C5 | Andantino; cut time (¢); F minor; 67 bars | BB, counted; MUT-C |
| C6 | Right hand in crotchet triplets (three to each half-bar), left hand in quavers (four to each half-bar): three against four | BB; Wikipedia (as C1: "3-on-4 polyrhythms") |
| C7 | Bars 1-4 right hand alone; bars 5-8 left hand alone (the right hand rests after bar 5's first beat); both from bar 9 | BB p. 128 |
| C8 | Markings: p (bar 1); cresc. and dim. at several places (e.g. cresc. 13, dim. 19, 35, 55, 62); sempre legato (bar 5); sempre legatissimo (bar 13); p (bar 21); dolce (bar 33); f agitato (bar 41); più cresc. (bar 45); rf (bar 49); più f (bar 51); p (bar 57); pp (bar 58); rit. (bar 62); lento, pp (bar 66); fermata (bar 67); Ped. and ✻ in almost every bar | BB, read |
| C8b | "rit." (bar 62) and "lento" (bar 66) are printed in BB; the Mutopia transcription leaves them out | BB p. 129, read |
| C9 | Bars 22-24: the tune in repeated pairs of notes (E♭ F, D♭ E♭, C D♭); bars 25-28: the opening's figure a fifth higher (bar 1 B C D♭ B♭ F; bar 25 F♯ G A♭ F C); bar 33: D♭ major (left hand D♭ A♭ D♭ F) | BB; MUT-C |
| C10 | Small-print alternative notes in the left hand of bars 57-58 | BB |
| C11 | Chopin (1810-1849) | MUT-C header ("Frédéric Chopin (1810-1849)") |

## Periods
| # | Fact | Source |
|---|---|---|
| P1 | Bach (1685-1750) belongs to the Baroque; Mozart (1756-1791) to the Classical period; Chopin (1810-1849) to the Romantic period | en.wikipedia.org "Baroque music" (c. 1600-1750), "Classical period (music)" (c. 1750-1820), "Romantic music"; the series plan _workspace/period-styles/PLAN.md uses the same seasons |
| P2 | B2's Schulze link (1738 copy and Bach's Dresden visit) is given on the page as one scholar's view; why Bach wrote the piece is not known | as B2 |

## Left out (could not be checked, or not needed)
- Why Bach left the fugue unfinished (no source says).
- For whom Mozart wrote K. 545 (not known; said so).
- Who first used the name "Sonata facile" (sources differ).
- A tempo in numbers for any of the three (no composer's metronome mark).
- Mnemonics for three against four (her rule: no new metaphors; the page counts it instead).

## Added 16 Dec 2026 (nightly, Director's note 15 Dec 23:29)
- The whole score on each page: the three IMSLP scans above, rendered page by page in her Chrome (read only, pdf.js)
  and captured at 1228 px wide (about 150 dpi), grey levels 40-215 stretched to 0-255; nothing else changed. Never a
  modern edition. Downloads: the same pages as a PDF with a title page naming edition, file, scan credit and licence;
  and a second PDF with our bar numbers, part tags and numbered signs, plus a list of the numbers.
- Bar numbers and signs: scores.py; checked on every system by the run and by a fresh reviewer (review-2.md).
- Dictionary cards: terms.py. Definitions from the site's own reference sheets (Words for how to play; Signs;
  Ornaments; Kinds of pieces; Form and texture; Rhythm words; The periods of music), Bach's table (EXP, CCARH
  transcription: Trillo D C D C D C; Mordant C B C; Cadence D C B C; Doppelt-Cadence realised from B4, the note
  below C5), the Handbook dictionary (terms31.json) and the rows above. "Symphony": en.wikipedia.org "Symphony"
  ("an extended musical composition ... most often for orchestra"), read 16 Dec 2026.
- Sounds on the cards use the site's own piano samples (audio/piano); the tempo demo says its speeds only compare.

## Debussy, Clair de lune (16 Dec 2026; page analysis/debussy-clair-de-lune.html, HELD)
Facts read by part A of the run (debussy/score/sources-facts.md, sources-diff.md, check-log.md), all on 16 Dec 2026.
| # | Fact | Source |
|---|---|---|
| D1 | The score as shown and heard: first edition, Paris: E. Fromont, 1905, plate E. 1404 F. (engraver Goulon), Clair de lune pp. 14-19; D♭ major, 9/8, 72 bars, C♯ minor key signature bars 37-42; every mark quoted on the page (Andante très expressif, pp, con sordina, Tempo rubato, peu à peu cresc. et animé, dim. molto, un poco mosso, cresc., En animant, più cresc., f, dim., Calmato, a Tempo 1°, ppp, morendo jusqu'à la fin, 8va only in bars 25-26 and 51-54); no metronome mark and no pedal marks; suite order Prélude, Menuet, Clair de lune, Passepied | IMSLP #83536 (scan US-PRV / Sibley Library), **Public Domain**. (The brief's #02907 no longer exists on IMSLP.) Checked bar by bar against our encoding: debussy/score/check-log.md |
| D2 | Second public-domain source, read where Fromont and the Mutopia encoding differ | G. Schirmer, Library of Musical Classics Vol. 1812, New York, ca. 1920, plate 45008 (a re-engraving of Fromont); IMSLP #962690, **Public Domain** |
| D3 | Starting encoding (corrected from D1, list in debussy/score/sources-diff.md) | Mutopia Project #1778 (Keith OHara), "Public Domain", source "E. Fromont (1905)" |
| D4 | Debussy dated the suite 1890 on the galley proofs; first version to Choudens 21 Feb 1891; final version to Fromont April 1905, printed June 1905; the third piece was first entitled "Promenade sentimentale"; how much of the first version was kept: not stated | François Lesure, preface to Henle HN 381 (Paris, 1983), henle.de PDF 0381 |
| D5 | The title is that of Paul Verlaine's poem "Clair de lune" in *Fêtes galantes* (Paris: Lemerre, 1869); its line 2: "Que vont charmant masques et bergamasques" | LiederNet text 16242; Verlaine, *Fêtes galantes*, Paris: Vanier, 1891 (public domain), Internet Archive ftesgalantes00verl |
| D6 | Claude Debussy, born 22 Aug 1862, Saint-Germain-en-Laye; died 25 Mar 1918, Paris | Encyclopaedia Britannica, summary "Claude Debussy" |
| D7 | Suite bergamasque: four pieces in this order; the title of Clair de lune from Verlaine's poem (citing Paul Roberts, *Images*, 1996) | Wikipedia, "Suite bergamasque" (Structure) |
| D8 | OUR readings, not facts from a source, and said so on the page: the sections (A 1-14, A′ 15-26, B 27-42, C 43-50, A 51-65, coda 66-72, read from the notes: bars 51-58 bring back the opening tune over arpeggios, 59-62 are nearly bars 9-12, 66 brings back the figure of 27); the speed (42 big beats a minute) and rubato, with give-and-take inside each two-bar phrase (tempo.md); the legato pedalling (pedal.md); the loudness numbers (check-notes.md); the count words "1 & a, 2 & a, 3 & a" and "and" halfway through a duplet (the Handbook's p. 52 6/8 words extended to 9/8, and counting.md's duplet proposal; shown on the page as "Suggested count (her yes pending)") | debussy/score/*.md |

## Changes of 16 Dec 2026, evening (her 19:20: "추천 소스들은 공신력있는곳에서?"; run of 21:01)
Rule from now on: every background fact from a primary or scholarly source (the composer's own catalogue or manuscript,
first editions, Grove/Oxford, Henle/Bärenreiter prefaces, national libraries); Wikipedia only as a pointer. The pages
show short names (cite.py) and a Sources list at the foot; no row code is shown.
- **D6** now: Debussy, 1862-1918, from the Bibliothèque nationale de France authority record (catalogue.bnf.fr ark:/12148/cb13893072d, read through its SRU API 16 Dec). Britannica dropped.
- **D7** dropped (Wikipedia). The suite's order stays on D1 (the 1905 contents).
- **D5 / D4 wording:** the page no longer says the title comes "from" Verlaine's poem as a fact. It says the suite "is
  often linked" with Verlaine's *Fêtes galantes*, and that a more recent idea points to Albert Giraud's *Pierrot
  lunaire* (1884): both as stated by Lesure's Henle preface (D4).
- **D8** count words: now "1 + a 2 + a 3 + a" (said "and"), the slow count 1 to 9; shown as the page's own suggestion, no "pending".
- **MB** (new): Mozart, 1756-1791, BnF authority record ark:/12148/cb14027233b (SRU, 16 Dec).
- **M1, M2, M3, M4** not confirmed from a scholarly source (Wikipedia only; the British Library and Mozarteum pages could
  not be read): **left out** of the Mozart page and cut from its clips 1 and 3 (the catalogue, 1788, "for beginners",
  the symphonies, 1805, "Sonata facile"). The page keeps only what the 1878 edition shows (#AMA: the number 545).
  To bring them back: read the NMA foreword (Serie IX/25) or the Köchel catalogue online.
- **P1** dropped as a dated fact: the 'Classical' card names no dates and rests on our sheet "The periods of music" (PE).
- Bach and Chopin pages (parked): row codes removed from what a reader sees; their facts still need this pass before they are shown.
