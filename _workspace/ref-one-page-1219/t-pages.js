// node t-pages.js <site url> [shots dir]   every changed page at 390 and 1280: robots noindex, no page errors, no sideways scroll, pictures load,
// the PDF button opens the viewer and the viewer draws one page with no solid pink band; the two old addresses move on; the shelf.
const {chromium}=require('playwright');const fs=require('fs');const [B,S]=process.argv.slice(2);
const P=['staff-and-clefs','notes-rests-and-rhythm','music-signs-and-symbols','music-signs-dynamics-touch-pedals','ornaments-chart','key-signatures-chart','scale-patterns','intervals-chart','notes-of-every-scale','chords-chart','inversions-and-figured-bass','kinds-of-chords','italian-music-terms','italian-words-for-touch-and-mood','musical-form','musical-texture','kinds-of-pieces','periods-of-music','movements-and-styles','instruments-of-the-orchestra',
 'time-signatures-chart','related-keys-and-modes','cadences-and-non-chord-notes','chromatic-chords','scale-fingering-chart'];
const OPEN=['staff-and-clefs','notes-rests-and-rhythm','time-signatures-chart','scale-fingering-chart'];   // ALL_OPEN=1: after the shelf is opened
(async()=>{const b=await chromium.launch();let bad=0;const say=(ok,m)=>{if(!ok){bad++;console.log('BAD',m)}};
const pg=async w=>{const c=await b.newContext({viewport:{width:w,height:w<500?844:900},isMobile:w<500,hasTouch:w<500});const p=await c.newPage();p.er=[];p.on('pageerror',e=>p.er.push(e.message));await p.route(/googletagmanager|fonts\.g/,r=>r.abort());return p};
for(const w of [390,1280]){const p=await pg(w);
 for(const n of P){p.er.length=0;await p.goto(B+'/printables/'+n+'.html');
  const r=await p.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));
   return {rob:(document.querySelector('meta[name=robots]')||{content:''}).content,side:document.documentElement.scrollWidth-innerWidth,broken:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src),
   links:[...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>h.includes('/printables/')),h1:document.querySelector('h1').textContent}});
  say((/noindex/.test(r.rob)!=(OPEN.includes(n)||process.env.ALL_OPEN=='1'))&&r.side<=0&&!r.broken.length&&!p.er.length,n+' '+w+' '+JSON.stringify([r.rob,r.side,r.broken,p.er]));
  if(w==390)for(const l of new Set(r.links)){const q=await p.request.get(l);say(q.ok(),n+' dead link '+l)}
  if(S&&['notes-rests-and-rhythm','ornaments-chart','music-signs-and-symbols'].includes(n)){await p.screenshot({path:`${S}/${n}-${w}.png`,fullPage:true})}
  if(P.indexOf(n)<24){await p.click('a.btn');await p.waitForFunction(()=>document.querySelector('.slide canvas'),null,{timeout:20000}).catch(()=>say(0,n+' viewer empty'));await p.waitForTimeout(500);
   const v=await p.evaluate(()=>{const c=document.querySelector('.slide canvas');if(!c)return null;const g=c.getContext('2d'),u=c.height/842;let best=0,ink=0;for(const q of [.08,.12,.5,.88]){let r=0;const d=g.getImageData(Math.round(c.width*q),0,1,c.height).data;for(let y=0;y<c.height;y++){const k=y*4;if(d[k]<120)ink++;if(y<c.height*.25&&d[k]>200&&d[k+1]<215&&d[k+2]<225&&d[k]-d[k+1]>25){r++;best=Math.max(best,r)}else r=0}}
     return {slides:document.querySelectorAll('.slide').length,band:best/u,ink}});
   say(v&&v.slides==1&&v.band<20&&v.ink>5&&!p.er.length,n+' viewer '+w+JSON.stringify(v)+p.er)}}
 for(const [a,t] of [['staff-clefs-and-note-values','staff-and-clefs'],['rhythm-terms','notes-rests-and-rhythm'],['scales-and-intervals-chart','scale-patterns'],['form-and-texture','musical-form'],['composers-by-period','periods-of-music'],['instrument-ranges','instruments-of-the-orchestra'],['cadences-and-melody','cadences-and-non-chord-notes'],['non-chord-notes','cadences-and-non-chord-notes'],['chromatic-chords-and-transposition','chromatic-chords']]){await p.goto(B+'/printables/'+a+'.html');await p.waitForURL('**/'+t+'.html',{timeout:5000}).catch(()=>say(0,a+' does not move'))}
 for(const q of ['','?preview=1']){p.er.length=0;await p.goto(B+'/printables.html'+q);await p.waitForTimeout(400);const r=await p.evaluate(async()=>{const v=[...document.querySelectorAll('a.sh')].filter(a=>a.offsetParent);v.forEach(a=>a.querySelector('img').loading='eager');await Promise.all(v.map(a=>a.querySelector('img').decode().catch(()=>0)));return {n:v.length,side:document.documentElement.scrollWidth-innerWidth,broken:v.filter(a=>!a.querySelector('img').naturalWidth).length,gone:[...document.querySelectorAll('a[href]')].filter(a=>/piano-technique|aural-skills|words-about-music|composers-by|instrument-ranges|cadences-and-melody|\/non-chord-notes|and-transposition/.test(a.href)).length,two:v.filter(a=>/Two pages|Three pages/.test(a.textContent)).map(a=>a.textContent.trim().slice(0,40))}});
  console.log('shelf'+q,w,JSON.stringify(r));say(r.side<=0&&!r.broken&&!p.er.length&&!r.two.length&&!r.gone,'shelf '+p.er)}
}
console.log(bad?bad+' BAD':'ALL OK');await b.close();process.exit(bad?1:0)})();
