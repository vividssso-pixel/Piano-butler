const {open,chromium}=require('/home/claude/la/rig.js');const L='p1 p2 p3 p4 p5 p6 p7 p8 p9 p10 t5 t1 t2 t3 t4 t11 t12 b1 t6 t7 t8 t9 t10 b2 b3'.split(' ');
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
for(const [w,h] of [[390,844],[1280,800]]){const [c,p]=await open(b,'learn/index.html',w,h,{mobile:w<700,dpr:1,wait:1500});
 await p.click('a[href="p1.html"]');const seen=[];
 for(let i=0;i<30;i++){await p.waitForTimeout(3000);const pg=p.url().split('/').pop();
  const r=await p.evaluate(()=>({h1:document.querySelector('h1').innerText,play:!!document.querySelector('.scrbox iframe'),wait:document.documentElement.classList.contains('scr-wait'),side:document.documentElement.scrollWidth-innerWidth,nx:document.querySelector('.nx')&&document.querySelector('.nx').getAttribute('href')}));
  const f=p.frames().find(f=>/index-preview/.test(f.url()));const bar=await f.evaluate(()=>!!document.getElementById('scrbar'));
  seen.push(pg.replace('.html',''));if(!bar||r.wait||r.side>0)console.log('BAD',w,pg,r,bar);
  if(w<700||i%6==0)await p.screenshot({path:`/home/claude/la/shots/sw-${w}-${pg}.png`});
  if(!r.nx||seen.length>=25)break;await p.evaluate(()=>document.querySelector('.nx').scrollIntoView());await p.click('.nx');}
 console.log(w,seen.join(' ')===L.join(' ')?'order ok':'ORDER '+seen.join(' '),'errs',p._errs,'404',[...new Set(p._req.filter(x=>x[1]<0).map(x=>x[0]))]);await c.close();}
// old link, done tick
const [c,p]=await open(b,'learn/p7-player-preview.html',390,844,{mobile:true,dpr:1,wait:3000});console.log('old link ->',p.url());
const f=p.frames().find(f=>/index-preview/.test(f.url()));await f.evaluate(()=>{window.parent.postMessage({pb:'read-done'},'*')});await p.waitForTimeout(500);
console.log('done store',await p.evaluate(()=>localStorage.getItem('pb_learn_done_v1')));await p.goto('http://pb.test/learn/index.html');await p.waitForTimeout(1000);
console.log('tick',await p.evaluate(()=>[...document.querySelectorAll('.card .done')].map(x=>x.parentElement.dataset.k)));
await b.close()})()
