#!/usr/bin/env python3
"""Trinity Initial-Grade 8: every row from Trinity's own repertoire list (trinity_grades.txt). trinity_grades.py <repo> [--write]"""
import sys,re,os,glob,json,collections,unicodedata,html
repo=sys.argv[1]; W='--write' in sys.argv; here=os.path.dirname(os.path.abspath(__file__))
E=dict(B='Baroque',C='Classical',R='Romantic',M='Modern',X='Contemporary')
T=collections.OrderedDict(); g=None
for l in open(os.path.join(here,'trinity_grades.txt'),encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    if l[0]=='@': g=l[1:]; T[g]=[]; continue
    q=l.split('|'); T[g].append(dict(grp=q[0] if len(q)==5 else '',c=q[-4],t=q[-3].replace('F# ','F♯ ').replace('G# ','G♯ ').replace("'",'’') if 0 else q[-3],nat=q[-2],era=E[q[-1]]))
links={}
for p in glob.glob(repo+'/**/piano-repertoire*.html',recursive=True):
    if re.search('_workspace|outputs|_drafts|preview',p): continue
    t=open(p,encoding='utf-8').read()
    if 'COMPOSER_LINKS' not in t: continue
    for m in re.finditer(r'"([^"]+)"\s*:\s*"(https://en\.wikipedia\.org/wiki/[^"]+)"',t.split('COMPOSER_LINKS',1)[1].split('};',1)[0]): links.setdefault(m[1],m[2])
sk=lambda c:''.join(x for x in unicodedata.normalize('NFD',c.upper()) if not unicodedata.combining(x))
tc=lambda c:re.sub(r"[^\W\d_]{2,}",lambda m:m[0][0]+m[0][1:].lower() if m[0].isupper() else m[0],c)
names=list(T); lab=lambda g:'Trinity Initial' if g=='Initial' else 'Trinity Grade '+g[1:]
for i,(g,R) in enumerate(T.items()):
    k=g.lower(); long='Initial' if g=='Initial' else 'Grade '+g[1:]
    row=lambda r:'  { '+(f'"grp": "{r["grp"]}", ' if r['grp'] else '')+f'"c": {json.dumps(r["c"],ensure_ascii=False)}, "t": {json.dumps(r["t"],ensure_ascii=False)}, "nat": "{r["nat"]}", "era": "{r["era"]}", "focus": [] }}'
    grp=collections.Counter(r['grp'] for r in R)
    d=f'// Trinity College London Piano — {long}\n// Piano repertoire list from 2023, August 2026 update | {len(R)} pieces'+(f' (Group A: {grp["A"]} | Group B: {grp["B"]})' if grp['A'] else ' (one open list)')
    d+=f'\n// Source: trinitycollege.com/resource?id=10125, read 23 Dec 2026. Built by _workspace/list-gaps-1223/trinity_grades.py: change trinity_grades.txt, not this file.\n// nat "" = not known. focus stays empty: nobody has read these scores yet.\n\nconst DATA_TRINITY_{g.upper()} = [\n'+',\n'.join(map(row,R))+'\n];\n'
    f=f'{repo}/Trinity/{g}/data_trinity_{k}.js'; old=open(f,encoding='utf-8').read()
    assert f'const DATA_TRINITY_{g.upper()} ' in old
    tail=old.split('];',1)[1].strip()
    if tail: print(g,'tail',tail[:200]); d+=tail+'\n'
    h=f'{repo}/Trinity/{g}/piano-repertoire_trinity_{k}.html'; t=open(h,encoding='utf-8').read()
    li=lambda r:f'<li><strong>{html.escape(r["c"],quote=False)}</strong> — {html.escape(r["t"],quote=False)} ({r["era"]}'+(f', {r["nat"]}' if r['nat'] else '')+')</li>'
    n=t.index('<noscript>',t.index('COMPOSER_LINKS')); e=t.index('</noscript>',n); ns=t[n:e]
    uls=list(re.finditer(r'<ul>\n(.*?)</ul>',ns,re.S)); gs=['A','B'] if grp['A'] else ['']
    assert len(uls)==len(gs),(g,len(uls))
    for u,x in reversed(list(zip(uls,gs))):
        body=''.join(li(r)+'\n' for r in sorted([r for r in R if r['grp']==x],key=lambda r:sk(r['c'])))
        ns=ns[:u.start(1)]+body+ns[u.end(1):]
    for x in 'AB': ns=ns.replace(f'<h2>List {x} — ',f'<h2>Group {x} — ')
    t=t[:n]+ns+t[e:]
    # the About paragraph
    ec=collections.Counter(r['era'] for r in R); cc=collections.Counter(r['c'] for r in R); nc=collections.Counter(r['nat'] for r in R if r['nat'] and r['nat']!='International')
    top=[(c,x) for c,x in cc.most_common(3) if x>1]
    s='By period: '+', '.join(f'{x} {e}' for e,x in ec.most_common())+'. Composers with the most pieces: '+', '.join(f'{tc(c)} ({x})' for c,x in top)+f'. {len(cc)} composers in all, most often '+', '.join(f'{c} ({x})' for c,x in nc.most_common(3))+'.'
    prev=names[i-1] if i else names[1]; same=len({(r['c'],r['t']) for r in R}&{(r['c'],r['t']) for r in T[prev]})
    s+=f' None of these pieces appears on the {lab(prev)} list.' if not same else f' {same} of these pieces also appear on the {lab(prev)} list.'
    t,k1=re.subn(r'By period: .*?</p>',lambda m:html.escape(s,quote=False)+'</p>',t,count=1); assert k1==1 or 'By period' not in t
    # links, search fallback, empty nationality out of the menu
    a,b=t.split('const COMPOSER_LINKS = {',1); have=b.split('};',1)[0]
    add=''.join(f'  {json.dumps(c,ensure_ascii=False)}: "{links[c]}",\n' for c in cc if c in links and f'"{c}"' not in have)
    t=a+'const COMPOSER_LINKS = {\n'+add+b.lstrip('\n')
    t=t.replace("encodeURIComponent(p.c.split(',')[0])","encodeURIComponent(p.c.replace(/^([^,]+), ([^,]+?)(,| and |$).*/, '$2 $1')+' composer')")
    t=t.replace('new Set(DATA.map(p => p.nat))','new Set(DATA.map(p => p.nat).filter(Boolean))')
    nolink=[c for c in cc if c not in links and re.search(r', ([A-ZÉ]\.)',c)]
    print(g,len(R),dict(ec),'links added',add.count('\n'),'classic names without link',nolink)
    if W: open(f,'w',encoding='utf-8').write(d); open(h,'w',encoding='utf-8').write(t)
