#!/usr/bin/env python3
"""Build the HELD fun-pass sample of Learn S1: learn/s1-fun-preview.html.

Reads learn/s1-preview.html (head, header, the drill pop-up and the chapter's
own scripts) and writes a NEW file; learn/s1-preview.html and learn/s1.html are
never written. Every fact on the page is in _workspace/s1-fun/SOURCES.md.

Usage: python3 _workspace/s1-fun/make-s1-fun.py ROOT
"""
import sys, os

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
SRC = os.path.join(ROOT, 'learn/s1-preview.html')
OUT = os.path.join(ROOT, 'learn/s1-fun-preview.html')

s = open(SRC, encoding='utf-8').read()

def once(hay, old, new):
    n = hay.count(old)
    if n != 1:
        sys.exit('expected once, found %d: %r' % (n, old[:80]))
    return hay.replace(old, new)

# ---- head ----
s = once(s, '<!-- held preview of S1 as an open chapter',
         '<!-- HELD fun-pass sample of S1 (14 Dec 2026, Director\'s note; built by _workspace/s1-fun/make-s1-fun.py from learn/s1-preview.html, which is unchanged); learn/s1.html stays the locked card. Earlier note of the source page: held preview of S1 as an open chapter')

CSS = r'''<style>
.hook{position:relative;background:#26296b;color:#fff;border-radius:16px;padding:18px 20px 16px;margin:6px 0 20px}
.hook .tag{display:inline-block;background:#e4572e;color:#fff;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;border-radius:999px;padding:3px 10px;margin-bottom:8px}
.hook p{margin:0;font-size:17.5px;line-height:1.55}.hook p+p{margin-top:8px}
.hook b{color:#ffd8c9}.hook .q{font-family:PF;font-style:italic;font-size:20px;color:#fff;line-height:1.3}
.fig{margin:0 0 20px}.fig img{width:100%;height:auto;display:block;border-radius:14px;border:1px solid var(--line);background:#fff}
.fig figcaption{font-size:14px;color:var(--soft);margin-top:6px;line-height:1.45}
.h2{font-family:PF;font-size:24px;margin:30px 0 6px;line-height:1.25}
.dict{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:10px 0 18px;font-size:16px}
.dict div+div{margin-top:4px}.dict b{display:inline-block;min-width:92px}
.kb{position:relative;height:150px;margin:12px 0 8px;user-select:none;-webkit-user-select:none;touch-action:manipulation}
.kb .w{position:absolute;top:0;bottom:0;background:#fff;border:1.5px solid #26296b;border-radius:0 0 7px 7px;display:flex;align-items:flex-end;justify-content:center;padding-bottom:6px;font-size:12px;font-weight:700;color:#6d6f9c;cursor:pointer;box-sizing:border-box}
.kb .bk{position:absolute;top:0;height:60%;background:#26296b;border-radius:0 0 5px 5px;cursor:pointer;z-index:2;display:flex;align-items:flex-end;justify-content:center;padding-bottom:4px;font-size:10px;font-weight:700;color:#fff;box-sizing:border-box}
.kb .on{background:#e4572e!important;color:#fff!important;border-color:#e4572e}
.kb .mark{box-shadow:inset 0 -6px 0 #ffd8c9}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.btns button{font:700 15px Inter,system-ui,sans-serif;border:2px solid #26296b;background:#fff;color:#26296b;border-radius:999px;padding:10px 14px;cursor:pointer;min-height:44px}
.btns button.a{background:#e4572e;border-color:#e4572e;color:#fff}
.reveal{margin:10px 0 0}.reveal summary{cursor:pointer;font-weight:700;color:#e4572e;min-height:32px}
.reveal p{margin:6px 0 0}
.gtk{background:#fff;border:1px solid var(--line);border-left:4px solid #26296b;border-radius:0 12px 12px 0;padding:14px 16px;margin:16px 0}
.gtk .k{color:var(--coral);font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase}
.gtk p{margin:6px 0 0}.gtk .src{font-size:13px;color:var(--soft);margin-top:8px}
.ton{display:grid;gap:14px;margin:12px 0}
.tcard{background:#fff;border:1.5px solid #26296b;border-radius:14px;padding:14px 16px}
.tcard .claim{font-family:PF;font-size:20px;line-height:1.3;margin:2px 0 10px}
.tcard .ask{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--soft)}
.tcard .ans{display:none;margin-top:10px;border-top:1px dashed var(--line);padding-top:10px}
.tcard.done .ans{display:block}
.tcard .verdict{display:inline-block;font-weight:800;color:#fff;background:#26296b;border-radius:999px;padding:3px 12px;font-size:14px}
.tcard .you{font-size:14px;color:var(--soft);margin-left:8px}
.tcard .ans p{margin:8px 0 0;font-size:16px}
.tcard .src{font-size:13px;color:var(--soft);margin-top:8px;line-height:1.45}
.solved{font-family:PF;font-style:italic;color:var(--coral);font-size:19px;margin:6px 0 0}
@media(max-width:520px){.hook p{font-size:16.5px}.kb{height:130px}.kb .w{font-size:11px}.kb .bk{font-size:9px}.btns button{flex:1 1 100%}}
@media (prefers-reduced-motion: reduce){.tcard .ans{animation:none}}
</style>'''
s = once(s, '</head>', CSS + '</head>')

# ---- main ----
i = s.index('<main>'); j = s.index('</main>')
old_main = s[i:j]
# keep from the source: the title block, the dialogue, the Listen block, Check it, Print it, the notes
def cut(a, b):
    x = old_main.index(a); y = old_main.index(b, x)
    return old_main[x:y]
title_block = cut('<div class="hd">', '<div class="dlg">')
dialogue = cut('<div class="dlg">', '<h2 style')
listen = cut('<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Listen to the chapter', '<h2 id="chk"')
check = cut('<h2 id="chk"', '<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Print it')
print_tail = old_main[old_main.index('<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Print it'):]

HOOK = '''<div class="hook" id="hook"><span class="tag">A 15-second puzzle</span>
<p class="q">Which scale is hardest to play?</p>
<p>Lots of black keys? <b>Frédéric Chopin</b>, who wrote some of the hardest piano music ever, taught the opposite: <b>C major</b>, no black keys at all. His pupils started with <b>B major</b>, which has five.</p>
<p>Why? Read on.</p></div>'''

TOP = '''<figure class="fig"><img src="../books/pictures/S-major.webp" alt="A staircase of eight steps from C to C; the steps E to F and B to C are only half as high" width="1000" height="606"><figcaption>Every major scale is the same staircase: two of its steps are only half as high.</figcaption></figure>'''

STEPS = '''<h2 class="h2">The two short steps</h2>
<div class="dict"><div><b>Semitone</b> the very next key, black or white.</div><div><b>Tone</b> two semitones: skip one key.</div></div>
<figure class="fig"><img src="../books/pictures/P-semi.webp" alt="A keyboard: a tone skips one key; a semitone is the very next key" width="1000" height="516" loading="lazy"><figcaption>In C major the short steps are E to F and B to C: no black key between them.</figcaption></figure>'''

TRY1 = '''<div class="try" id="try1"><b>Try it · at the keys</b>
<p style="margin:6px 0 0">Play on your piano, or tap the keys here. First C to C, white keys only. Then start on G and stay on white keys: <b>one note sounds wrong</b>. Which one?</p>
<div class="kb" id="kb" aria-label="Keyboard, C to G; tap a key to hear it"></div>
<div class="btns"><button type="button" class="a" data-play="c">▶ C to C</button><button type="button" data-play="gw">▶ G to G, white keys only</button><button type="button" data-play="gs">▶ G to G with F♯</button></div>
<details class="reveal" id="rv1"><summary>Which note sounded wrong?</summary><p><b>F.</b> E up to F is a short step where the scale wants a long one, and F up to G is long where it wants the short one, at the very top. Move F one key right, to <b>F♯</b>, and both steps come right. That is why G major has one sharp.</p></details></div>
<figure class="fig"><img src="../books/pictures/S-keysig.webp" alt="A treble staff with an F sharp at the start: every F is F sharp, the whole piece long" width="1000" height="516" loading="lazy"><figcaption>Written once at the start of every line, that F♯ is the key signature of G major.</figcaption></figure>'''

TRY2 = '''<div class="try" id="try2"><b>Try it · any key</b>
<p style="margin:6px 0 10px">Pick a starting note and watch which keys the staircase needs. D major? A major? F major? Count the black keys.</p>
<div class="btns"><button type="button" class="a" id="sfo">Open the Scale finder</button></div></div>'''

GTK = '''<div class="gtk" id="chopin"><div class="k">Good to know · Chopin's answer</div>
<p>Put your right hand on <b>E, F♯, G♯, A♯, B</b>: thumb on E, little finger on B. Your three long fingers rest on the three black keys, your short thumb and little finger on white keys. Chopin chose this as the best resting place for the hand, and B major keeps it. That is why his pupils began there.</p>
<p>Now put the same hand on C, D, E, F, G. Everything is flat and nothing guides your fingers, yet every note must sound just as even. C major is easy to read but hard to play well. That is why Chopin left it until <b>last</b>.</p>
<p class="solved">Puzzle solved.</p>
<p class="src">From Chopin's own unfinished notes for a piano method (written about 1838-1845) and his pupil Karol Mikuli's account (1879).</p></div>'''

TON = '''<h2 class="h2" id="ton">True or not?</h2>
<p style="margin:0 0 4px;color:var(--soft);font-size:15px">Two famous claims about music and growing things. Make your guess, then see what the evidence says.</p>
<div class="ton">
<div class="tcard" data-k="mozart"><div class="ask">The claim</div><p class="claim">“Listening to Mozart makes you smarter.”</p>
<div class="btns"><button type="button" data-g="true">True</button><button type="button" data-g="not">Not true</button></div>
<div class="ans"><span class="verdict">Not true</span><span class="you"></span>
<p>In 1993 three scientists in California (Rauscher, Shaw and Ky) wrote in the journal <i>Nature</i> about a small test: 36 college students listened to ten minutes of Mozart's Sonata for Two Pianos in D, K. 448, then did puzzles where you imagine folding and cutting paper. Their scores went up a little, and the boost was gone within about 10 to 15 minutes.</p>
<p>Then the newspapers got hold of it. They turned it into “Mozart makes you smarter”, and CDs for babies followed. The scientists themselves said they had made no such claim. Others tried again and again: a 2010 study that put together 39 of those tests with more than 3,000 people found no special Mozart effect.</p>
<p><b>So:</b> listen to Mozart because it is wonderful, not for points.</p>
<p class="src">Rauscher, Shaw and Ky, <i>Nature</i> 365, 611 (1993); Chabris, and Rauscher's reply, <i>Nature</i> 400, 826-828 (1999); Pietschnig, Voracek and Formann, <i>Intelligence</i> 38, 314-323 (2010).</p></div></div>
<div class="tcard" data-k="plants"><div class="ask">The claim</div><p class="claim">“Plants grow better when you say kind things, and wilt when you insult them.”</p>
<div class="btns"><button type="button" data-g="true">True</button><button type="button" data-g="not">Not true</button></div>
<div class="ans"><span class="verdict">No good evidence</span><span class="you"></span>
<p>In 2018 IKEA put two plants in a school in Dubai for Anti-Bullying Day. For 30 days one heard recorded compliments, the other recorded insults, and the insulted one drooped. It made a good point about bullying, but it was an advertising campaign, not a scientific test: with one plant each, a plant can droop for many reasons. Plants have no ears and do not understand words.</p>
<p><b>The true part is stranger.</b> In 2014 two scientists in Missouri (Appel and Cocroft) played small plants a recording of the shaking a caterpillar's chewing makes in a leaf. Later, when real caterpillars arrived, those plants fought back with more bitter defence chemicals than plants that had heard nothing. Plants played a gentle wind's shaking did not. So a plant can sense some vibrations, just not your opinion of it.</p>
<p><b>So:</b> the plant doesn't mind your words, but your classmates do.</p>
<p class="src">IKEA UAE and GEMS Wellington Academy, May 2018 (Gulf News; Global News; the campaign by Ogilvy Dubai); Appel and Cocroft, <i>Oecologia</i> 175, 1257-1266 (2014).</p></div></div>
</div>'''

new_main = ('<main>' + title_block + HOOK + TOP + dialogue + listen + STEPS + TRY1 + TRY2 + GTK + TON + check + print_tail)
s = s[:i] + new_main + s[j:]

# ---- events: every event of this held page carries held:true and page:'s1-fun' ----
s = once(s, "function pbEv(n,p){try{gtag('event',n,p||{})}catch(e){}}",
         "function pbEv(n,p){p=p||{};try{if(/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||''))p.held=true;p.page='s1-fun';gtag('event',n,p)}catch(e){}}")

JS = r'''<script>
(function(){
/* the little keyboard: C4 to G5, the site's piano samples (audio/piano), nothing fetched before a press */
var kb=document.getElementById('kb');if(!kb)return;
var WH=['C','D','E','F','G','A','B'],WM=[0,2,4,5,7,9,11];
var whites=[],keys={};
for(var o=4;o<=5;o++)for(var i=0;i<7;i++){if(o==5&&i>4)break;whites.push({n:WH[i],m:12*(o+1)+WM[i]});}
var W=100/whites.length;
whites.forEach(function(k,ix){var d=document.createElement('div');d.className='w';d.style.left=(ix*W)+'%';d.style.width=W+'%';d.textContent=k.n;d.dataset.m=k.m;kb.appendChild(d);keys[k.m]=d;});
var BL={0:'C♯',2:'D♯',5:'F♯',7:'G♯',9:'A♯'};
whites.forEach(function(k,ix){var pc=k.m%12;if(BL[pc]!==undefined&&ix<whites.length-1){var d=document.createElement('div');d.className='bk';d.style.left=((ix+1)*W-W*0.32)+'%';d.style.width=(W*0.64)+'%';d.textContent=BL[pc];d.dataset.m=k.m+1;kb.appendChild(d);keys[k.m+1]=d;}});
var ac=null,buf={},out=null;
function ctx(){if(!ac){var C=window.AudioContext||window.webkitAudioContext;ac=new C();out=ac.createDynamicsCompressor();out.threshold.value=-6;out.ratio.value=12;out.connect(ac.destination);}if(ac.state==='suspended')ac.resume();return ac;}
var NM={0:'C',3:'Ds',6:'Fs',9:'A'};
function sample(m){var best=null;for(var x=m-2;x<=m+2;x++){if(NM[x%12]!==undefined&&(best===null||Math.abs(x-m)<Math.abs(best-m)))best=x;}return best;}
function load(sm){var name=NM[sm%12]+(Math.floor(sm/12)-1);if(!buf[name])buf[name]=fetch('../audio/piano/'+name+'.mp3').then(function(r){return r.arrayBuffer()}).then(function(a){return new Promise(function(ok,no){ctx().decodeAudioData(a,ok,no)})});return buf[name];}
function play(m,when,dur){var sm=sample(m);return load(sm).then(function(b){var c=ctx(),s=c.createBufferSource(),g=c.createGain();s.buffer=b;s.playbackRate.value=Math.pow(2,(m-sm)/12);s.connect(g);g.connect(out);var t=Math.max(c.currentTime+0.02,when||0);g.gain.setValueAtTime(0.9,t);g.gain.setTargetAtTime(0,t+(dur||0.9),0.12);s.start(t);s.stop(t+(dur||0.9)+0.8);});}
function lit(m,on){var k=keys[m];if(k)k.classList.toggle('on',on);}
Object.keys(keys).forEach(function(m){keys[m].addEventListener('pointerdown',function(e){e.preventDefault();stop();ctx();play(+m).catch(function(){});lit(+m,true);setTimeout(function(){lit(+m,false)},300);});});
var SC={c:[60,62,64,65,67,69,71,72],gw:[67,69,71,72,74,76,77,79],gs:[67,69,71,72,74,76,78,79]};
var timers=[],playing=null;
function stop(){timers.forEach(clearTimeout);timers=[];Object.keys(keys).forEach(function(m){keys[m].classList.remove('on','mark')});if(playing){playing.textContent=playing.dataset.lbl;playing=null;}}
document.querySelectorAll('#try1 [data-play]').forEach(function(b){b.dataset.lbl=b.textContent;b.addEventListener('click',function(){
 var was=playing===b;stop();if(was)return;var seq=SC[b.dataset.play];var c=ctx();playing=b;b.textContent='■ Stop';
 pbEv('try_play',{chapter:'S1',scale:b.dataset.play});
 Promise.all(seq.map(function(m){return load(sample(m))})).then(function(){if(playing!==b)return;var t0=c.currentTime+0.1,step=0.55;
  seq.forEach(function(m,i){play(m,t0+i*step,0.5);timers.push(setTimeout(function(){Object.keys(keys).forEach(function(x){keys[x].classList.remove('on')});lit(m,true);if(b.dataset.play==='gw'&&m===77)keys[m].classList.add('mark');},(0.1+i*step)*1000));});
  timers.push(setTimeout(function(){var mk=b.dataset.play==='gw';stop();if(mk)keys[77].classList.add('mark');},(0.1+seq.length*step+0.3)*1000));
 }).catch(function(){stop();});
});});
var rv=document.getElementById('rv1');if(rv)rv.addEventListener('toggle',function(){if(rv.open)pbEv('try_reveal',{chapter:'S1'})});
var sf=document.getElementById('sfo');if(sf)sf.addEventListener('click',function(){pbEv('try_scale_finder',{chapter:'S1'});window.pbDrill('../drills.html?tool=scale-finder&site=1&key=D&from=learn',{title:'Scale finder'});});
document.querySelectorAll('.tcard').forEach(function(c){c.querySelectorAll('[data-g]').forEach(function(b){b.addEventListener('click',function(){
 var g=b.dataset.g;c.classList.add('done');c.querySelector('.you').textContent='You said: '+(g==='true'?'True':'Not true');
 c.querySelectorAll('[data-g]').forEach(function(x){x.disabled=true;x.classList.toggle('a',x===b)});
 pbEv('true_or_not',{chapter:'S1',item:c.dataset.k,guess:g});});});});
})();
</script>'''
s = once(s, '</body>', JS + '</body>')

open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s))
