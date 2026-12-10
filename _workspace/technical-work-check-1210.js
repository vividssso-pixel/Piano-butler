const fs=require('fs');const path=process.argv[2], ocrdir=process.argv[3];
const src=fs.readFileSync(path,'utf8')+'\nmodule.exports=DATA_TECHNICAL_AMEB;';
const m={exports:{}};new Function('module',src)(m);const D=m.exports;
const pages={Prelim:'a-1',G1:'a-2',G2:'a-3',G3:'a-4',G4:'a-5',G5:'b-1',G6:'b-2',G7:'b-3',G8:'b-4'};
const range={Prelim:8,G1:11,G2:12,G3:13,G4:20,G5:18,G6:23,G7:22,G8:27};
const norm=s=>s.toLowerCase().replace(/♭/g,'b').replace(/♯/g,'#').replace(/[‘’'`"“”]/g,'').replace(/[–—-]/g,' ').replace(/[^a-z0-9#!]+/g,' ').replace(/\s+/g,' ').trim();
let tot=0,miss=[];
for(const g of Object.keys(D)){const t=norm(fs.readFileSync(`${ocrdir}/${pages[g]}.txt`,'utf8'));const d=D[g];let n=0;
 for(const e of d.exercises||[]){tot++; if(!t.includes(norm(e.purpose)))miss.push([g,'exercise '+e.code+' purpose',e.purpose]);
   for(const p of e.pieces){tot++; if(!t.includes(norm(p)))miss.push([g,'exercise '+e.code+' piece',p]);}}
 for(const s of d.sections){for(const it of s.items){n++;tot++; if(!t.includes(norm(it)))miss.push([g,s.title,it]);}}
 console.log(g,d.label,'items',n,'syllabus range',range[g],n===range[g]?'OK':'DIFF', 'exercises',(d.exercises||[]).length);}
console.log('rows compared',tot,'not found verbatim',miss.length);for(const x of miss)console.log(' -',x.join(' | '));
