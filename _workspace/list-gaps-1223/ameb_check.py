"""Every opus / number / catalogue number and every word of each AMEB row against the syllabus PDFs' text. ameb_check.py <repo>  (needs pdftotext)"""
import re,sys,os,json,subprocess,unicodedata,collections
r=sys.argv[1]
JS='''const fs=require("fs");const t=fs.readFileSync(process.argv[1],"utf8");const m=/const (\\w+) *=/.exec(t);console.log(JSON.stringify(eval(t.replace(/const (\\w+) *=/,"var $1 =")+";"+m[1])))'''
load=lambda f:json.loads(subprocess.check_output(['node','-e',JS,f'{r}/{f}'],text=True))
n=lambda s:re.findall(r'[a-z0-9]+',''.join(c for c in unicodedata.normalize('NFD',s.replace('ß','ss').lower().replace('ł','l').replace('ø','o').replace('♭','b').replace('♯',' sharp ').replace('#',' sharp ').replace('scriabin','skryabin').replace('mussorgsky','musorgsky').replace('sch\u00f6nmehl','sch\u00f6nmehl').replace('(wtc','(')) if not unicodedata.combining(c)).replace("'",'').replace('’','').replace('‘',''))
def text(p): return subprocess.run(['pdftotext','-raw',f'{r}/AMEB Syllabus/{p}','-'],capture_output=True,text=True,errors='replace').stdout
T={'c':n(text('Piano Syllabus 2026.pdf')),'l':n(text('Piano for Leisure Syllabus 2026.pdf'))}
IX={k:collections.defaultdict(list) for k in T}
for k in T:
    for i,w in enumerate(T[k]): IX[k][w].append(i)
F=[('c',f'{g}') for g in ['Prelim/data_prelim.js','G1/data_g1.js','G2/data_g2.js','G3/data_g3.js','G4/data_g4.js','G5/data_g5_1.js','G6/data_g6_comp.js','G7/data_g7.js','G8/data_g8.js','CertP/data_certp.js','AMusA/data_amusa.js','LMusA/data_lmusa.js']]+[('l',f'{g}/data_{g.lower()}_leisure.js') for g in ['Prelim']+['G%d'%i for i in range(1,9)]]
stop={'the','from','in','and','of','major','minor','a','no','op','nos','for','arr','bk','book','vol','movt','mvt','piano'}
for k,f in F:
    bad=0; D=load(f)
    for p in D:
        s=n(p['c'].split(',')[0])[:1] or ['']; tw=n(p['t']); best=None
        for i in IX[k].get(s[0],[]):
            w=T[k][i:i+len(tw)*2+14]; W=set(w); kx=[a+' '+b for a,b in zip(tw,tw[1:]) if b in('major','minor') ]; wk={a+' '+b for a,b in zip(w,w[1:])}; miss=[x for x in kx if x not in wk]+[x for x in tw if x not in W and x not in stop]
            if best is None or len(miss)<len(best): best=miss
        if best is None: print(f,'NO COMPOSER',p['c'],'|',p['t'][:80]); bad+=1
        elif best: print(f,p.get('l'),p['c'],'|',p['t'][:110],'|',best); bad+=1
    print('==',f,len(D),'flagged',bad)
