#!/usr/bin/env python3
"""ABRSM Initial-G8 rows against ABRSM Piano 2025 & 2026.pdf, line by line (her 23 Dec 16:32 "계속가줘"). abrsm_fix.py <repo> [--write]"""
import sys,re,os
repo=sys.argv[1]; W='--write' in sys.argv
# grade: [(composer now, start of the title now, new composer or None, new title or None, {other fields})]
A='American'; B='British'
R={
'Initial':[('GIBSON, George Barnett, Joel Laslett Pott & Fred','Shotgun','BARNETT, George, POTT, Joel Laslett and GIBSON, Fred','Shotgun, arr. Thomson',{'nat':B}),
 ('NORTON, Christopher','Enchanted Castle',None,'Enchanted Castle (No. 6 from The Microjazz Duets Collection 1)',{}),('ORFF, C.','No. 1',None,'No. 1 (from Two Pieces)',{}),
 ('ARMSTRONG, June','The Elephant Herd',None,'The Elephant Herd (from Safari)',{}),('HALL, Pauline','Stegosaurus','HALL, Pauline and DRAYTON, Paul','Stegosaurus Stomp (from Prehistoric Piano Time)',{}),
 ('KLOSE, Carol','Those Creepy',None,'Those Creepy Crawly Things on the Cellar Floor',{})],
'G1':[('PURCELL, H.','Minuet in A minor',None,'Minuet in A minor, Z. 649',{}),('DUNHILL, T.','A Song of Erin',None,'A Song of Erin (No. 8 from First Year Pieces)',{}),
 ('GURLITT, C.','The Chase',None,'The Chase/The Hunt (No. 15 from First Lessons for the Piano, Op. 117)',{}),('HOOK, J.','Gavotte in C',None,'Gavotte in C (No. 3 from 24 Progressive Lessons, Op. 81)',{}),
 ('MENKEN, Alan','Beauty',None,'Beauty and the Beast (from Beauty and the Beast), arr. Hussey',{}),('HIDY, Diane','Dotty',None,'Dotty’s Nightmare (from All Cooped Up Halloween)',{}),
 ('ANDERSON-LOPEZ, Kristen & Robert','Remember Me','ANDERSON-LOPEZ, Kristen and LOPEZ, Robert',None,{}),('ANDERSON-LOPEZ, Kristen & Robert','Let It Go','ANDERSON-LOPEZ, Kristen and LOPEZ, Robert',None,{})],
'G2':[('ATTRIB.','Moderato','BEETHOVEN, L. (attrib.)',None,{'nat':'German'}),('DAQUIN, L.','Suite',None,'Suite de la réjouissance (Gavotte en rondeau from Premier livre de pièces de clavecin)',{}),
 ('ANON.','Corranto',None,'Corranto (from Fitzwilliam Virginal Book)',{}),('SAINT-GEORGES, Chevalier de','Rondo',None,'Rondo (from Quartet for Harpsichord and Strings), arr. Talbot-Howard',{}),
 ('STEIBELT, D.','Adagio',None,'Adagio in A minor (from Sonatina in C)',{}),('WATTS, Sarah','Postcard',None,'Postcard from Paris (from Razzamajazz Repertoire Piano)',{}),
 ('WILLIAMS, John','Hedwig',None,'Hedwig’s Theme (from Harry Potter and the Sorcerer’s/Philosopher’s Stone), arr. Harris',{}),('HAMMOND, Heather','Spooky',None,'Spooky Wood Hollow (No. 5 from Grooves for Piano Dudes, Book 3: Halloween)',{}),
 ('LOUDOVÁ','Šípková',None,'Šípková Růženka (No. 7 from Pohádky na dobrou noc)',{}),('EINAUDI, Ludovico','The Snow',None,'The Snow Prelude No. 3',{}),
 ('GARŚCIA','Brigands',None,'Brigands’ Dance (from Let’s Play a Piano Duet, Op. 37)',{}),('GĄSIENIEC','Kuku','GĄSIENIEC, Mirosław','Kukułka I',{}),('GRIEG, E.','Norwegian',None,'Norwegian Dance No. 2, arr. Hall',{})],
'G3':[('KÖHLER, L.','Allegro mod',None,'Allegro moderato (1st movt from Sonatina in G, Op. 300 No. 93)',{}),('ANDRÉE','Allegro',None,'Allegro moderato (No. 3 from Fem smärre tonbilder, Op. 7)',{}),
 ('BAKER, Sarah','Shadows',None,'Shadows (from Night Time Impressions)',{}),('HASLINGER, T.','2nd',None,'2nd movt (from Sonatina in C)',{}),('HEDGES, A.','Hornpipe',None,'Hornpipe Rondo',{}),
 ('BARTÓK, B.','Where is love','BART, Lionel','Where is love? (from Oliver!), arr. Iles',{'nat':B,'era':'Contemporary'}),('BONIS, M.','Douce',None,'Douce amis (from Album pour les tout-petits, Op. 103)',{}),
 ('BULLARD, Janet & Alan','Thames',None,'Thames Sunrise',{}),('CARROLL, W.','Spraymist',None,'Spraymist (No. 3 from In Southern Seas)',{}),('HARRIS, Paul','Indigo',None,'Indigo (No. 6 from Rainbow)',{}),
 ('POTTLE, Henson &','The Muppet','HENSON, J. and POTTLE, S.','The Muppet Show Theme, arr. Blackwell',{'nat':A}),('GORANSON, M. Bober & G.','Rushing','BOBER, M. and GORANSON, G.','Rushing River',{'nat':A}),
 ('CAPERS, Valerie','Ella',None,'Ella Scats the Little Lamb (No. 1 from Portraits in Jazz)',{}),('JOHN, Elton','Can You',None,'Can You Feel the Love Tonight? (from The Lion King)',{}),
 ('MERCER, H. Mancini & J.','Moon','MANCINI, H. and MERCER, J.','Moon River (from Breakfast at Tiffany’s), arr. Miller',{'nat':A}),('O’CONNELL, Billie Eilish & Finneas','No Time','EILISH, Billie and O’CONNELL, Finneas','No Time to Die, arr. Önaç',{'nat':A})],
'G4':[('CIMAROSA, D.','Sonata',None,'Sonata in G, C. 34',{}),('BERG, G.','Allegro',None,'Allegro (1st movt from Sonatina in C, Op. 3 No. 7)',{}),('BUXTEHUDE, D.','Saraband',None,'Saraband (from Suite in E minor, BuxWV 236)',{}),
 ('GAMBARINI, E.','Grazioso',None,'Grazioso (from Sonata No. 2)',{}),('GURLITT, C.','Allegretto',None,'Allegretto scherzando (3rd movt from Sonatina in C, Op. 188 No. 4)',{}),('HELLER, S.','Study',None,'Study in A minor, Op. 45 No. 2',{}),
 ('HISAISHI, Joe','A Town',None,'A Town with an Ocean View (from Kiki’s Delivery Service)',{}),('MCDONAGH, Ailbhe','Cloud',None,'Cloudscapes (No. 4 from It’s a Piano Thing, Book 2)',{}),
 ('KURSTIN, Adele Adkins & Greg','Easy','ADKINS, Adele and KURSTIN, Greg','Easy on Me, arr. Dunlop',{}),('GAD, John Stephens & Toby','All','STEPHENS, John and GAD, Toby','All of Me, arr. Harnett',{'nat':A}),
 ('BACH, C.P.E.','Andante',None,'Andante (arr.)',{}),('CARROLL, W.','Sunrise',None,'Sunrise (No. 7 from River and Rainbow)',{}),
 ('LIVINGSTON, M. David, A. Hoffman &','A Dream','DAVID, M., HOFFMAN, A. and LIVINGSTON, J.','A Dream is a Wish Your Heart Makes (from Cinderella), arr. Keveren',{'nat':A}),
 ('HAMMOND, Heather','Once',None,'Once Upon a Frozen Winter (from Ballads Without Words)',{}),('LISZT, F.','La cloche',None,'La cloche sonne, S. 238',{}),('WILLIAMS, Vaughan','Valse','VAUGHAN WILLIAMS, R.','Valse lente (from Six Teaching Pieces)',{})],
'G5':[('CLEMENTI, M.','Spiritoso',None,'Spiritoso (1st movt from Sonatina in C, Op. 36 No. 3)',{}),('BEETHOVEN, L.','Bagatelle',None,'Bagatelle in G minor, Op. 119 No. 1',{}),
 ('HELLER, S.','Study in E minor (No. 7',None,'Study in E minor (No. 7 from 30 Progressive Studies, Op. 46)',{}),('KUHLAU, F.','Allegro',None,'Allegro con spirito (1st movt from Sonatina in C, Op. 55 No. 3)',{}),
 ('ROMAN, Capaldi, Kohn, Kelleher, Barnes &','Someone','CAPALDI, KOHN, KELLEHER, BARNES and ROMAN','Someone You Loved, arr. Iles',{}),('IKEDA, Naoko','Foggy',None,'Foggy Blues (from Naoko Ikeda: The Graded Collection)',{}),
 ('GILLOCK, W.','Arabesque',None,'Arabesque Sentimentale',{}),('KIRCHNER, T.','Andante',None,'Andante (3rd movt from Sonatina in B♭, Op. 70 No. 5)',{}),('LANE, Philip','A Walk',None,'A Walk in the Park (No. 2 from Three Little Bites at the Big Apple)',{}),
 ('PACHULSKI, H.','Prelude',None,'Prelude in C minor, Op. 8 No. 1',{}),('MIER, Martha','Jackson',None,'Jackson Street Blues (from Jazz, Rags & Blues, Book 4)',{}),('MIER, Martha','Tuxedo',None,'Tuxedo Jazz (from Jazz, Rags & Blues, Book 4)',{}),
 ('COOK, Alicia Augello','If I','KEYS, Alicia (Alicia Augello Cook)','If I Ain’t Got You, arr. Önaç',{'nat':A}),('EINAUDI, Ludovico','Elegy',None,'Elegy for the Arctic',{}),('PINTO, G.','March','PINTO, O.','March, Little Soldier! (No. 3 from Scenas infantis)',{'nat':'Brazilian'})],
'G6':[('BACH, C.P.E.','Solf',None,'Solfeggietto in C minor, Wq. 117/2',{}),('PAINE, Knowles','Village','PAINE, John Knowles',None,{'nat':A}),('LINDEMAN, L.','Allegretto','LINDEMAN, Anna S.','Allegretto (from Character Pieces)',{}),
 ('MARCELLO, B.','Presto',None,'Presto (2nd movt from Sonata in G)',{}),('FFRENCH, Alexis','Last',None,'Last Song (from The Secret Piano)',{}),('BOWEN, Y.','A Pastel',None,'A Pastel',{}),
 ('JOIO, Dello','Prayer','DELLO JOIO, Norman','Prayer of the Matador (No. 2 from Lyric Pieces for the Young)',{}),('CHOPIN, F.','Waltz',None,'Waltz in A minor, KK. IVb No. 11',{}),('HARTMANN, C.','Nocturne',None,'Nocturne',{}),
 ('GUASTAVINO, C.','Cantilena',None,'Cantilena No. 1 ‘Santa Fe para llorar’ (from 10 Cantilenas Argentinas)',{}),
 ('WEDGWOOD, Sam','Empty',None,'Empty Rooms (from Sam Wedgwood’s Project, Book 1)',{}),('BERNSTEIN, L.','For Stephen',None,'For Stephen Sondheim (No. 3 from 13 Anniversaries)',{}),('CAPERS, Valerie','Mr',None,'Mr “Satchmo” (from Portraits in Jazz)',{}),
 ('HARVEY, Paul','Rumba',None,'Rumba Toccata',{}),('ILES, Nikki','East',None,'East Coast Blues',{}),('OKOYE, Nkeiru','Dancing',None,'Dancing Barefoot in the Rain (from African Sketches)',{})],
'G7':[('DAQUIN, L.','Le coucou',None,'Le coucou (Rondeau: 1st movt from Troisième suite)',{}),('KUHLAU, F.','Allegro',None,'Allegro con spirito (1st movt from Sonatina in A, Op. 60 No. 2)',{}),
 ('SCHUMANN, R.','Winterzeit',None,'*** (No. 30 from Album für die Jugend, Op. 68)',{}),('GÖRRES','Children','GÖRRES, Maria','Children’s Song (No. 11 from Bunte Reihen kurzer Klavierstücke, Op. 6)',{}),
 ('KERN, J.','Smoke',None,'Smoke Gets in Your Eyes (from Roberta), arr. Evans',{}),('NORTON, Christopher','Pop',None,'Pop Bossa (No. 5 from Latin Preludes 2)',{}),('KAHN, E.','The Water','KAHN, Esther',None,{'nat':'Australian'}),('YI, Chen','Bamboo','CHEN, Yi',None,{})],
'G8':[('MOZART, W.A.','Alla Turca',None,'Alla Turca (3rd movt from Sonata in A, K. 331)',{}),('FRANCES-HOAD, Cheryl','In the Dew',None,'In the Dew, a Homage to Janáček (from Homages, Book 1)',{}),
 ('MASCHWITZ, Sherwin &','A Night','SHERWIN, M. and MASCHWITZ, E.','A Nightingale Sang in Berkeley Square, arr. Iles',{'nat':B}),('PEIXUN, Chen','Thunder','CHEN, Peixun',None,{}),('KORN, Uwe','Caballos',None,'Caballos Españoles',{})]}
esc=lambda s:s.replace('&','&amp;')
LINKS={'BART, Lionel':'Lionel_Bart','VAUGHAN WILLIAMS, R.':'Ralph_Vaughan_Williams','PAINE, John Knowles':'John_Knowles_Paine','DELLO JOIO, Norman':'Norman_Dello_Joio','CHEN, Yi':'Chen_Yi_(composer)','KEYS, Alicia (Alicia Augello Cook)':'Alicia_Keys','PINTO, O.':'Octavio_Pinto'}
bad=0
for g,rs in R.items():
    k=g.lower(); fs=(f'ABRSM/{g}/data_abrsm_{k}.js',f'ABRSM/{g}/piano-repertoire_abrsm_{k}.html')
    for f in fs:
        p=os.path.join(repo,f); t=open(p,encoding='utf-8',newline='').read()
        for c,ts,nc,nt,ex in rs:
            hit=0
            def row(m):
                global hitn; o=m[0]
                cm=re.search(r'("?\bc"?\s*:\s*")([^"]*)"',o); tm=re.search(r'("?\bt"?\s*:\s*")((?:[^"\\]|\\.)*)"',o)
                if not cm or not tm or cm[2]!=c or not tm[2].startswith(ts): return o
                hitn+=1
                if nt: o=o.replace(tm[0],tm[1]+nt+'"',1)
                if nc: o=o.replace(cm[0],cm[1]+nc+'"',1)
                for a,v in ex.items(): o=re.sub(r'("?\b'+a+r'"?\s*:\s*")[^"]*"',lambda x:x[1]+v+'"',o)
                return o
            hitn=0; t=re.sub(r'\{[^{}\n]*\}',row,t)
            n1=hitn; n2=1
            if f.endswith('.html'):
                n2=0
                def li(m):
                    global nn
                    if m[1] not in(c,esc(c)) or not m[2].startswith(ts): return m[0]
                    nn+=1; amp='&amp;' in m[0]; e=esc if amp else (lambda s:s)
                    tail=m[3]
                    for a,v in ex.items(): tail=re.sub(r'(\()([^,()]*), ([^()]*)\)$',lambda x:f"({v if a=='era' else x[2]}, {v if a=='nat' else x[3]})",tail)
                    return '<li><strong>'+(e(nc) if nc else m[1])+'</strong> — '+(e(nt) if nt else m[2])+tail+'</li>'
                nn=0; t=re.sub(r'<li><strong>([^<]*)</strong> — ([^\n]*?)( \([^()]*, [^()]*\))</li>',li,t); n2=nn
            if n1!=1 or n2!=1: bad+=1; print('CHECK',f,c,ts,n1,n2)
            if f.endswith('.html') and nc in LINKS and '"'+nc+'"' not in t.split('COMPOSER_LINKS',1)[1].split('};',1)[0]:
                t=re.sub(r'(COMPOSER_LINKS\s*=\s*\{)',lambda m:m[1]+f'\n  "{nc}": "https://en.wikipedia.org/wiki/{LINKS[nc]}",',t,count=1)
        if f.endswith('.html'):
            a='2025 & 2026 Syllabus · {data.length} pieces</p>'
            if t.count(a)!=1: bad+=1; print('NOTE?',f,t.count(a))
            elif 'until 31 December 2027' not in t:
                t=t.replace(a,a+'\n                        <p className="text-slate-500 mt-1" style={{fontSize:14}}>You can play these pieces in exams until 31 December 2027. ABRSM’s new list (2027 & 2028) starts on 1 January 2027.</p>')
        if W and not bad: open(p,'w',encoding='utf-8',newline='').write(t)
print('rows',sum(map(len,R.values())),'problems',bad)
