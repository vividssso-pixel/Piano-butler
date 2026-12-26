const pw=require('playwright');const {mk}=require('../lad.js');const sl=ms=>new Promise(r=>setTimeout(r,ms));(async()=>{const b=await pw.chromium.launch();const {p,errs}=await mk(b,390);await p.goto('http://pb.test/ear-training/');await sl(2500);
const r=await p.evaluate(()=>{const DAY=864e5,t0=new Date();t0.setHours(17,0,0,0);const out=[];
 const run=(name,{weak,days,skipEvery,exam,ear,full=true,skill=0.86})=>{localStorage.removeItem(REC_KEY);let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};const put=(q,at,score)=>{const all=loadRecords(),k=recordKey(q.d,q.n,'lesson'),e=all[k];all[k]={plays:1,best:Math.max(e?e.best:0,score),lastAt:at,history:[...((e&&e.history)||[]),{at,score}].slice(-20)};localStorage.setItem(REC_KEY,JSON.stringify(all))};
  const why={},per={},problems=[];let rounds=0,log=[];const lastPass={};
  for(let d=0;d<days;d++){if(skipEvery&&d%skipEvery===skipEvery-1)continue;const now=+t0+d*DAY;const line=[];for(let k=0;k<3;k++){const at=now+k*2e5;const done=earDoneToday(at);const c=earPick({full,ear,exam,used:done,now:at});if(!c){problems.push('none d'+d);break}
   if(done.some(u=>earKey(u.q)===earKey(c.q)))problems.push('twice '+earKey(c.q)+' d'+d);if(!full&&c.j>0)problems.push('locked');
   why[c.why]=(why[c.why]||0)+1;per[c.x.id]=(per[c.x.id]||0)+1;rounds++;const h=earHist(c.q).length;const pr=(weak[c.x.id]!=null?weak[c.x.id]:skill)+Math.min(0.12,h*0.04)-c.j*0.015;let n=0;for(let i=0;i<5;i++)if(rnd()<pr)n++;put(c.q,at,n*2);line.push(c.x.id+(c.j+1)+':'+c.why+'='+n)}
   if(d<8)log.push('  d'+(d+1)+' '+line.join('  '))}
  const pass=EAR_SKILLS.map(x=>{const st=earSteps(x);return x.id+' '+st.filter(q=>earBest(q.d,q.n)>=8).length+'/'+st.length}).join(', ');
  out.push('== '+name+' rounds '+rounds+' '+JSON.stringify(why)+'\n'+log.join('\n')+'\n  per skill '+JSON.stringify(per)+'\n  passed: '+pass+'\n  problems: '+([...new Set(problems)].slice(0,5).join('; ')||'none'))};
 const E={at:+t0,start:{beat:2,rhythm:2,updown:2,home:2,sing:2,interval:2,parts:0,chords:0,cadence:2}};
 run('weak in chords, ear check done',{weak:{chords:0.55,parts:0.7},days:60,ear:E});
 run('beginner, no check, every 3rd day off',{weak:{},days:60,skipEvery:3,ear:null});
 run('Grade 3 exam',{weak:{},days:30,ear:E,exam:'Grade 3'});
 run('visitor',{weak:{},days:14,ear:null,full:false});localStorage.removeItem(REC_KEY);return out.join('\n')});
console.log(r,errs.join());await b.close()})()
