const {open,chromium}=require('/home/claude/la/rig.js');const zlib=require('zlib'),fs=require('fs');
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 for(const pg of ['learn/p1.html','learn/p1-player-preview.html']){
  const [ctx,p]=await open(b,pg,390,844,{mobile:true,dpr:2,wait:6000});
  let raw=0,gz=0;const big=[];for(const [u,n] of p._req){raw+=n;let g=n;if(/\.(html|js|css|json|svg)$/.test(u)){try{g=zlib.gzipSync(fs.readFileSync('/home/claude/la/site'+decodeURIComponent(u))).length}catch(e){}}gz+=g;if(g>60000)big.push(u.split('/').pop()+':'+Math.round(g/1024)+'K');}
  console.log(pg,'requests',p._req.length,'raw',Math.round(raw/1024)+'K','gz-est',Math.round(gz/1024)+'K','big',big.join(' '),'errs',p._errs.length);
  await ctx.close();}
 // parts list: a part plays on into the next; the bar is full after the end
 const [ctx,p]=await open(b,'learn/p1-player-preview.html',390,844,{mobile:true,dpr:2,wait:3000});
 await p.frameLocator('#rl').locator('#sbParts').click();await p.frameLocator('#rl').locator('.clip').nth(5).click();await p.waitForTimeout(700);
 const fr=p.frames().find(f=>/index-preview/.test(f.url()));
 await fr.evaluate(()=>{audio.currentTime=audio.duration-0.6});await p.waitForTimeout(2500);
 console.log('PART 6 -> ',JSON.stringify(await fr.evaluate(()=>pbScr.state())));
 await fr.evaluate(()=>{audio.currentTime=audio.duration-0.6});await p.waitForTimeout(2500);
 console.log('END',JSON.stringify(await fr.evaluate(()=>({st:pbScr.state(),done:[...document.querySelectorAll('#scrprog i')].map(i=>i.className).join(','),idle:document.documentElement.className,cap:document.getElementById('sub').textContent.slice(0,30)}))),'errs',JSON.stringify(p._errs));
 await b.close();
})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
