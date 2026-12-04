import json
D={'B':'/tmp/lb/levelbook-beginner-draft.pdf','P':'/tmp/lb/levelbook-prelim-draft.pdf','G1':'/tmp/lb/levelbook-grade1-draft.pdf','G2':'/tmp/lb/levelbook-grade2-draft.pdf'}
def R(name,*pages): return {'name':name,'pages':[list(p) for p in pages]}
def rng(b,a,z,t='step'): return [(b,p,t) for p in range(a,z+1)]
books={
'beginner':('BEGINNER','B',[
 R('Posture and hand shape',('B',2,'story'),*rng('B',3,5),('B',6,'history')),
 R('The keyboard',('B',7,'story'),('B',8,'step'),('B',9,'step'),('B',10,'step'),('B',11,'history')),
 R('Middle C and the octave',('hb',24,'hb')),
 R('Finger numbers and fingering',('B',12,'story'),*rng('B',13,14),('B',15,'history')),
 R('The staff and the clefs',('B',16,'story'),*rng('B',17,18),('B',19,'history')),
 R('Pulse and tempo',('B',20,'story'),('B',21,'step'),('B',23,'history')),
 R('Bar lines',('B',22,'step'),('hb',48,'hb')),
 R('Notes',('B',24,'story'),*rng('B',25,26),('B',31,'step'),('P',21,'story2'),('P',23,'step'),('P',24,'step'),('B',32,'step'),('B',28,'history'),('P',29,'history')),
 R('Rests',('B',27,'step'),('P',28,'step')),
 R('Loud and soft',('B',34,'story'),*rng('B',35,36),('P',9,'step'),('B',37,'history')),
 R('Crescendo and accents',('P',10,'step'),('hb',60,'hb'),('P',11,'history')),
 R('Ear training',('B',38,'story'),('B',39,'listen'),('B',40,'next'))]),
'prelim':('PRELIM','P',[
 R('How to practise',('P',2,'story'),*rng('P',3,5),('P',6,'history')),
 R('The staff and the keyboard',('P',12,'story'),*rng('P',13,14),('P',15,'history')),
 R('Reading the notes',('P',16,'story'),*rng('P',17,19),('P',20,'history')),
 R('Dotted notes',('B',29,'story'),('B',30,'step'),('P',26,'step')),
 R('Ties',('P',27,'step')),
 R('Time signatures',('P',30,'story'),*rng('P',31,32),('P',34,'history')),
 R('Repeats',('P',35,'story'),*rng('P',36,37),('P',38,'history')),
 R('Road signs',('hb',57,'hb')),
 R('Touch: smooth, short, strong',('P',39,'story'),('P',40,'step'),('P',42,'history')),
 R('Slurs and phrases',('P',41,'step'),('hb',62,'hb'),('hb',63,'hb')),
 R('Mood words',('P',33,'step'),('hb',67,'hb')),
 R('Major scales',('P',43,'story'),*rng('P',44,47),('P',48,'history')),
 R('Minor scales',('P',49,'story'),*rng('P',50,52),('P',53,'history')),
 R('Chords and triads',('P',54,'story'),*rng('P',55,56),('P',57,'history')),
 R('Ear training',('P',58,'story'),('P',59,'listen'))]),
'grade1':('GRADE 1','G1',[
 R('Ledger lines',*rng('G1',2,4)),
 R('Sharps, flats and naturals',*rng('G1',5,7)),
 R('Tones and semitones',('hb',32,'hb')),
 R('Intervals',*rng('G1',8,9)),
 R('Key signatures',('G1',10,'step'),('G1',11,'step'),('G1',13,'step')),
 R('Relative minor',('G1',12,'step'),('hb',80,'hb'),('hb',81,'hb')),
 R('Compound time',*rng('G1',14,15)),
 R('Speed words',('G1',16,'step')),
 R('Slowing down and speeding up',('G1',17,'step'),('G2',7,'step'),('hb',65,'hb'),('hb',66,'hb')),
 R('Four kinds of triad',*rng('G1',18,19),('hb',87,'hb'),('hb',88,'hb')),
 R('Sight-reading',*rng('G1',20,21)),
 R('Ear training',('G1',22,'listen'))]),
'grade2':('GRADE 2','G2',[
 R('Major, minor and perfect',*rng('G2',2,4)),
 R('Groups and beams',('hb',54,'hb')),
 R('Upbeats (anacrusis)',('G2',6,'step')),
 R('Triplets',('G2',5,'step')),
 R('Finding the key',*rng('G2',8,11),('G2',12,'step',[['same fingers as C major',[["Both use C major's right-hand fingers.",0,'n']]]]),('G2',13,'step')),
 R('The pedals',*rng('G2',14,15)),
 R('Chords in a key',*rng('G2',16,17)),
 R('Primary chords: I, IV and V',('hb',90,'hb')),
 R('Motifs',('G2',18,'step')),
 R('Phrases: question and answer',('G2',19,'step')),
 R('Ear training',('G2',20,'listen'))])}
for k,(lv,cov,rooms) in books.items():
    json.dump({'level':lv,'cover':cov,'drafts':D,'handbook':'/tmp/lb/hb.pdf','out':f'/tmp/lb/out/levelbook-{k}.pdf','rooms':rooms},open(f'/tmp/lb/{k}.json','w'))
