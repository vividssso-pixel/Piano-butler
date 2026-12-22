# syllabus -> data: every "SURNAME, I. title" entry in the grade's section, is it in the data file? and data -> syllabus
import re,subprocess,unicodedata,json,os
H=os.path.expanduser('~'); n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.replace('ß','ss').replace('ø','o').replace('ł','l')).lower())
js='''const fs=require("fs");const f=process.argv[1];const t=fs.readFileSync(f,"utf8");const m=/const (\\w+) *=/.exec(t);const v=eval(t.replace(/const (\\w+) *=/,"var $1 =")+";"+m[1]);console.log(JSON.stringify(v))'''
load=lambda f:json.loads(subprocess.check_output(['node','-e',js,f],text=True))
def pages(pdf,a,b): return subprocess.run(['pdftotext','-f',str(a),'-l',str(b),pdf,'-'],capture_output=True,text=True).stdout
S='AMEB Syllabus/Piano Syllabus 2026.pdf';L='AMEB Syllabus/Piano for Leisure Syllabus 2026.pdf'
def split(txt,kind):
    # cut into grade sections at a line that is exactly the heading
    pat=r'^(PRELIMINARY|GRADE [1-8])(?: \(SOLO\)| \(COLLABORATIVE\))?\s*$'
    out={};cur=None
    for l in txt.split('\n'):
        m=re.match(pat,l.strip())
        if m:
            cur=l.strip().replace(' (SOLO)',''); continue
        if re.match(r'^CERTIFICATE OF PERFORMANCE',l.strip()): cur=None
        if cur: out.setdefault(cur,[]).append(l.strip())
    return out
ent=re.compile(r"^(?:Attrib\. |TRAD|ANON|[A-ZÀ-ÞŁŠŽČ][A-Za-zÀ-žŁ'’\- ]*[A-ZÀ-ÞŁŠŽ]{1,}[,.])")
def entries(ls):
    out=[]
    for l in ls:
        if ent.match(l) and not re.match(r'^(AMEB|LEVEL|GRADE|LIST)',l) and re.match(r"^[^a-z]{3,}",l): out.append(l)
        elif out: out[-1]+=' '+l
    return out
for kind,pdf,files in (('COMP',S,{'PRELIMINARY':'Prelim/data_prelim.js',**{f'GRADE {g}':f'G{g}/data_g{g}.js' for g in range(1,9)},'GRADE 5':'G5/data_g5_1.js','GRADE 6':'G6/data_g6_comp.js'}),
                       ('LEIS',L,{'PRELIMINARY':'Prelim/data_prelim_leisure.js',**{f'GRADE {g}':f'G{g}/data_g{g}_leisure.js' for g in range(1,9)}})):
    sec=split(pages(pdf,1,99),kind)
    for g,f in files.items():
        D=[p for p in load(f) if p['l']!='Collab']; body=n(' '.join(sec.get(g,[])))
        E=[e for e in entries(sec.get(g,[]))]
        used=[0]*len(D); miss=[]
        for e in E:
            ne=n(e); hit=None
            for i,p in enumerate(D):
                if used[i]: continue
                c=n(re.split(r'[ ,/(]',p['c'].replace('Attrib. ',''))[0]); t=n(re.split(r' \[| \(| from |,',p['t'])[0])[:14]
                if c[:5] in ne and t in ne: hit=i;break
            if hit is None: miss.append(e[:110])
            else: used[hit]=1
        un=[D[i]['l']+' '+D[i]['s']+' '+D[i]['c']+' | '+D[i]['t'] for i in range(len(D)) if not used[i]]
        print(f'## {kind} {g}: syllabus entries {len(E)}, data {len(D)}, not matched: syllabus {len(miss)}, data {len(un)}')
        for m in miss: print('   S:',m)
        for u in un: print('   D:',u)
