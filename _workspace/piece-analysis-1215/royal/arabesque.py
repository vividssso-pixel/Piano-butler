"""Burgmüller, L'arabesque Op. 100 No. 2: the King and the Queen (her 19 Dec 2026, the Für Elise sample: "역시 스토리가있는게 좋아")."""
NOTES = '../burgmuller/notes.json'; BPM = 152; ORDER = list(range(1, 34)); BL = {b: 2 for b in ORDER}; STRETCH = {18: [1.08, 1.18], 19: [1.35, 1.6], 33: [1.9, 1.9]}   # as burgmuller/page.py
CLIPS = [
 dict(id='1-who-runs-now', t='Who runs now?', goal='In bars 12 and 13 the hands swap jobs: the left hand runs, the right hand sings a slow tune.', lines=[
  ('K', 'Step aside, Madam. My turn to run.', 'open'),
  ('Q', 'You? Run?', 'quick'),
  ('M', ('L', (12, 0), (13, 0)), 'music'),                # G♯ A B A G♯
  ('Q', 'That was my job!', 'beat'),                       # the right hand had the runs in bars 3-6
  ('B', 'A slow tune for you now, Madam.', 'answer'),
  ('M', ('R', (12, 0), (14, 0)), 'music'),                # E, B, C, A
  ('Q', 'Only four notes? What a holiday!', 'music'),              # four notes in two bars
  ('K', 'I play ten!', 'answer'),                          # five and five
  ('M', ('L', (12, 0), (14, 0)), 'music'),
  ('Q', 'Ten notes. And my four are the tune!', 'beat'),
  ('B', 'Both hands, please.', 'answer'),
  ('M', ('RL', (12, 0), (14, 0)), 'music'),
  ('K', 'I need a chair.', 'music'),
  ('B', 'He runs, she sings. The hands have swapped jobs.', 'beat')]),
 dict(id='2-do-not-leave-it-there', t='Do not leave it there!', goal='Bars 18-19 get softer and slower and sound unfinished, like a question; bar 20 answers: the first runs are back, at the first speed.', lines=[
  ('B', 'Softer now, and a little slower.', 'open'),      # dimin. e poco rall.
  ('M', ('RL', (18, 0), (20, 0)), 'music'),
  ('K', 'And?', 'beat'),
  ('Q', 'And what?', 'quick'),
  ('K', 'You cannot leave it there!', 'answer'),
  ('Q', 'I can. Listen. I left it.', 'answer'),
  ('K', 'But it sounds like a question!', 'answer'),
  ('B', 'Then answer it, Madam. At the first speed.', 'answer'),   # In tempo
  ('M', ('RL', (20, 0), (22, 0)), 'music'),               # = bars 3-4
  ('K', 'Your runs! They are back.', 'music'),
  ('Q', 'Did you miss them?', 'answer'),
  ('K', 'I missed my chair. Only chords now!', 'beat'),                # the left hand has only chords again, two a bar
  ('B', 'Bars eighteen and nineteen ask. Bar twenty answers.', 'beat')]),
]
