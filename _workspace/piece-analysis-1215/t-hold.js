// The pause sign is held (16 Dec): piece 12 sits on the rest of bar 52 for about 1.7 s; piece 14's picture scrolls on a phone.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});let bad=0;
const p=await b.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true});await p.route(/googletagmanager/,r=>r.abort());
await p.goto('http://localhost:8765/analysis/mozart-rondo-sonata-c-major-k545.html',{waitUntil:'load'});await p.waitForTimeout(500);
const lab=await p.textContent('#p12 .play');console.log('p12 label',lab);
await p.click('#p12 .play');const t0=Date.now();let inRest=[],last=null;
while(Date.now()-t0<9000){const s=await p.evaluate(()=>{const l=[...document.querySelectorAll('#p12 .ex')].findIndex(x=>x.querySelector('.lt').style.display==='block');return {l,pr:document.querySelector('#p12 .play').getAttribute('aria-pressed')}});
 if(s.pr!=='true')break;last=s;inRest.push([Date.now()-t0,s.l]);await p.waitForTimeout(50)}
const n=inRest.length,lastTile=inRest[n-1][1],onLast=inRest.filter(x=>x[1]===lastTile);console.log('samples',n,'last tile',lastTile,'time on it',(onLast[onLast.length-1][0]-onLast[0][0])/1000,'s; total',inRest[n-1][0]/1000);
await p.click('#p14 .play');await p.waitForTimeout(9000);const sc=await p.evaluate(()=>{const w=document.querySelector('#p14 .rollw');return [w.scrollWidth,w.clientWidth,w.scrollLeft]});console.log('p14 roll',sc);if(!(sc[0]>sc[1]&&sc[2]>0)){console.log('FAIL roll scroll');bad++}
console.log(bad?'FAIL':'done');await b.close()})();
