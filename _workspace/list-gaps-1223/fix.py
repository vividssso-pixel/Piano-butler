#!/usr/bin/env python3
"""The AMEB lists against the 2026 syllabuses (her 23 Dec 2026 00:06 "응"). Sources, read with pdftotext, never from memory:
AMEB Syllabus/Piano Syllabus 2026.pdf and Piano for Leisure Syllabus 2026.pdf. Compare again with compare.py / initials.py (this folder).
Usage: fix.py <repo>. Every change must be found exactly as often as expected, or it stops before writing anything."""
import sys,re,os,subprocess,json
repo=sys.argv[1]; T={}
def rd(f):
    if f not in T: T[f]=open(os.path.join(repo,f),encoding='utf-8').read()
    return T[f]
def die(*a): sys.exit('STOP '+' '.join(map(str,a)))
P=lambda g:('Prelim/piano-repertoire_prelim.html' if g=='P' else f'G{g}/piano-repertoire_g{g}.html')
D=lambda g:{'P':'Prelim/data_prelim.js','5':'G5/data_g5_1.js','6':'G6/data_g6_comp.js'}.get(g,f'G{g}/data_g{g}.js')
DL=lambda g:('Prelim/data_prelim_leisure.js' if g=='P' else f'G{g}/data_g{g}_leisure.js')
q=lambda s:json.dumps(s,ensure_ascii=False)
def block(f,leis):
    t=rd(f); m=[m for m in re.finditer(r'const (DATA_\w+) *= *\[',t) if ('LEIS' in m[1])==leis]
    if len(m)!=1: die('array',f,leis,len(m))
    e=t.index('\n];',m[0].end()); return m[0].end(),e+1
rowre=re.compile(r'\{[^{}]*?"c": *"(?P<c>[^"]*)"[^{}]*?"t": *"(?P<t>(?:[^"\\]|\\.)*)"[^{}]*?\}(?P<z>,?)')
def rows(f,leis):
    a,b=block(f,leis); return [(m.start(),m.end(),m['c'],m['t'],m[0]) for m in rowre.finditer(T[f],a,b)]
import unicodedata
nn=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',s).lower())
def find(f,leis,c,t,l=None):
    r=[r for r in rows(f,leis) if r[2]==c and r[3].startswith(t) and (l is None or re.search(r'"l": *"%s"'%l,r[4]))]
    if len(r)!=1: die('row',f,c,t,len(r))
    return r[0]
def edit(f,leis,c,t,nc=None,nt=None,l=None,more=None):
    s,e,_,ot,x=find(f,leis,c,t,l); y=x
    if nc: y=re.sub(r'("c": *)"[^"]*"',lambda m:m[1]+q(nc),y,1)
    if nt: y=re.sub(r'("t": *)"(?:[^"\\]|\\.)*"',lambda m:m[1]+q(nt),y,1)
    for k,v in (more or {}).items(): y=re.sub(r'("%s": *)"[^"]*"'%k,lambda m:m[1]+q(v),y,1)
    T[f]=T[f][:s]+y+T[f][e:]; return ot
def drop(f,leis,c,t,l=None):
    s,e,_,_,x=find(f,leis,c,t,l); t0=T[f]; ls=t0.rindex('\n',0,s); le=t0.index('\n',e)
    if t0[ls:s].strip() or t0[e:le].strip(): die('row not alone',f,c)
    T[f]=t0[:ls]+t0[le:]
def key(c,t):
    import unicodedata; n=lambda s:re.sub('[^a-z0-9 ]','',unicodedata.normalize('NFD',s).lower()); return (n(c.split(',')[0]),n(c),n(t))
def add(f,leis,rec):
    """insert in the same list + series, by composer surname"""
    line='  '+json.dumps(rec,ensure_ascii=False).replace('{','{ ').replace('}',' }')+','
    same=[r for r in rows(f,leis) if re.search(r'"l": *%s'%q(rec['l']),r[4]) and re.search(r'"s": *%s'%q(rec['s']),r[4])]
    if not same: die('no group',f,rec)
    if any(r[2]==rec['c'] and r[3]==rec['t'] for r in same): die('already there',f,rec['t'])
    prev=[r for r in same if key(r[2],'')[0]<key(rec['c'],'')[0] or (key(r[2],'')==key(rec['c'],''))]
    t=T[f]
    if prev:
        r=prev[-1]; ins=r[1]
        if not r[4].endswith(','): t=t[:ins]+','+t[ins:]; ins+=1
        T[f]=t[:ins]+'\n'+line+t[ins:]
    else: r=same[0]; T[f]=t[:r[0]].rstrip(' ')+line+'\n  '+t[r[0]:]
# noscript (Comprehensive only)
def ns(g,c,t,nc=None,nt=None,gone=False):
    f=P(g); cand=[x for x in rd(f).split('\n') if x.startswith('<li><strong>%s</strong> — '%c)]; st=lambda k:[x for x in cand if nn(x.split(' — ',1)[1]).startswith(nn(t)[:k])]; ls=st(999) or st(18)
    if len(ls)!=1: die('noscript',f,c,t,len(ls))
    x=ls[0]
    if gone: T[f]=T[f].replace(x+'\n','',1); return
    y=x
    if nt: y=re.sub(r' — .*?( (?:<em>)?\([^()]*, [^()]*\)(?:</em>)?</li>)$',lambda m:' — '+nt+m[1],y)
    if nc: y=y.replace('<strong>'+c,'<strong>'+nc,1)
    T[f]=T[f].replace(x,y,1)
def nsadd(g,lst,c,t,era,nat):
    f=P(g); m=re.search(r'<h2>List %s — \d+ pieces</h2><ul>\n(.*?)</ul>'%lst,rd(f),re.S); L=m[1].rstrip('\n').split('\n')
    i=len(L)
    for j,x in enumerate(L):
        if key(re.search('<strong>(.*?)</strong>',x)[1],'')[0]>key(c,'')[0]: i=j;break
    em='<em>' in L[0]; L.insert(i,'<li><strong>%s</strong> — %s %s(%s, %s)%s</li>'%(c,t,'<em>' if em else '',era,nat,'</em>' if em else ''))
    T[f]=T[f][:m.start(1)]+'\n'.join(L)+'\n'+T[f][m.end(1):]
def load(f,leis):
    a,b=block(f,leis); js='['+T[f][a:b]+']'
    return json.loads(subprocess.check_output(['node','-e','let s="";process.stdin.on("data",d=>s+=d).on("end",()=>console.log(JSON.stringify(eval(s))))'],input=js,text=True))
def comp(g,c,t,nc=None,nt=None,more=None):
    """a wrong word in a Comprehensive row: data file, page, noscript"""
    edit(D(g),False,c,t,nc,nt,None,more); ot=edit(P(g),False,c,t,nc,nt,None,more); ns(g,c,json.loads('"'+ot+'"'),nc,nt)
def leis(g,c,t,nc=None,nt=None,more=None,l=None):
    edit(DL(g),True,c,t,nc,nt,l,more); edit(P(g),True,c,t,nc,nt,l,more)
R=lambda l,s,c,t,nat,era,*f:{'l':l,'s':s,'c':c,'t':t,'nat':nat,'era':era,'key':'Variable','focus':list(f)}

# ---- 1. what she said yes to -------------------------------------------------------------------------------------------
# G2: not in the syllabus (Haydn "Allegretto in F"), and a double (BWV Anh 114 is Pezold's, printed once, under PEZOLD)
drop(D('2'),False,'HAYDN, J.','Allegretto in F major'); ns('2','HAYDN, J.','Allegretto in F major',gone=True)
for f in (D('2'),P('2')): drop(f,False,'ANON.','Menuet in G major BWV Anh 114')
ns('2','ANON.','Menuet in G major BWV Anh 114',gone=True)
# G2: printed (p. 58), in neither copy
for c,t,nat,era,*fo in (('LICHNER, H.','Allegro moderato (1st mvt from Sonatina Op. 49 No 1)','German','Romantic','Sonatina form','Finger fluency','Balanced phrasing'),
                        ('SCHUMANN, R.',"Soldatenmarsch [Soldier's march] No 2 from Album für die Jugend Op. 68",'German','Romantic','March character','Crisp rhythm','Chord playing')):
    add(D('2'),False,R('B','Manual',c,t,nat,era,*fo)); nsadd('2','B',c,t,era,nat)
def sync(g,lf):
    """page rows := every data row the page lacks (same list, series, composer, title)"""
    dat=load(DL(g) if lf else D(g),lf); k=lambda p:(p['l'],nn(p['t'])); have=[k(p) for p in load(P(g),lf)]; n=0
    for p in dat:
        if p['l']=='Collab': continue
        if k(p) in have: have.remove(k(p)); continue
        add(P(g),lf,{x:p[x] for x in ('l','s','c','t','nat','era','key','focus')}); n+=1
    return n
print('G2 page rows added',sync('2',False)); print('G3 page rows added',sync('3',False))
# Leisure: four Preliminary pieces (printed p. 89-90, before GRADE 1) sat in the Grade 1 page
for c,t in (('TRADITIONAL (arr. FRITH)','Scarborough fair'),('WEDGWOOD, P.','The brave knight'),('WEDGWOOD, P.','In the eyes of the tiger'),('WEDGWOOD, P.','Temple of doom')):
    drop(P('1'),True,c,t,'Manual')
print('Prelim Leisure page rows added',sync('P',True))
# G4 Leisure: Grade 3 Comprehensive pieces that are not in it; three that are printed (p. 94-95) and were in neither copy
edit(DL('4'),True,'TCHAIKOVSKY, P. arr. LANNING','Le matin en hiver','TCHAIKOVSKY, P.')
drop(P('4'),True,'SLAVICKÝ, K.','Im Wechseltakt')
for c,t in (('TANSMAN, A.','Fin des vacances'),('TSITSAROS, C.','Little mazurka'),('WAXMAN, F.','The mosquito'),('WESLEY-SMITH, M.',"Grey's beach"),('YU, J.','Flower riddle')):
    for f in (DL('4'),P('4')): drop(f,True,c,t,'Manual')
add(DL('4'),True,R('S1','S1','EDWARDS, R.','Andante con moto','Australian','Contemporary','Contemporary idiom','Expressive playing','Tonal colour'))
add(DL('4'),True,R('Manual','Manual','TCHAIKOVSKY, P.','Mazurka No 11 from Album pour enfants Op. 39','Russian','Romantic','Mazurka rhythm','Romantic character','Articulation'))
add(DL('4'),True,R('Manual','Manual','WEDGWOOD, P.','A rough sea shanty!','British','Contemporary','Rhythmic energy','Contemporary style','Character piece'))
print('G4 Leisure page rows added',sync('4',True))
# G8 Leisure: Beethoven's Andante is printed in Series 4 AND Series 1 (p. 100): the page was right, the data file lacked it.
# Series 4 prints KATS-CHERNIN Alexander rag and MACDOWELL Ungarisch: the lists had one row made of both
add(DL('8'),True,{**R('S1','Series 1','BEETHOVEN, L. van','Andante','German','Classical','Classical style','Cantabile','Phrasing')})
edit(P('8'),True,'BORNSBY, B.','The way it is','HORNSBY, B.')
t=rd(P('8')); assert t.count('"BORNSBY, B.":')==1 and t.count('"HORNSBY, B.":')==0; T[P('8')]=t.replace('"BORNSBY, B.":','"HORNSBY, B.":')
for f in (DL('8'),P('8')):
    edit(f,True,'MACDOWELL, E.','Alexander rag','KATS-CHERNIN, E.',None,'S4',{'nat':'Australian','era':'Contemporary'})
    add(f,True,R('S4','Series 4','MACDOWELL, E.','Ungarisch [Hungarian]','American','Romantic','Hungarian style','Rhythmic drive','Romantic expression'))

# ---- 2. the same kind of gap, found by the comparison --------------------------------------------------------------------
G6=[('B','CARR, B.','Yankee doodle','American','Classical','Theme and variations','Finger fluency','Articulation'),
 ('D','BARBELER, D.','Fragment of gratification No 3','Australian','Contemporary','Contemporary idiom','Tonal colour','Rhythmic precision'),
 ('D','DEBUSSY, C.','Pièce pour le vêtement du blessé [Piece for the dressing of the wounded] L 133','French','Modern','French style','Tone colour','Waltz character'),
 ('D','EDWARDS, R.','Vivace No 5 from Five little piano pieces','Australian','Contemporary','Contemporary idiom','Rhythmic energy','Clarity'),
 ('D','GILLOCK, W.','Happy birthday to you','American','Contemporary','Arrangement','Character','Stylistic flair'),
 ('D','GOOSSENS, E.','Good morning No 1 from Kaleidoscope Op. 18','English','Modern','Character piece','Tone colour','Articulation'),
 ('D','GOOSSENS, E.','The hurdy-gurdy man No 3 from Kaleidoscope Op. 18','English','Modern','Character piece','Ostinato','Articulation'),
 ('D','HYDE, M.','Prelude in B♭ from Five piano pieces','Australian','Modern','Lyrical playing','Pedalling','Expressive phrasing'),
 ('D','LABUNSKI, W.','Four variations on a theme by Paganini','Polish-American','Modern','Theme and variations','Technical fluency','Contrast'),
 ('D','MILNE, E.','Bittersweet No 9 from Pepperbox jazz Book 2','Australian','Contemporary','Jazz idiom','Lyrical playing','Balance'),
 ('D','MOMPOU, F.',"Cris dans la rue No 1 from Scènes d'enfants",'Spanish','Modern','Tone colour','Character piece','Rhythmic freedom'),
 ('D','NORTON, C.','Prelude 2 (Rumba 1)','British','Contemporary','Latin rhythm','Syncopation','Balance'),
 ('D','PROKOFIEV, S.','Repentirs [Regrets] Op. 65 No 5','Russian','Modern','Expressive melody','Chromatic harmony','Balance'),
 ('D','SCHMITZ, M.',"Jenny's Boogie",'German','Contemporary','Boogie-woogie','Left hand patterns','Rhythmic drive'),
 ('D','SUTHERLAND, M.','Chorale prelude from Second suite','Australian','Modern','Voicing','Legato playing','Contrapuntal texture'),
 ('D','VILLA-LOBOS, H.','Carangueijo [Crab] No 3 from Guia prático Volume 6','Brazilian','Modern','Folk influence','Rhythmic character','Articulation')]
for l,c,t,nat,era,*fo in G6:
    for f in (D('6'),P('6')): add(f,False,R(l,'Manual',c,t,nat,era,*fo))
    nsadd('6',l,c,t,era,nat)
joel=R('S3','Series 3','JOEL, B.','Root beer rag','American','Modern','Ragtime style','Finger agility','Rhythmic drive')
for f in (DL('7'),P('7')): add(f,True,joel)

edit(P('7'),True,'BACH, J.S.','Gavotte I & II from',None,"Gavotte I 6th movement and Gavotte II 7th movement from 'English' Suite in D minor BWV 811")
# ---- 3. wrong composer or title words ------------------------------------------------------------------------------------
comp('1','GURLITT, C.','Gavotte (Classics for pleasure','HANDEL, G.F.',None,{'era':'Baroque'})
comp('1','KLOSE, H.','Leap frog','KLOSE, C.'); comp('1','TANAKA, C.','Child of light 2','TANAKA, K.')
comp('1','HYDE, M.','My echo song',None,"Echo song (Children's suite No 1)")
comp('2','CHUA, S.','Funky fairies',None,'Funky fairy'); comp('2','BURGMÜLLER, J.','Iquîtude',None,'Inquiétude [Discomfort] No 18 from Op. 100')
comp('3','JACOBY, H.','Sonatina from The developing artist','JACOBY, R.')
comp('4','LEAHY, M.','Lear from Skins','LEAHY, C.','Lace from Skins'); comp('4','LIEBERMANN, L.','Boogleman',None,'Boogieman No 4 from Album for the young Op. 43'); comp('4','HIRAYOSHI, A.','Midnight fire festival','HIRAYOSHI, T.')
comp('P','HIRSCHBERG, D.','The little fisherman',None,'The fisherman')
comp('7','SHCHEDRIN, R.','Arpeggio No 11',None,'Arpeggio No 1 from Notebook for young people')
LF='La fileuse [Spinning song] No 18 from 18 characteristic studies Op. 109'   # printed No 18; the page spells the composer "BURGMÜLLER, F."
edit(D('7'),False,'BURGMÜLLER, J.','La fileuse',None,LF); edit(P('7'),False,'BURGMÜLLER, F.','La fileuse',None,LF); ns('7','BURGMÜLLER, J.','La fileuse [Spinning song]',None,LF)
comp('7','CZERNY, C.','Study in B minor No 13',None,'Study in B♭ major No 13 from Die Schule der Geläufigkeit Op. 299',{'key':'B♭ major'})
for g,L in {'P':[('DORNAN, M.','Three plus two','DORNAN, S.'),('BERLIN, I.','March of the goblins','BERLIN, B.'),('GOLDSTON, M.','The Japanese koto','GOLDSTON, C.'),('LADD, R.','Butcher boy rag','LADD, I.'),('STORER, T.',"Beginner",'STORER, S.'),('GIBSON, J.','From the top','GIBSON, M.'),('GRUBER, F.','C minor blues','GRUBER, U.'),('LADD, R.','Woe is me','LADD, I.'),('LOAM, H.','A passing storm','LOAM, A.'),('MOZART, W.A.','Minuet','MOZART, L.'),('TINGLEY, C.','Cubanera','TINGLEY, G.'),('CULLEN, J.','Paris promenade','CULLEN, D.'),('GRITTON, A.','Creepy crawly','GRITTON, P.'),('HALL, C.','Hong Kong ferry','HALL, P.'),('SCHAUM, J.','Big beat','SCHAUM, W.')],
 '1':[('AUSTIN, J.','Going Baroque','AUSTIN, G.'),('COSTLEY, D.','Dance of the gnomes','COSTLEY, K.'),('HAMMOND, D.','Dudes keep','HAMMOND, H.'),('ROSSI, M.','A wild chase','ROSSI, W.-A.'),('GIBSON, J., STAVRINOUDIS, P. and BAKER, D.','Hot chilli','GIBSON, M., STAVRINOUDIS, J. and BAKER, S.'),('HICKS-WARD, M.','Boogie blues','HICKS-WARD, K.'),('BAUMER, D.','The mad hatter','BAUMER, S.'),('KEANE, D.','The ambling','KEANE, R.'),('RENFROW, J.','Ragtime ecossaise','RENFROW, K.'),('TANAKA, C.','Child of light 2','TANAKA, K.'),('BLACKWELL, A.','Railroad blues','BLACKWELL, D.'),('HALL, C.','Mexican fiesta','HALL, P.'),('MACARDLE, P.','Snowball rag','MACARDLE, F.')],
 '2':[('NICKLAUS, C.','Fantasie','NICKLAUS, M.'),('STORER, H.','Summer days','STORER, S.'),('STORER, H.','Waltz','STORER, S.')],
 '4':[('ARNOLD, M.','Tambo tango','ARNOLD, G.'),('MATTHEWS, W.',"Emily",'MATTHEWS, M.'),('PODGORNOV, I.','Ragtime on','PODGORNOV, N.'),('KEANE, L.','Brolga ballet','KEANE, R.'),('ROLAND, N.','Jessica','ROLAND, B.'),('KLOSE, M.','Cool stepper','KLOSE, C.')]}.items():
    for c,t,nc in L: leis(g,c,t,nc)

# ---- 4. counts and the home chip -------------------------------------------------------------------------------------------
for g in 'P12345678':
    f=P(g); rs=load(f,False); by={}
    for p in rs: by[p['l']]=by.get(p['l'],0)+1
    for l in 'ABCD':
        if l in by:
            T[f],n=re.subn(r'(<h2>List %s — )\d+'%l,lambda m:m[1]+str(by[l]),T[f]); assert n==1
            m=re.search(r'<h2>List %s — \d+ pieces</h2><ul>\n(.*?)</ul>'%l,T[f],re.S); assert m[1].count('<li>')==by[l],(g,l,m[1].count('<li>'),by[l])
    a,b=[sorted((p['l'],nn(p['t'])) for p in z) for z in (rs,load(D(g),False))]; assert a==b,(g,set(a)^set(b))
    a,b=[sorted((p['l'],nn(p['t'].split(' (')[0])[:9]) for p in z) for z in (load(f,True),load(DL(g),True))]; assert a==b,(g,set(a)^set(b))
    for p in rs+load(f,True)+load(D(g),False)+load(DL(g),True): assert len(p['focus'])==3,p
    print(g,len(rs),by,'leisure',len(load(DL(g),True)),len(load(f,True)))
def num(f,a,b,n):
    if rd(f).count(a)!=n: die('count',f,a,rd(f).count(a))
    T[f]=T[f].replace(a,b)
num(P('6'),'— 160 pieces across','— 176 pieces across',1); num(P('7'),'— 148 pieces across','— 181 pieces across',1)
num(P('8'),'all 145 pieces','all 184 pieces',1); num(P('8'),'(145 Works)','(184 Works)',1)
for f in ('index.html','home-preview.html'):
    num(f,"piano-repertoire_g6.html','160'","piano-repertoire_g6.html','176'",1); num(f,"G7/piano-repertoire_g7.html','148'","G7/piano-repertoire_g7.html','181'",1); num(f,"G8/piano-repertoire_g8.html','145'","G8/piano-repertoire_g8.html','184'",1)
    num(f,"return bdg(lc.bg, lc.color, 'List ' + p.l);","return bdg(lc.bg, lc.color, p.l === 'Collab' ? 'Collab' : 'List ' + p.l);",1)
    num(f,"{p.l && <span><b style={{color:'#8a8cb0'}}>List</b> {p.l}</span>}","{p.l && (p.l === 'Collab' ? <span><b style={{color:'#8a8cb0'}}>Collab</b>{p.sub ? ' in place of List ' + p.sub : ''}</span> : <span><b style={{color:'#8a8cb0'}}>List</b> {p.l}</span>)}",1)
# (the Leisure "List S4" chip, hidden the same day, was edited straight in index.html and home-preview.html)
for f,t in T.items():
    if t!=open(os.path.join(repo,f),encoding='utf-8').read():
        open(os.path.join(repo,f),'w',encoding='utf-8').write(t); print('written',f)
