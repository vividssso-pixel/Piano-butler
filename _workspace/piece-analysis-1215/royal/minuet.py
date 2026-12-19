"""Mozart, Minuet in F K. 2: a story, not only a joke (her 20 Dec 2026: "뭔가 스토리가 없어서"): somebody WANTS something, the music is what happens, and the stop is where the music stops."""
NOTES = '../mozart-k2/notes.json'; BPM = 108; ORDER = list(range(1, 25)); BL = {b: 3 for b in ORDER}; STRETCH = {20: [1, 1, 2.4], 24: [1, 1.05, 1.6]}   # as mozart-k2/page.py
STORY = [
  ('B', 'Last four bars, Madam. Then the dance is over.', 'open'),
  ('Q', 'Good! My feet hurt.', 'answer'),
  ('K', 'No! I want to dance!', 'quick'),
  ('B', 'The bass decides, sir. Play C, then F, and we are home.', 'answer'),
  ('M', ('L', (23, 2), (24, 1)), 'music'),                                  # C, F
  ('K', 'And if I do not play F?', 'music'),
  ('B', 'Sir?', 'quick'),
  ('M', ('RL', (17, 0), (20, 3)), 'music'),                                 # C, then D; a pause over both hands
  ('Q', 'Finished! Wait. That was not F!', 'music'),
  ('K', 'It was D.', 'beat'),
  ('B', 'A pause! Hold your notes, both of you.', 'answer'),
  ('K', 'No F, no ending. I can dance all night!', 'last')]
CLIPS = [
 dict(id='1-one-more-dance-preview', t='One more dance', goal='preview: stops at the pause of bar 20', lines=STORY),
 dict(id='1-one-more-dance', t='One more dance', goal='In bar 20 we expect F in the bass and hear D: the music is not finished. Bars 21-24 are the same, but the bass ends on F: now it is.', lines=STORY[:-1] + [
  (*STORY[-1][:2], 'answer'),
  ('Q', 'Then again! The same four bars. And I am watching you.', 'answer'),
  ('M', ('RL', (21, 0), (24, 3)), 'music'),
  ('Q', 'F! At last.', 'music'),
  ('B', 'The same tune, Madam. Only his last bar was different.', 'answer'),   # left hand 17-19 = 21-23; right hand 17-20 = 21-24
  ('K', 'One little D, and I got four more bars!', 'last')])]
