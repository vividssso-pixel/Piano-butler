// the page and the open parts list of a chapter on a phone:  node list.js <page name>
const {open,chromium}=require('/home/claude/la/rig.js');
(async()=>{const b=await chromium.launch();for(const n of process.argv.slice(2)){const [c,p]=await open(b,'learn/'+n+'-player-preview.html',390,844,{mobile:true,dpr:2,wait:4000});
await p.screenshot({path:`shots/list-${n}-a.png`});const f=p.frames().find(f=>/index-preview/.test(f.url()));
console.log(n,await f.evaluate(()=>document.getElementById('scrbar').innerText.replace(/\n+/g,' | ')),JSON.stringify(p._errs));
await f.evaluate(()=>[...document.querySelectorAll('#scrbar button')].find(b=>/part/i.test(b.innerText)).click());await p.waitForTimeout(600);await p.screenshot({path:`shots/list-${n}-b.png`});await c.close();}await b.close()})()
