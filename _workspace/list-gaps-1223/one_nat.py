#!/usr/bin/env python3
"""One nationality per composer + wrong initials in the diploma lists (her 23 Dec 09:21). one_nat.py <repo> --data|--pages [--write]"""
import sys,re,subprocess,os,collections
repo=sys.argv[1]; W='--write' in sys.argv; PAGES='--pages' in sys.argv
# surname, first letter(s) of the name -> the one nationality; sources in README-one-nat.md
NAT={'AGAY, D':'Hungarian-American','ALBERGA, E':'Jamaican','BERENS, H':'Swedish','CARLSON, R':'Australian','FRANCK, C':'Belgian','HAMMOND, H':'British',
'KUHLAU, F':'Danish','MCDONAGH, A':'Irish','MENOTTI, G':'Italian','MOSZKOWSKI, M':'Polish','PLEYEL, I':'Austrian','RUSSELL, O':'Jamaican','SCHMITZ, M':'German',
'STORER, S':'Australian','TANSMAN, A':'Polish','TCHEREPNIN, A':'Russian-American','TINGLEY, G':'American','ANONYMOUS':'Unknown',
'KAPUSTIN, N':'Russian','BORTKIEWICZ, S':'Ukrainian'}
# wrong initial -> the syllabus (2026 AMEB Manual of Syllabuses, AMusA and LMusA piano lists), only in these two lists
INI={'CARMICHAEL, H.':'CARMICHAEL, J.','GREENBAUM, H.':'GREENBAUM, S.','HAMMOND, D.':'HAMMOND, J.','OVERMAN, R.':'OVERMAN, M.','PARKER, C.':'PARKER, K.','SABIN, W.':'SABIN, N.','SCHULTZ, H.':'SCHULTZ, A.','BOYD, B.':'BOYD, A.'}
ERA=r'(?:Baroque|Classical|Romantic|Modern|Contemporary|Renaissance|Impressionist)'
log=collections.Counter()
for f in subprocess.check_output(['git','-C',repo,'ls-files','Prelim/*','G?/*','CertP/*','AMusA/*','LMusA/*','ABRSM/*','Trinity/*'],text=True).split('\n'):
    page=f.endswith('.html')
    if not re.search(r'(data_\w+\.js|repertoire_\w+\.html)$',f) or 'preview' in f or page!=PAGES: continue
    p=os.path.join(repo,f); t=o=open(p,encoding='utf-8',newline='').read()
    if re.match(r'[AL]MusA/',f):
        for a,b in INI.items():
            n=t.count('"'+a+'"')+t.count('<strong>'+a+'</strong>'); log[a+' -> '+b]+=n
            t=t.replace('"'+a+'"','"'+b+'"').replace('<strong>'+a+'</strong>','<strong>'+b+'</strong>')
    for who,nat in NAT.items():
        w=re.escape(who)+(r'[^",]*' if ',' in who else '')
        if who.split(',')[0] in ('AGAY','ALBERGA','BERENS','BORTKIEWICZ','FRANCK','KAPUSTIN','KUHLAU','MENOTTI','MOSZKOWSKI','PLEYEL','TANSMAN','TCHEREPNIN'): w='(?:'+w+'|'+who.split(',')[0]+')'  # some lists print the surname alone
        def s(m):
            if m[2]!=nat: log[f'{who}: {m[2]} -> {nat}']+=1
            return m[1]+nat+m[3]
        t=re.sub(r'("?\bc"?\s*:\s*"'+w+r'"[^{}]*?"?\bnat"?\s*:\s*")([^"]*)(")',s,t,flags=re.I)
        t=re.sub(r'(<strong>'+w+r'</strong>[^\n]*?\((?:<em>)?'+ERA+r', )([^)<]*)(\))',s,t,flags=re.I)
    if t!=o:
        assert t.count('\n')==o.count('\n'); print(f)
        if W: open(p,'w',encoding='utf-8',newline='').write(t)
for k,v in sorted(log.items()): print('  ',v,k)
