# Chords book: her 12 Dec 13:42-13:45 changes (nightly rooms run, 12 Dec 14:45-15:30 Sydney)

Source: `_workspace/scale-chord-src-2026-12-12.tgz` (gitignored, like the earlier sources) = 11b with OPENING=False
(that setting first reprinted the shelf's 42-page chords.pdf pixel for pixel) plus these flags, each reversible:
- `kb2.py` LETTERS_ONLY: a chord picture (degrees that skip) draws the note name inside the dot, no finger number; the root keeps
  the pale coral ring. Scales and the chromatic scale (degrees in steps) are untouched; the Scales book rebuilds pixel-equal.
- `book2.py` P11_ROWS: No. 4's first page as three rows (C·I with "Why these notes?", F·IV with F A C moved close, G7·V7 with
  G B D F moved close); every keyboard 30 px a white key and 78 units tall on both sides, bottoms level; rows share the page height.
  "Why these notes?" now says only what the moved pictures add. Root ring on F and G in the moved pictures.
- `clean.py` CHORDS_1212 + `chords1212.py` (copy here): "Built on the scale" before p. 12 (C major on the keys, 1-7, a triad
  stacked on each note, I, IV and V7 picked out); pp. 13-18 I, IV, V7 in the left hand moved close in all twelve major keys,
  two keys a page, the Scales book's order C D E F G A B D♭ E♭ G♭ A♭ B♭, fingers 5 3 1 / 5 2 1 / 5 2 1 in the dots (as p. 12),
  note names computed (kb2.spell) and asserted against each key's major scale. G and F left p. 12 (they are in the twelve).
- Fingers moved into the Try it lines where pictures lost them (Nos. 3, 6, 7, 10); arpeggio rows name "left hand 5 4 2 1 / 5 3 2 1
  · right hand 1 2 3 5"; the No. 3 rule pictures and No. 9's "then F" drawn as letter pictures (root F ringed); cover how-to line.
- Contents keep "4 Three chords, one place".

Result: 42 -> 47 pages, A4, 13 fonts embedded. Fresh reviewer: every note name, key and ring right on all 47 pages; its cover,
ring and contents points fixed. Not changed (old, noted for her): p. 12's left keyboards keep the old picture (letters under the
keys, fingers in dots); half-empty feet on pp. 19, 20, 31; No. 11 gives no left-hand fingers; p. 28 heading wraps one word.

## The pale ring on the root everywhere (her 12 Dec 19:28 "근음에 맞춰줘"; nightly rooms run 12 Dec 20:30)
Source: `_workspace/scale-chord-src-2026-12-12b.tgz` (gitignored) = the 12 Dec source, which first reprinted the 47-page chords.pdf
pixel for pixel (47/47 at 60 dpi), plus:
- `kb2.py`: in the fingers picture, `root=` puts the pale ring on the note of that name instead of on finger 1 (without `root=`: as before).
- `chords1212.py` (copy here): pp. 13-18 pass each chord's root (I = the key, IV = note 4, V7 = note 5).
- `book2.py` `kbd0r`: p. 12's three left keyboards as before (letters under the keys, fingers in the dots) with the ring on C, F and G.
- `clean.py`: the cover's how-to line loses "and the pale ring is the thumb" (now: a pale ring marks the chord's root, everywhere).
Checked: only pp. 1, 12-18 differ from the shelf PDF; on pp. 13-18 every one of the 36 pictures has exactly one ring, on the note
named in its title (parsed from the HTML); pp. 12, 13, 18 and the cover looked at as pictures; 13 fonts, all embedded; 47 pages.
Shelf copy replaced (old as chords.bak-1212-before-rootring.pdf); card pictures chords.jpg (cover) and chords-p11.jpg (p. 12) re-rendered
the same way as before (110 dpi, JPEG 85; that recipe reprints the old chords.jpg byte-equal). Pictures: `Claude outputs/_nightly-1212l/for-her/1-6*`.
