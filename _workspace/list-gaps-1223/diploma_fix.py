#!/usr/bin/env python3
"""ATCL / LTCL / FTCL against Trinity's 2026 list (May 2026 PDF, by column), LRSM / FRSM 'selected' rows written out. diploma_fix.py <repo> [--write]  (one-time)"""
import sys,re,os,json,html,collections,unicodedata
repo=sys.argv[1]; W='--write' in sys.argv
rd=lambda f:open(f'{repo}/{f}',encoding='utf-8').read()
def wr(f,t):
    if W: open(f'{repo}/{f}','w',encoding='utf-8').write(t)
TAILS="Classical Vocal Reprints|Chappell|Jonas Petronis|Mother Earth|Ricordi (out of print)|Noten Roehr|Novello|Bärenreiter Praha|Edward B Marks|Sounz|Broude|Leduc|Hunt|Zimmermann|Hal Leonard|Heugel|OUP|Henle / People's Music Publishing House|Canadian Music Centre|Henle (no. 1) Trinity (no. 2)|Belaieff|Kalmus|Tonger|B-Note|B-note|Arsis Press|Masters|Lemoine|Fennica Gehrman|Hamelle|Grupo Editorial Todamérica|EMI Australia|Performer’s Edition|Score Exchange|Piano Rare Scores|Amos|Allegro/OUP archive|Peermusic|Forberg|Echo North Music|Hansen|Panton|Ronald Stevenson|Könemann|Chapple|Amphion|Edition HH|Ivory Classics|Peters (out of print)|waltercosand.com|AMP (archive)|scorser.com|Musescore|Muzyka|Bardic|Cranz".split('|')
N=dict(TCOMP={'COLLEY, B.':'COLLEY, Rob','DIBBLE, J.':'DIBBLE, Matt','GAMBE, R.':'GAMBE','GARDINER, J.':'GARDINER','SUTTON, G.':'SUTTON, Adrian','ZAHRA, J.':'ZAHRA, Ruben','RITCHIE, J.':'RITCHIE, A.','JOHNSON, J.':'JOHNSON','ANDERSON, L.':'ANDERSON, Julian','ZHANG, Y.':'ZHANG','REN, Y.':'REN, Guang','Čiurlionis':'ČIURLIONIS, M.K.','Fábregas':'FÁBREGAS, Elisenda'})
NAT={'ANDERSON, Julian':'British','CUMMING, R.':'American','GAMBE':'','JOHNSON':'','GARDINER':'','REINHOLD, H.':'Austrian'}
ERA={'REN, Guang':'Modern'}
# (list, composer, start of the title now): what to add at the end, or a whole new title with '='
T={'atcl':[('BACH, J.S.','Die Seele ruht',', transc. Bauer'),('BACH, J.S.','Ich ruf zu dir',', transc. Busoni'),('BACH, J.S.','Nun komm',', transc. Busoni'),('GLINKA, M.','The Lark',', transc. Balakirev'),
 ('RACHMANINOFF, S.','Kreisler Liebesleid','=Liebesleid (Kreisler) (from Piano Compositions vol. 2)'),('REN, Guang','Silver Clouds',', arr. Wang'),
 ('COLLEY, Rob','The Rob','=Rob Colley Advanced Piano Collection, any one or more of the following: - Firefly - Carousel - Tordion - Furiant - Funk Patrol - Round Dance - Action Song - The Toy Museum - La belle dame sans merci - Prayer')],
'ltcl':[('BACH, J.S.','Toccata and Fugue in D minor, BWV 565',', transc. Busoni'),('BACH, J.S.','Toccata in D minor (from The Alex',', transc. Siloti'),('CHOPIN, F.','Romance from Piano Concerto',', transc. Balakirev'),('FAURÉ, G.','Dolly Suite',', arr. Cortot'),('FAURÉ, G.','Après un rêve',', arr. Grainger'),
 ('RODGERS, R.','My Favorite',', arr. Hough'),('RODGERS, R.','The Carousel',', arr. Hough'),('RESPIGHI, O.','Six Pieces','=Six Pieces for Piano, Studio (no. 5)')],
'ftcl':[('BACH, J.S.','Chaconne',', transc. Busoni'),('BACH, J.S.','Toccata, Adagio',', transc. Busoni'),('BACH, J.S.','Passacaglia',', transc. Say'),('BERNSTEIN, L.','Piano Sonata','=Piano Sonata'),('CHOPIN, F.','Transcriptions of Etudes',', transc. Godowsky'),('DEBUSSY, C.','Prélude à l',', transc. Gryaznov'),
 ('GERSHWIN, G.','7 Virtuoso',', arr. Wild'),('HOROWITZ, V.','Carmen',', transc. Jeffery'),('LECUONA, E.','Malag',', transc. Volodos'),('MENDELSSOHN, F.','Sonata in B♭','=Sonata in B♭, op. 106'),('RACHMANINOFF, S.','Italian Polka',', transc. Gryaznov'),('ROSSINI, G.','Figaro',', arr. Ginzburg'),
 ('SAINT-SAËNS, C.','Danse macabre',', arr. Liszt'),('SMETANA, B.','Kaan Vltava','=Vltava (The Moldau) (from Má Vlast), arr. de Kaan'),('STRAUSS, J.','Tritsch',', transc. Cziffra'),('STRAUSS, J.','Concert Para',', transc. Godowsky'),('STRAVINSKY, I.','Oiseau de feu',', transc. Agosti'),('TCHAIKOVSKY, P.','Dance of the Four',', arr. Wild'),
 ('LONGÁS, F.','Torres','=Aragón'),('MARTIN, F.','F No','=No. VIII from Eight Preludes'),('MOREL, F.','F É','=Étude de Sonorité no. 2 (from Deux études de sonorité)')]}
NEW={'ltcl':[('RESPIGHI, O.',{'c':'RIMSKY-KORSAKOV, N.','t':'The Flight of the Bumblebee, transc. Rachmaninov','nat':'Russian','era':'Romantic'})],
'ftcl':[('BERNSTEIN, L.',{'c':'BERNSTEIN, L.','t':'West Side Story, transc. Tenenbaum','nat':'American','era':'Modern'}),('MENDELSSOHN, F.',{'c':'MENDELSSOHN, F.','t':'Scherzo from A Midsummer Night’s Dream, transc. Rachmaninov','nat':'German','era':'Romantic'})]}
P2={'RIMSKY-KORSAKOV, N.':'Nikolai_Rimsky-Korsakov','RITCHIE, A.':'Anthony_Ritchie_(composer)'}
sk=lambda c:''.join(x for x in unicodedata.normalize('NFD',c.upper()) if not unicodedata.combining(x))
tc=lambda c:re.sub(r"[^\W\d_]{2,}",lambda m:m[0][0]+m[0][1:].lower() if m[0].isupper() else m[0],c)
used=set()
for g in ('atcl','ltcl','ftcl'):
    f=f'Trinity/Diploma/data_trinity_{g}.js'; t=rd(f); done=set(); ch=0
    head,rest=t.split('= [\n',1); body,foot=rest.split('\n];',1); out=[]; R=[]
    for ln in body.split('\n'):
        m=re.match(r'(\s*)\{(.*)\}(,?)\s*$',ln)
        if not m: out.append(ln); continue
        r=json.loads('{'+m[2]+'}'); o=dict(r)
        r['c']=N['TCOMP'].get(r['c'],r['c'])
        for x in TAILS:
            if r['t'].endswith(' '+x): r['t']=r['t'][:-len(x)-1].rstrip(); used.add(x); break
        for i,(c,s,a) in enumerate(T[g]):
            if r['c']==c and r['t'].startswith(s) and i not in done: r['t']=a[1:] if a[0]=='=' else r['t']+a; done.add(i); break
        if r['c']=='WILKINSON, M.': r['c'],r['nat']=('WILKINSON, Garry','') if g=='atcl' else ('WILKINSON','')
        r['nat']=NAT.get(r['c'],r['nat']); r['era']=ERA.get(r['c'],r['era'])
        ch+=r!=o; out.append('  '+json.dumps(r,ensure_ascii=False).replace('{','{ ',1)[:-1]+' },'); R.append(r)
        for c,n in list(NEW.get(g,[])):
            pass
    for c,n in NEW.get(g,[]):
        n=dict(n,focus=[]); idx=max(i for i,l in enumerate(out) if l.startswith('  {') and f'"c": "{c}"' in l and (c!='BERNSTEIN, L.' or 'Piano Sonata' in l) and (c!='MENDELSSOHN, F.' or 'op. 106' in l))
        out.insert(idx+1,'  '+json.dumps(n,ensure_ascii=False).replace('{','{ ',1)[:-1]+' },'); R.append(n)
    old=int(re.search(r'(\d+) works',head)[1]); new=len(R)
    assert len(done)==len(T[g]),[T[g][i] for i in range(len(T[g])) if i not in done]
    t=head.replace(f'{old} works',f'{new} works')+'= [\n'+'\n'.join(out)+'\n];'+foot; wr(f,t)
    h=f'Trinity/Diploma/piano-repertoire_trinity_{g}.html'; p=rd(h)
    if old!=new:
        p=re.sub(rf'\b{old}( (?:Works|works|pieces|own-choice))',lambda m:str(new)+m[1],p)
    n=p.index('<noscript>',p.index('COMPOSER_LINKS')); e=p.index('</noscript>',n); ns=p[n:e]
    li=lambda r:f'<li><strong>{html.escape(r["c"],quote=False)}</strong> — {html.escape(r["t"],quote=False)} ({r["era"]}'+(f', {r["nat"]}' if r['nat'] else '')+')</li>\n'
    ns=re.sub(r'<ul>\n.*?</ul>',lambda m:'<ul>\n'+''.join(map(li,sorted(R,key=lambda r:sk(r['c']))))+'</ul>',ns,flags=re.S); p=p[:n]+ns+p[e:]
    ec=collections.Counter(r['era'] for r in R); cc=collections.Counter(r['c'] for r in R); nc=collections.Counter(r['nat'] for r in R if r['nat'])
    s='By period: '+', '.join(f'{x} {a}' for a,x in ec.most_common())+'. Composers with the most works: '+', '.join(f'{tc(a)} ({x})' for a,x in cc.most_common(3))+f'. {len(cc)} composers in all, most often '+', '.join(f'{a} ({x})' for a,x in nc.most_common(3))+'.'
    p,k=re.subn(r'By period: .*?</p>',lambda m:html.escape(s,quote=False)+'</p>',p,count=1); assert k==1
    a,b=p.split('const COMPOSER_LINKS = {',1); have=b.split('};',1)[0]
    ad=''.join(f'  "{c}": "https://en.wikipedia.org/wiki/{u}",\n' for c,u in P2.items() if c in cc and f'"{c}"' not in have)
    p=a+'const COMPOSER_LINKS = {\n'+ad+b.lstrip('\n')
    p=p.replace("encodeURIComponent(p.c.split(',')[0])","encodeURIComponent(p.c.replace(/^([^,]+), ([^,]+?)(,| and |$).*/, '$2 $1')+' composer')").replace('new Set(DATA.map(p => p.nat))','new Set(DATA.map(p => p.nat).filter(Boolean))')
    wr(h,p); print(g,old,'->',new,'rows changed',ch); print('  ',s)
    for r in R:
        if re.search(r' (Edition|Press|Scores|Music|Classics|Reprints|[A-Z][a-z]+ [A-Z][a-z]+)$',r['t']): print('   look:',r['c'],'|',r['t'])
print('tails not met',set(TAILS)-used)
# LRSM / FRSM
L=[('Any one or two Preludes and Fugues from','Any one or two Preludes and Fugues from ‘The Well-Tempered Clavier’: Part 1 Nos. 3, 4, 7, 8, 20, 24; Part 2 Nos. 3, 4, 10, 14, 16, 18, 21, 22, 23, 24'),
("Any one, two or three of the 6 pieces from 'Images'",'Any one, two or three of the 6 pieces from ‘Images’, 1st and 2nd Sets'),
('Any two selected Préludes','Any two Préludes from: Book 1 Nos. 3, 5, 7, 11; Book 2 Nos. 4, 7, 8, 11, 12'),
('Selected Interludes and Fugues from','Any one or two Interludes and Fugues from ‘Ludus Tonalis’: Fuga secunda in G, Fuga quinta in E, Fuga nona in B♭ (each with its Interludium)'),
('Selected Preludes and Fugues from \'Six','Any one or two from ‘Six Preludes and Fugues’, Op. 35: No. 1 in E minor, No. 3 in B minor, No. 5 in F minor'),
('Selected Préludes from','Any one from the 8 ‘Préludes’: No. 3 ‘Le Nombre léger’, No. 4 ‘Instants défunts’'),
('Selected pieces from \'20 Regards','Any one from ‘20 Regards sur l’Enfant Jésus’: Nos. 8, 11, 14, 15, 16'),
('Selected Preludes from Op. 23','Any one Prelude from: Op. 23 Nos. 3, 4, 5, 10; Op. 32 Nos. 1, 2, 3, 4, 6, 8, 9, 10, 13'),
('Selected movts from \'Miroirs','Any one from ‘Miroirs’: No. 1 ‘Noctuelles’, No. 3 ‘Une Barque sur l’Océan’, No. 4 ‘Alborada del gracioso’'),
('Selected pairs of Sonatas','Any one or two pairs of Sonatas: Kp. 52 and 96; Kp. 115 and 116; Kp. 426 and 427; Kp. 544 and 545; Kp. 424 and 425'),
('Selected Preludes and Fugues from \'24','Any one or two from ‘24 Preludes and Fugues’, Op. 87: No. 4 in E minor, No. 7 in A, No. 15 in D♭, No. 17 in A♭'),
('Any two or three of the following, arr. MacGregor','Any two or three of Aries, Miss D. D. and Scorpio, arr. Joanna MacGregor')]
F=[('Selected Études from Books 1 and 2','Any one or two from ‘Études’: Book 1 Nos. 2, 3, 4, 5; Book 2 Nos. 8, 9, 10, 13'),('Selected pieces after Nina Simone','Any one or more, after Nina Simone: Blackbird, Little Girl Blue, Good Bait')]
for g,X in (('lrsm',L),('frsm',F)):
    for f in (f'ABRSM/Diploma/data_abrsm_{g}.js',f'ABRSM/Diploma/piano-repertoire_abrsm_{g}.html'):
        t=rd(f)
        for a,b in X:
            t,k=re.subn(r'("t": ?")'+re.escape(a)+r'[^"]*"',lambda m:m[1]+b+'"',t)
            k2=1
            if f.endswith('html'): t,k2=re.subn(r'(<li><strong>[^<\n]*</strong> — )'+re.escape(html.escape(a,quote=False))+r'[^\n]*?( <em>)',lambda m:m[1]+b+m[2],t)
            if (k,k2)!=(1,1): print('??',f,a,k,k2)
        if g=='lrsm' and f.endswith('js'): t=t.replace('// Total: 91 entries','// Total: 139 entries')
        wr(f,t)
