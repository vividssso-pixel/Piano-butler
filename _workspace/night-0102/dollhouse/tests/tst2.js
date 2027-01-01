const pw=require('playwright'),{mk}=require('./tst.js'),fs=require('fs');
(async()=>{const b=await pw.chromium.launch();let bad=0;const note=(ok,m)=>{if(!ok){bad++;console.log('FAIL',m)}};
 const arts={};
 for(const [tag,root] of [['old','/home/claude/w/base'],['new','/home/claude/w/t1']]){process.env.ROOT=root;
  for(const W of [390,1280]) for(const KO of [0,1]) for(const url of ['/drills.html?tool=sit-check&teacher=1','/drills.html?tool=finger-numbers&teacher=1','/drills.html?tool=hand-shape&teacher=1','/drills.html?drill=posture-hands&tab=drill&level=1','/drills.html?drill=posture-hands&tab=drill&level=2','/drills.html?drill=posture-hands&tab=drill&level=3','/drills.html?tool=arm-moves&teacher=1','/drills.html','/drills.html?tool=reference','/ear-training/','/ear-training/grade-4/']){
   const o=await mk(b,W);await o.p.goto('http://pb.test'+url+(KO?(url.includes('?')?'&':'?')+'lang=ko':''));await o.p.waitForTimeout(3500);
   const side=await o.p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
   if(tag==='new'){note(side<=0,`${W}${KO?'ko':''} ${url} sideways ${side}`);note(o.errs.length===0,`${W}${KO?'ko':''} ${url} errors ${o.errs.slice(0,2).join('|')}`);}
   if(url==='/drills.html?tool=arm-moves&teacher=1'&&W===390){arts[tag+KO]=await o.p.evaluate(()=>{const r={};for(const k of Object.keys(PB_ART)){try{r[k]=PB_ART[k]}catch(e){r[k]='ERR '+e.message}}return r;});}
   await o.ctx.close();}}
 for(const KO of [0,1]){const A=arts['old'+KO],B=arts['new'+KO];const ks=new Set([...Object.keys(A),...Object.keys(B)]);const diff=[...ks].filter(k=>A[k]!==B[k]);
  const norm=s=>(s||'').replace(/penh\d+|pbfc\d+|hp[a-z-]+\d+/g,'#');const diff2=[...ks].filter(k=>norm(A[k])!==norm(B[k]));
  console.log('lang',KO,'PB_ART keys',ks.size,'differ (ids normalised):',diff2.join(','));note(diff2.length===1&&diff2[0]==='ragdoll','only ragdoll differs');
  note(/#e4572e/.test(B.ragdoll)&&!/ERR/.test(B.ragdoll),'ragdoll still is new');
  fs.writeFileSync('/home/claude/w/shots/art-rag-'+KO+'.html','<body style=margin:0>'+B.ragdoll.replace('<svg ','<svg width=300 height=344 ')+A.ragdoll.replace('<svg ','<svg width=300 height=344 '));}
 console.log(bad?'FAILURES '+bad:'ALL OK');await b.close();})();
