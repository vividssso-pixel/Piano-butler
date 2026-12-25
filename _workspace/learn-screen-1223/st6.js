// stills of a chapter at given moments: node st6.js <p6> <w> <h> "clip:sec clip:sec ..." <out prefix>
const {open,chromium}=require('/home/claude/la/rig.js');
(async()=>{const [,,NAME,W,H,LIST,OUT]=process.argv;const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
const [c,p]=await open(b,`learn/${NAME}-player-preview.html`,+W,+H,{mobile:+W<700,dpr:+W<700?2:1,wait:3500});const F=()=>p.frames().find(f=>/index-preview/.test(f.url()));
let n=0;for(const x of LIST.split(' ')){const [cl,t]=x.split(':').map(Number);await F().evaluate(([cl,t])=>{chain=true;play(cl-1);audio.currentTime=t-1.0;},[cl,t]);await p.waitForTimeout(1150);
 const s=await F().evaluate(()=>{const s=pbScr.state();audio.pause();return [s.playing+1,+audio.currentTime.toFixed(2),s.key,document.getElementById('sub').textContent.slice(0,70),document.querySelectorAll('#ov2 .mknote,#ov2 .mkblk,.mkpop .mknote').length]});await p.waitForTimeout(850);
 console.log(x,JSON.stringify(s));const bx=await p.locator('.scrbox').boundingBox();await p.screenshot({path:`${OUT}-${String(++n).padStart(2,'0')}.png`,clip:{x:bx.x,y:bx.y,width:bx.width,height:bx.width/2+(+W<700?100:90)}});}
console.log('errs',p._errs.slice(0,3));await b.close();})().catch(e=>{console.error('FAIL',e.message.slice(0,400));process.exit(1)});
