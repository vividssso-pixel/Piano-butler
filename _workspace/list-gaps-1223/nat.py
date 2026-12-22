#!/usr/bin/env python3
"""Wrong composer nationalities in the AMEB lists (her 23 Dec 2026 00:21 "계속 잔처리 부탁해"). nat.py <repo> [--write]
(composer as written, place, now -> right). Places: P,1..8 Comprehensive, PL..8L Leisure. G5 is left out (another window has its page)."""
import sys,re,os
repo=sys.argv[1]; W='--write' in sys.argv
A='Australian'; U='American'; B='British'
X=[('MILNE, E.','P PL 1 1L 2',A),('BAILEY, K.','1 1L',A),('BENJAMIN, A.','6 8 8L',A),('BOWMAN, C.','6',A),('EVANS, L.','6',A),('AGNEW, R.','6',A),
('ISAACS, M.','6',A),('HILL, A.','6',A),('CAIROS-REGO, I. de','6',A),('KEANE, R.','1L',A),('LADD, I.','PL',A),
('KLOSE, C.','1 4L',U),('OLSON, K.','4',U),('ROSSI, W.-A.','1L',U),('ROSSI, W.','4L',U),('BOYD, B.','4L',U),('PESKANOV, A.','2',U),('COSTLEY, K.','1L',U),('AUSTIN, G.','1L',U),
('HALL, P.','PL 1L',B),('BLACKWELL, D.','1L',B),('SCHÖNMEHL, M.','4','German'),('SCHMITZ, M.','4L','German'),('PIECZONKA, A.','7L','German'),
('TREMAIN, R.','1','New Zealand'),('BERKOVICH, I.','2','Ukrainian'),('VANHAL, J.','3','Czech'),('HELLER, S.','3 4','Hungarian'),('EBERL, A.','6','Austrian'),('MARTÍNEZ, M. von','6','Austrian'),
('MOSZKOWSKI, M.','6 8','Polish'),('FIELD, J.','6','Irish'),('OFFENBACH, J. arr. MAGNUS.','7L','French'),('YU, J.','7','Chinese-Australian'),('RUSSELL, O.','7L','Jamaican'),('MATTHEWS, M.','4L','Unknown')]
T={}
def rd(f):
    if f not in T: T[f]=open(os.path.join(repo,f),encoding='utf-8').read()
    return T[f]
def names(pl):
    g=pl.rstrip('L'); L=pl.endswith('L'); d='Prelim' if g=='P' else 'G'+g; k='prelim' if g=='P' else 'g'+g
    data=f'{d}/data_{k}'+('_leisure' if L else '_comp' if g=='6' else '')+'.js'; return data,f'{d}/piano-repertoire_{k}.html',L
tot=0
# composer spelled wrongly in the page's own copy (the data file had it right)
for f,a,b in (('G4/piano-repertoire_g4.html','"SCHOEMEHL, D."','"SCHÖNMEHL, M."'),('G4/piano-repertoire_g4.html','"c":"MUSORGSKY, P."','"c":"MUSORGSKY, M."'),('G8/piano-repertoire_g8.html','"c": "GERSHWIN, E."','"c": "GERSHWIN, G."')):
    print(a,rd(f).count(a)); assert rd(f).count(a)>=1; T[f]=T[f].replace(a,b)
for c,pls,nat in X:
    for pl in pls.split():
        data,page,L=names(pl); cnt=[]
        for f in (data,page):
            t=rd(f); m=[m for m in re.finditer(r'const DATA_\w+ *= *\[',t) if ('LEIS' in m[0])==L]; assert len(m)==1,(f,L)
            a=m[0].end(); b=t.index('\n];',a); n=0
            # the page may end the name with a dot or not
            pat=re.compile(r'("c": *"%s\.?"[^{}]*?"nat": *)"([^"]*)"'%re.escape(c).replace(r'\.$',''))
            def sub(k):
                global tot
                nonlocal_n[0]+= (k[2]!=nat); return k[1]+'"'+nat+'"'
            nonlocal_n=[0]; body,h=pat.subn(sub,t[a:b]); T[f]=t[:a]+body+t[b:]; cnt.append((h,nonlocal_n[0]))
        ns=0
        if not L:
            t=rd(page); out=[]
            for x in t.split('\n'):
                if x.startswith(('<li><strong>%s</strong> — '%c,'<li><strong>%s.</strong> — '%c)):
                    y=re.sub(r'(\((?:[^(),]*), )[^()]*(\)(?:</em>)?</li>)$',lambda k:k[1]+nat+k[2],x); ns+=1; x=y
                out.append(x)
            T[page]='\n'.join(out)
        flag='' if cnt[0]==cnt[1] and cnt[0][1] and (L or ns==cnt[0][0]) else '  <-- LOOK'
        print(c,pl,'->',nat,'data',cnt[0],'page',cnt[1],'noscript',ns,flag); tot+=cnt[0][1]
print('rows changed (data)',tot)
if W:
    for f,t in T.items(): open(os.path.join(repo,f),'w',encoding='utf-8').write(t)
