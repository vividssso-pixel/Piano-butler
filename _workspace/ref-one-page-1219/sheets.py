# The one-page sheets: PDF slug -> title on the sheet, its page in printables/.
SHEETS = {
 'staff-and-notes': dict(title='The staff and the clefs', page='staff-and-clefs'),
 'rhythm': dict(title='Notes, rests and rhythm', page='notes-rests-and-rhythm'),
 'signs': dict(title='Signs: bars, repeats, sharps and flats', page='music-signs-and-symbols'),
 'signs-loud-soft-touch': dict(title='Signs: loud, soft, touch, pedals', page='music-signs-dynamics-touch-pedals'),
 'ornaments': dict(title='Ornaments', page='ornaments-chart'),
 'how-to-play': dict(title='Words for speed and loudness', page='italian-music-terms'),
 'words-touch-mood': dict(title='Words for touch and mood', page='italian-words-for-touch-and-mood'),
 'keys': dict(title='Keys and key signatures', page='key-signatures-chart'),
 'intervals': dict(title='Intervals', page='intervals-chart'),
 'scales-and-intervals': dict(title='Scale patterns: tones and semitones', page='scale-patterns'),
 'every-scale': dict(title='Every scale: the notes', page='notes-of-every-scale'),
 'chords': dict(title='Chords in a key', page='chords-chart'),
 'inversions': dict(title='Inversions and figured bass', page='inversions-and-figured-bass'),
 'kinds-of-chords': dict(title='Chord symbols: the main kinds on C', page='kinds-of-chords'),
 'instruments': dict(title='Instruments and their ranges', page='instruments-of-the-orchestra'),
 'related-keys-and-modes': dict(title='Related keys, modulation and transposition', head='Related keys and transposition', page='related-keys-and-modes'),
 'form': dict(title='Form', page='musical-form'),
 'texture': dict(title='Texture', page='musical-texture'),
 'kinds-of-pieces': dict(title='Kinds of pieces', page='kinds-of-pieces'),
 'periods': dict(title='Periods and composers', page='periods-of-music'),
 'styles-in-between': dict(title='Styles in between', page='movements-and-styles'),
}
SHEETS.update({
 'cadences-and-non-chord-notes': dict(title='Cadences and non-chord notes', page='cadences-and-non-chord-notes'),
 'chromatic-chords': dict(title='Chromatic chords', page='chromatic-chords'),
 'time-signatures': dict(title='Time signatures', page='time-signatures-chart'),
})
# The shelf in order (the Director's call, her 19 Dec 17:34). The place in this list is the sheet's number, "REFERENCE 03", in its top header.
SHELF = [('Reading music', 'staff-and-notes rhythm time-signatures signs signs-loud-soft-touch ornaments'), ('Words', 'how-to-play words-touch-mood'),
 ('Keys and scales', 'keys scales-and-intervals every-scale intervals'), ('Harmony', 'chords inversions kinds-of-chords chromatic-chords cadences-and-non-chord-notes related-keys-and-modes'),
 ('Form and history', 'form texture kinds-of-pieces periods styles-in-between'), ('Instruments', 'instruments')]
ORDER = [s for _, g in SHELF for s in g.split()]; NUM = {s: i + 1 for i, s in enumerate(ORDER)}
assert len(ORDER) == len(set(ORDER)) and set(ORDER) == set(SHEETS)
# The first grouping (995ae15): every sign of the old two pages, once. build3.py regroups them, each entry on its home sheet only (overlap.md).
SIGN_GROUPS = {
 'signs': [
  ('Staff, clefs and octave signs', 'staff brace ledger treble bass loco 8va 8vb 15ma'),
  ('Time', 'timesig common cut triplet multirest'),
  ('Bars and repeats', 'bar dbar fbar repeat volta'),
  ('Finding your way', 'dc dcfine fine ds dscoda segno tocoda coda'),
  ('Sharps and flats', 'sharp flat natural dsharp dflat keysig'),
  ('Ornaments', 'trill mord lmord turn iturn acc app'),
 ],
 'signs-loud-soft-touch': [
  ('Loud and soft', 'ppp pp p mp mf f ff fff cresc dim sf sfp fp rfz subp'),
  ('Touch', 'slur phrase tie stacc staccatissimo mezzostacc ten accent marcato arp gliss tremolo'),
  ('Hands', 'finger rhlh mdms'),
  ('Speed and pauses', 'rit rall accel atempo metro fermata breath caesura'),
  ('Pedals', 'ped pedline conped senzaped simile unacorda trecorde sost'),
 ],
}

# The most a sheet's content may be scaled up (its widths are set for this size); 1.55 for the others.
CAP = {'keys': 1.2, 'intervals': 1.25, 'kinds-of-chords': 1.3, 'chords': 1.3, 'scales-and-intervals': 1.3, 'periods': 1.28}
