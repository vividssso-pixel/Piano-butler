# One era per composer, and wrong eras (23 Dec 2026, her 15:21 "응")

Every list page filters by era; about 100 composers had two eras, and the ABRSM lists called many people "Modern" by default (Buxtehude, Marcello, Reinecke, Adele).
`eras.py <repo> --write` (data files, page rows, noscript), then `intro_eras.py <repo> --write` ("By period: ..." sentences). `eras.py . -v` on the commit before lists every change.

Rules
1. Dates and the period categories on Wikipedia, read 23 Dec 2026 (Wikidata for the years).
2. Two periods possible: the one the sources name (Ireland, Nielsen, Goedicke, Bonis, Bowen, Glière, Köhler: Romantic), otherwise the one most of our own rows had (Debussy, Ravel, Satie: Modern).
3. Modern or Contemporary: born 1930 or later Contemporary, before 1910 Modern; between, the word most of our rows had.
   For living writers with no Wikipedia page (Hammond, Iles, Goranson ...) Contemporary: published now, birth year not looked up.
4. Scriabin is split on purpose: to Op. 52 Romantic, from Op. 53 Modern. Busoni's rows are unchanged (Bach arrangements among them).
Judgement calls: Joplin Modern (as Botsford, Turpin and Morton here; Wikipedia files him under Romantic and ragtime). Czerny Classical (Wikipedia files him under Romantic; most of our rows said Classical).
Looked up by search: G. Berg (IMSLP: Baroque, 1759), Maria Görres 1823-1882, Anna S. Lindeman 1859-1938, C. H. Wilton 1761-1832, Esther Kahn (1922, stays Modern).
ABRSM G4 "ALCOCK, W." is John Alcock (Six Suites of Easy Lessons): J.
Not changed, not found: C. Hartmann, Prószyński, Gąsieniec, Strecke, Morovsky, Hirschberg, Iordansky; folk songs keep their arranger's era.
Page rows that differed from the data file (18 on G5, such as "Contemporary-Jazz", 2 on G6, 1 each on AMusA and LMusA) take the data word: `era_sync.py`.
