#!/usr/bin/env python3
"""One era per composer, and wrong eras (her 23 Dec 15:21 "응"). eras.py <repo> [--write]   Reasons: README-eras.md"""
import sys,re,subprocess,os,collections
repo=sys.argv[1]; W='--write' in sys.argv; V='-v' in sys.argv
R={
'Baroque':'MARCELLO, B|PARADI[ES]S?, |PARADIES|GALUPPI, B|ARNE, T|ALCOCK, |BERG, G|BUXTEHUDE|GAMBARINI|FIOCCO',
'Classical':'CZERNY|BACH, C\\.? ?P|BACH, J\\.? ?C\\.? ?F|BEETHOVEN|HASLINGER|MART[IÍ]N?[NE]*Z, M|HOOK, J|ALB[EÉ]NIZ, M|WILTON, C|SAINT-GEORGES|ATTRIB\\.',
'Romantic':'ALB[EÉ]NIZ$|ALB[EÉ]NIZ, I|CHAMINADE|GRANADOS|BEACH, A|GRE[T]?CHANINOV|PUCCINI|REINECKE|BONIS|HOFMANN, H|BURGM[UÜ]LLER|GADE, N|KIRCHNER|MASSENET|NIELSEN|RUBINSTEIN|MOSZKOWSKI|REGER|REBIKOV|BURLEIGH|K[OÖ]HLER|GURLITT|FIELD(, J|$)|ARENSKY|FARRENC|SPINDLER|GLI[EÈ]RE|GOEDICKE|IRELAND|BOWEN, Y|BOWEN$|ANDR[EÉ]E|LINDEMAN|G[OÖ]RRES|PAINE',
'Modern':'ARLEN|RAVEL|SZYMANOWSKI, K|SZYMANOWSKI$|DEBUSSY|SATIE|KHACHATURIAN|MOMPOU|TURINA|JOPLIN|BARBER, S|BARBER$|BERG, A|BERG$|GINASTERA|SCHOENBERG|TIPPETT|COPLAND|MUCZYNSKI|WEBERN|BERNSTEIN, L|AGNEW|HYDE, M|SUTHERLAND|PETERSON, O|ELLINGTON|BRUBECK|HUTCHENS|BRITTEN|LUTOS[LŁ]AWSKI|MONK, T|RODGERS, R|CARMICHAEL, H|GERSHWIN|WILLIAMS, S|WILLIAMS, VAUGHAN|HOWELLS|HESSE, M|SANCAN|DUNHILL|ALWYN|CARSE|LAST, J|EVANS, L|HARLINE|ADAIR',
'Contemporary':'ALBERGA|MACGREGOR|COREA|HOUGH|LENNON|GILLOCK|HOLLAND, D|HEFTI|EASTON|JOEL, B|EL-DABH|WILLIAMS, JOHN|WILLIAMS, J|SCULTHORPE|CAPERS|JOHN, E|JOBIM|LEGRAND|BENNETT, R|KELLY, B|MEALE|BRUMBY|MYERS, S|SCHIFRIN|RUSSELL, O|LABURDA|DIEMER|SCH(?:O|Ö|OE)NMEHL|MOREL|PIAZZOLLA|EAGLES|CHAPPLE|BARRATT|BOYD, B|ROSSI, W|HISAISHI|MIER, M|WELLS, E|KAZHLAYEV|ALEXANDER, D|THOMSON, D|HAMMOND, H|LOUDOV|ILES, N|SWAYNE|HEDGES|NEUGASIMOV|KIMURA|HARRIS, P|MITCHELL, J|POTTLE|GORANSON|EILISH|SCOFIELD|HARTSELL|MCDONAGH|KURSTIN|GAD, JOHN|SIFFORD|ROMAN, CAPALDI|IKEDA|LANE, P|BAREILLES|COOK, ALICIA|BERWIN|BORISOVA|ROLLIN|HARVEY, P|MERCURY|MONTAGUE|OKOYE|WOLF, P|YI, CHEN|MULSANT|UZOIGWE|FRANCES-HOAD|GARLAND, T|KORN, U|MCDOWALL|CHAMBERLAIN, L|HALL, P|MARSHALL, K|JOLLIFFE|GIBSON, GEORGE|HEUMANN, H',
}
RX=[(e,re.compile('^(?:'+p+')',re.I)) for e,p in R.items()]
def era(c,t,old):
    if re.match('BUSONI',c,re.I): return old                       # Bach-Busoni etc. stay as they are
    if re.match('S(C|K)R[IY]ABIN',c,re.I):                                # early to Op. 52 Romantic, from Op. 53 Modern
        m=re.search(r'Op\.? ?(\d+)',t,re.I); return ('Modern' if int(m[1])>=53 else 'Romantic') if m else old
    for e,rx in RX:
        if rx.match(c): return e
    return old
E=r'(?:Baroque|Classical|Romantic|Modern|Contemporary)'
log=collections.Counter(); left=collections.defaultdict(set)
for f in subprocess.check_output(['git','-C',repo,'ls-files','Prelim/*','G?/*','CertP/*','AMusA/*','LMusA/*','ABRSM/*','Trinity/*','index.html','home-preview.html'],text=True).split('\n'):
    if not re.search(r'(data_\w+\.js|repertoire_\w+\.html|index\.html|home-preview\.html)$',f) or re.search(r'g8-preview|data_g[56]\.js',f): continue
    p=os.path.join(repo,f); t=o=open(p,encoding='utf-8',newline='').read(); un=lambda s:re.sub(r'\\u([0-9a-f]{4})',lambda m:chr(int(m[1],16)),s)
    isdata=f.endswith('.js')
    def row(m):
        c=re.search(r'"?\bc"?\s*:\s*"((?:[^"\\]|\\.)*)"',m[0]); ti=re.search(r'"?\bt"?\s*:\s*"((?:[^"\\]|\\.)*)"',m[0]); er=re.search(r'("?\bera"?\s*:\s*")('+E+')(")',m[0])
        if not(c and ti and er): return m[0]
        n=era(un(c[1]),un(ti[1]),er[2])
        if isdata: left[un(c[1]).split(',')[0].upper()+','+(un(c[1]).split(', ')+[''])[1][:1].upper()].add(n)
        if n==er[2]: return m[0]
        log[('data ' if isdata else 'page ')+f'{un(c[1])[:28]}: {er[2]} -> {n}']+=1
        return m[0][:er.start(2)]+n+m[0][er.end(2):]
    t=re.sub(r'\{[^{}]*\}',row,t)
    def li(m):
        n=era(re.sub('&amp;','&',m[2]),m[4],m[6])
        if n!=m[6]: log['noscript']+=1
        return m[1]+m[2]+m[3]+m[4]+m[5]+n+m[7]
    t=re.sub(r'(<li><strong>)([^<]*)(</strong>)([^\n]*?)(\((?:<em>)?|<em>\()('+E+r')(, [^\n]*</li>)',li,t)
    if t!=o:
        assert t.count('\n')==o.count('\n')
        if W: open(p,'w',encoding='utf-8',newline='').write(t)
print('data rows',sum(v for k,v in log.items() if k.startswith('data')),'page rows',sum(v for k,v in log.items() if k.startswith('page')),'noscript',log['noscript'])
if V: print(' | '.join(f'{k[5:]} x{v}' for k,v in sorted(log.items()) if k.startswith('data')))
print('still two:',{k:sorted(v) for k,v in left.items() if len(v)>1})
