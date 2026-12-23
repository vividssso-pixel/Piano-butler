"""Entry by entry: keys and numbers of each AMEB row against its own syllabus entry. ameb_strict.py <repo>"""
import re,sys,json,subprocess,unicodedata,collections
r=sys.argv[1]
JS='''const fs=require("fs");const t=fs.readFileSync(process.argv[1],"utf8");const m=/const (\\w+) *=/.exec(t);console.log(JSON.stringify(eval(t.replace(/const (\\w+) *=/,"var $1 =")+";"+m[1])))'''
load=lambda f:json.loads(subprocess.check_output(['node','-e',JS,f'{r}/{f}'],text=True))
def n(s):
    s=s.replace('♭','b').replace('♯','#').replace('E flat','Eb').replace('B flat','Bb').replace('A flat','Ab').replace('D flat','Db').replace('G flat','Gb').replace("'",'').replace('’','').replace('ß','ss')
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ł','l').replace('ø','o')) if not unicodedata.combining(c))
    for a,b in(('skryabin','scriabin'),('musorgsky','mussorgsky'),('schoenmehl','schonmehl'),('glier,','gliere,'),('book one','book 1'),('book two','book 2')): s=s.replace(a,b)
    return re.findall(r'[a-z0-9#]+',s)
def text(p): return subprocess.run(['pdftotext','-raw',f'{r}/AMEB Syllabus/{p}','-'],capture_output=True,text=True,errors='replace').stdout.split('\n')
def entries(L):
    E=[]
    for l in L:
        if re.match(r"^(?:Attrib\. )?[A-ZÀ-ÞŁŠŽČ][A-ZÀ-ÞŁŠŽČÜ’'\- ]{2,}[,.]? ?",l) and not re.match(r'^(LEVEL|GRADE|AMEB|LIST|PRELIM|CERT|SOLO)',l): E.append(l)
        elif E: E[-1]+=' '+l if len(E[-1])<330 else ''
    return [(set(n(e)),n(e)) for e in E]
T={'c':entries(text('Piano Syllabus 2026.pdf')),'l':entries(text('Piano for Leisure Syllabus 2026.pdf'))}
F=[('c',x) for x in ['Prelim/data_prelim.js','G1/data_g1.js','G2/data_g2.js','G3/data_g3.js','G4/data_g4.js','G5/data_g5_1.js','G6/data_g6_comp.js','G7/data_g7.js','G8/data_g8.js','CertP/data_certp.js','AMusA/data_amusa.js','LMusA/data_lmusa.js']]+[('l',f'{g}/data_{g.lower()}_leisure.js') for g in ['Prelim']+['G%d'%i for i in range(1,9)]]
key=lambda w:{(a if b in('major','minor') else None,b) for a,b in zip(w,w[1:]) if b in('major','minor') and re.fullmatch('[a-g][b#]?',a)}
for k,f in F:
    c=0
    for p in load(f):
        s=n(p['c'].split(',')[0]); tw=n(p['t']); c_=[e for e in T[k] if s and s[0] in e[1][:4]]
        if not c_: print(f,'NO ENTRY',p['c'],p['t'][:60]); continue
        num=[x for x in tw if re.search(r'\d',x)]
        def sc(e): return sum(x in e[0] for x in num)*2+sum(x in e[0] for x in tw)-len(num)*0-0.01*len(e[1])
        e=max(c_,key=sc); kk=key(tw); ek=key(e[1])
        # keys: same letter, 'major' often left out in the syllabus
        badk=[x for x in kk if x not in ek and not(ek==set() and x[0] in e[0])]
        badn=[x for x in num if x not in e[0] and x+'th' not in e[0]]
        if badk or badn: c+=1; print(f,p.get('l'),p['c'],'|',p['t'][:95],'|',badk,badn,'|| PDF:',' '.join(e[1])[:130])
    print('==',f,c)
