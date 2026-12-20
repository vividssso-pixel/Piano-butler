# The reference shelf kit (Director's note 19 Dec 17:34)

**20 Dec: use `../open-shelf-1220/apply.sh` instead. It does this and opens all 24 sheets in one step; apply.sh here stops. Its files are still used by that kit.**

She runs: `bash _workspace/ref-shelf-1219/apply.sh`, then pushes. **It opens nothing.** It only touches what is already public:

- A: the three open sheets get their number in the header (REFERENCE 01 The staff and the clefs, 02 Notes, rests and rhythm, 03 Time signatures): 3 PDFs, 6 pictures, md5 guards.
- B: `printables.html`: the reference sheets in the six groups, in order (`shelf.py`, moves whole cards only). Visible today: "Scales, keys and chords" becomes "Keys and scales", its jump button "Keys & scales". The new groups stay hidden until one of their sheets opens. All 24 scales: the fingers, and My circle of fifths, stay in Keys and scales, after the numbered sheets.

Tried on a scratch copy: one commit of 10 files; a second run says "Already applied."; with an uncommitted change or another PDF it stops and changes nothing.

## Opening all sheets at once (her 17:38), only after the Director's check and her yes
The kit of the first three works for all of them, tried on the same scratch copy after this kit (34 cards shown, every page checked at 390 and 1280, all links alive):
`bash _workspace/open-sheets-1219/apply.sh music-signs-and-symbols music-signs-dynamics-touch-pedals ornaments-chart italian-music-terms italian-words-for-touch-and-mood key-signatures-chart scale-patterns notes-of-every-scale intervals-chart chords-chart inversions-and-figured-bass kinds-of-chords chromatic-chords cadences-and-non-chord-notes related-keys-and-modes musical-form musical-texture kinds-of-pieces periods-of-music movements-and-styles instruments-of-the-orchestra`

`printables-groups-preview.html` is an old preview and is not changed.
