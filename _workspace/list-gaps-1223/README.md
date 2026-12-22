# The AMEB lists against the 2026 syllabuses (Library window 2, 23 Dec 2026; her 00:06 "응")

NOTE: these list changes are inside commit **e86cae1**, whose message is about Ear training: they were staged when the
Dollhouse window committed. Nothing is lost or mixed up in the files; only the message does not mention them.

- G3's page showed 29 of the 80 List C works (since April; the home search had them): the 51 are in.
- G2: in: Burgmüller Progrès, Kotchie, Rebikov, Lichner Op. 49 No 1, Schumann Soldatenmarsch. Out: a Haydn "Allegretto in F"
  the syllabus does not print, and a second BWV Anh 114 (printed once, under PEZOLD).
- G6: 16 printed works were in neither copy: List B Carr; List D Barbeler, Debussy, Edwards, Gillock, Goossens x2, Hyde,
  Labunski, Milne, Mompou, Norton, Prokofiev, Schmitz, Sutherland, Villa-Lobos.
- Leisure: four Preliminary pieces sat in Grade 1; G4 held Grade 3 Comprehensive pieces and lacked Edwards, Tchaikovsky's
  Mazurka No 11 and Wedgwood's sea shanty; G7 Joel; G8 Beethoven's Andante is in Series 4 AND 1; Kats-Chernin / MacDowell were one row.
- About 45 wrong composer initials and some wrong title words (see fix.py part 3).
- Counts: G6 176, G7 181, G8 184 (home, titles, descriptions, noscript). Home: "Collab"; no "List S4" on Leisure cards.
- Checked in Chromium 390/1280: every tab of all nine pages shows as many rows as its number, 0 errors, no sideways scroll.
- Ours, not the syllabus's: era, nationality and focus words of the new rows. Nationality of the ~45 corrected composers was
  not re-checked (some rows say "Contemporary" as a nationality).
- Run again: `python3 _workspace/list-gaps-1223/compare.py` and `initials.py` (from the repo root). fix.py is a record, one use only.
