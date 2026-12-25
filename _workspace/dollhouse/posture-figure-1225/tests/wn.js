const fs=require('fs'),vm=require('vm');const c={window:{},document:{},console,setTimeout};c.window=c;vm.createContext(c);
const D=process.argv[2];for(const f of ['pen.js','warm.js'])vm.runInContext(fs.readFileSync(D+'/'+f,'utf8'),c);
for(const k in c.WARM){let n=0;const u=new Set();for(const fr of c.WARM[k].f){u.add(fr[1]);if(/NaN|undefined/.test(fr[1]))n++}console.log(k,c.WARM[k].f.length,'distinct',u.size,'bad',n)}
