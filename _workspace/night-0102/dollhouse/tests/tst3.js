const pw=require('playwright'),{mk}=require('./tst.js'),fs=require('fs');
(async()=>{const b=await pw.chromium.launch();let bad=0;const note=(ok,m)=>{if(!ok){bad++;console.log('FAIL',m)}};
 process.env.ROOT='/home/claude/w/t1';
 fs.writeFileSync('/home/claude/w/t1/books/read/_t.html','<!doctype html><html><body><script src="pen.js"></script><script src="warm.js"></script><div id=o></div></body></html>');
 const o=await mk(b,390);await o.p.goto('http://pb.test/books/read/_t.html');await o.p.waitForTimeout(1500);
 const r=await o.p.evaluate(()=>{const W=window.WARM;const out={ids:Object.keys(W)};for(const id of out.ids){const f=W[id].f;out[id]=[f.length,f[0][1].length];}
   const rd=W.ragdoll.f;out.coral=/#e4572e/.test(rd[5][1]);out.frames=[0,15,30,45].map(i=>rd[i][1]);return out;});
 console.log(JSON.stringify({ids:r.ids,rag:r.ragdoll,coral:r.coral,wings:r.wings}));
 note(r.ids.length===6,'six');note(r.coral,'new rag doll');note(o.errs.length===0,'errors '+o.errs.join('|'));
 fs.writeFileSync('/home/claude/w/shots/rl-frames.html','<body style=margin:0>'+r.frames.map(s=>s.replace('<svg ','<svg width=220 height=252 ')).join(''));
 // the reader page itself
 const o2=await mk(b,390);await o2.p.goto('http://pb.test/books/read/index.html');await o2.p.waitForTimeout(4000);
 const cues=await o2.p.evaluate(()=>CH.flatMap(c=>(c.clips||[]).flatMap(k=>(k.l||[]).filter(l=>l.cue&&l.cue.anim==='warm-ragdoll').map(l=>l.text.slice(0,30)))));
 console.log('reader lines with warm-ragdoll:',cues);note(cues.length===2,'two cues');note(o2.errs.length===0,'reader errors '+o2.errs.slice(0,3).join('|'));
 const p=await b.newPage({viewport:{width:900,height:260}});await p.goto('file:///home/claude/w/shots/rl-frames.html');await p.screenshot({path:'/home/claude/w/shots/rl-frames.png'});
 console.log(bad?'FAILURES '+bad:'ALL OK');await b.close();})();
