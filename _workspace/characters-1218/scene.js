(function(){'use strict';
var N='#26296b',C='#e4572e',CREAM='#f8e3b8',PALE='#fbd9cd',S='#6d6f9c',G='#b9bad3',RM=false;try{RM=matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){}
var L=%LINES%,DUR=%DUR%,BACH='%BACH%';
var WHO={B:'The Butler',P:'Clara',J:'Mr Bach',piano:'The piano',knock:'Knock, knock'};
var au=document.getElementById('au'),sv=document.getElementById('sv'),go=document.getElementById('go'),tm=document.getElementById('tm'),who=document.getElementById('who'),cx=document.getElementById('ctx'),li=[].slice.call(document.querySelectorAll('#sc li')),started=false,last=-1;
function ez(x){return x<=0?0:x>=1?1:1-Math.pow(1-x,3)}
function tw(t,a,d){return RM?(t>=a?1:0):ez((t-a)/(d||.35))}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function tx(x,y,s,o){o=o||{};return o.op===0?'':'<text x="'+x+'" y="'+y+'" text-anchor="'+(o.an||'middle')+'" font-family="'+(o.pf?'PF,Georgia,serif':'Inter,system-ui,sans-serif')+'"'+(o.it?' font-style="italic"':'')+' font-weight="'+(o.w||700)+'" font-size="'+(o.s||30)+'" fill="'+(o.f||N)+'" opacity="'+(o.op==null?1:o.op).toFixed(3)+'">'+esc(s)+'</text>'}
function rc(x,y,w,h,f,o){return '<rect x="'+x.toFixed(1)+'" y="'+y.toFixed(1)+'" width="'+Math.max(0,w).toFixed(1)+'" height="'+h+'" '+(o||'rx="9"')+' fill="'+f+'"/>'}
function bach(x,y,k,op){return '<g transform="translate('+x+' '+y+') scale('+k+')" opacity="'+op+'">'+BACH+'</g>'}
var WH=[0,2,4,5,7,9,11];
function wi(p){return (Math.floor(p/12)-4)*7+WH.indexOf(p%12)}            // white key number from C3
// the keyboard C3 to E5; lit = {midi: colour}
function kb(y,h,lit){var w=52,x0=58,o='',i;for(i=0;i<17;i++){var p=48+12*Math.floor(i/7)+WH[i%7];o+='<rect x="'+(x0+i*w)+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+(lit[p]||'#fff')+'" stroke="'+N+'" stroke-width="2"/>'}
 for(i=0;i<16;i++)if([0,1,3,4,5].indexOf(i%7)>=0)o+='<rect x="'+(x0+(i+1)*w-15)+'" y="'+y+'" width="30" height="'+(h*.6)+'" fill="'+N+'"/>';
 o+=tx(x0+7.5*w,y+h-12,'C',{s:34,f:lit[60]?'#fff':S});return o}
function mus(k){for(var i=0;i<L.length;i++)if(L[i].m===k)return L[i]}
function litAt(m,t){var o={};m.n.forEach(function(n){if(t>=n[0]&&t<n[1])o[n[2]]=n[3]==='l'?'#7c80c4':C});return o}
// the tune as bars: across = time, up = higher. Drawn only as far as it has sounded.
function roll(m,t,y,h,lo,hi,o){o=o||{};var a=m.n[0][0],b=m.n[m.n.length-1][1];m.n.forEach(function(n){b=Math.max(b,n[1])});var k=860/(b-a),st=h/(hi-lo),s='';
 m.n.forEach(function(n){if(t<n[0])return;var e=Math.min(t,n[1]),now=t>=n[0]&&t<n[1],c=o.c||(n[3]==='l'?N:C);s+=rc(70+(n[0]-a)*k,y+(hi-wi(n[2]))*st-(o.th||20)/2,Math.max(5,(e-n[0])*k-(o.gap||2)),o.th||20,c,'rx="7" opacity="'+(now||o.full?1:.72)+'"')});return s}
function paper(x,y,w,h){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="8" fill="#fffdf8" stroke="'+N+'" stroke-width="3"/><path d="M'+(x+12)+' '+(y+8)+'v'+(h-16)+'" stroke="'+G+'" stroke-width="2"/>'}
function quote(t){var o='',W=[[12.74,'Above all,',660,170,44,N],[13.40,'to arrive at',660,232,44,N],[14.15,'a singing style',660,312,56,C],[14.94,'of playing.',660,384,44,N]];
 W.forEach(function(w){o+=tx(w[2],w[3],w[1],{pf:1,it:1,s:w[4],f:w[5],op:tw(t,w[0])})});return o}
var T=mus('tune'),H=mus('short'),D=mus('held'),B=mus('both');
// [start, name, draw]
var SC=[
[0,'door',function(t){var k=0;[.05,.30,.55].forEach(function(a){if(t>=a&&t<a+.16)k=1});var o='<rect x="350" y="40" width="300" height="470" rx="10" fill="'+N+'"/><rect x="385" y="80" width="230" height="170" rx="6" fill="none" stroke="'+CREAM+'" stroke-width="4"/><rect x="385" y="285" width="230" height="190" rx="6" fill="none" stroke="'+CREAM+'" stroke-width="4"/><circle cx="622" cy="268" r="13" fill="'+CREAM+'"/>';
 if(k)o+='<g stroke="'+C+'" stroke-width="8" stroke-linecap="round"><path d="M690 150l50 -26"/><path d="M700 190h58"/><path d="M690 230l50 26"/></g>';return o}],
[3.04,'book',function(t){var o=bach(60,50,1.75,tw(t,3.04));var b=tw(t,4.53);if(b>0)o+='<g opacity="'+b+'">'+paper(590,90,290,290)+tx(740,190,'little pieces',{pf:1,it:1,s:38,op:tw(t,4.86)})+tx(740,245,'for learning',{pf:1,it:1,s:38,op:tw(t,5.96)})+tx(740,300,'the keyboard',{pf:1,it:1,s:38,op:tw(t,6.56)})+'</g>';
 o+=tx(222,512,'Johann Sebastian Bach',{pf:1,it:1,s:40,op:tw(t,7.85,.9)});if(t>=10.46)o+=tx(740,450,'to teach us …?',{pf:1,it:1,s:40,f:C,op:tw(t,11.46)});return o}],
[12.6,'quote',function(t){return bach(60,50,1.75,1)+quote(t)+tx(660,455,'his own words, translated',{s:36,w:500,f:S,op:tw(t,15.7)})}],
[17.84,'page',function(t){return bach(60,50,1.75,1)+(t>=19.04?'<g opacity="'+tw(t,19.04)+'">'+paper(412,60,500,425)+'</g>':'')+quote(t)+tx(660,438,t<20.32?'his own words, translated':'1723, translated',{s:36,w:500,f:S})}],
[22.0,'voice',function(t){var o=kb(350,150,{}),p=RM?1:Math.max(0,Math.min(1,(t-22.95)/1.6)),i,d='';for(i=0;i<=60*p;i++){var x=90+i*13.6;d+=(i?'L':'M')+x.toFixed(1)+' '+(215-70*Math.sin(i/60*Math.PI*2.5)).toFixed(1)}
 if(p>0)o+='<path d="'+d+'" fill="none" stroke="'+C+'" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>';o+=tx(415,70,'The keys sing,',{pf:1,it:1,s:44,op:tw(t,23.07)})+tx(690,70,'like a voice.',{pf:1,it:1,s:44,op:tw(t,23.86)});return o}],
[T.t-.3,'tune',function(t){return tx(500,62,'Mr Bach’s tune',{pf:1,it:1,s:40})+roll(T,t,120,200,7,15)+kb(375,125,litAt(T,t))}],
[30.5,'sing',function(t){return tx(500,62,'It does sing!',{pf:1,it:1,s:44,op:tw(t,30.5)})+roll(T,99,120,200,7,15)+kb(375,125,{})}],
[33.47,'how',function(t){var a=Math.max(0,Math.min(1,(t-33.97)/1.45));if(RM)a=1;var soon=t>=37.21,o='';
 o+=tx(500,80,soon?'Let go too soon':'Hold each note until the next one begins',{pf:1,it:1,s:soon?46:42,op:soon?tw(t,37.52):tw(t,33.52)});
 var len=soon?360-230*tw(t,37.52,.5):360*a;o+=rc(130,250,len,64,C,'rx="14"');if(t>=34.97||soon)o+=rc(492,200,360*(soon?1:tw(t,35.44,.6)),64,C,'rx="14" opacity=".55"');
 if(t>=35.44&&!soon)o+='<path d="M491 170v180" stroke="'+N+'" stroke-width="4" stroke-dasharray="10 8"/>';
 if(soon)o+=tx(375,294,'gap',{s:38,f:S,op:tw(t,37.94)});return o}],
[H.t-.3,'short',function(t){var o=tx(500,62,'Let go too soon',{pf:1,it:1,s:40})+roll(H,t,130,150,7,11,{th:24})+kb(375,125,litAt(H,t));if(t>=43.48){var a=H.n[0][0],k=860/(H.n[7][1]-a);[1,3,5].forEach(function(i,j){o+=tx(70+(H.n[i][1]-a)*k+36,346-(j%2)*4,'hic!',{pf:1,it:1,s:34,op:tw(t,43.48+j*.12,.15)})})}return o}],
[44.61,'held',function(t){var o=tx(70,56,'let go too soon',{an:'start',s:36,f:S})+roll(H,99,82,90,7,11,{th:15,c:G,full:1})+tx(70,236,'held',{an:'start',s:36,f:C,op:tw(t,45.12)})+roll(D,t,262,92,7,11,{th:20})+kb(385,115,litAt(D,t));if(t>=51.14)o+=tx(800,236,'no more hiccups',{an:'end',pf:1,it:1,s:36,f:C,op:tw(t,51.14)});return o}],
[52.79,'hands',function(t){var o=tx(500,62,'Each hand sings',{pf:1,it:1,s:44,op:tw(t,52.87)});o+='<g opacity="'+tw(t,54.45)+'">'+rc(360,120,570,84,PALE,'rx="16"')+tx(645,174,'right hand: the tune',{s:36,f:C})+'</g><g opacity="'+tw(t,56.79)+'">'+rc(70,240,570,84,'#dfe0ee','rx="16"')+tx(355,294,'left hand: the tune too',{s:36})+'</g>';return o+kb(375,125,{})}],
[B.t-.3,'both',function(t){return tx(930,56,'right hand',{an:'end',s:36,f:C})+roll(B,t,90,250,0,15,{th:17})+tx(70,340,'left hand',{an:'start',s:36})+kb(375,125,litAt(B,t))}],
[64.38,'two',function(t){var o=tx(500,52,'Two singers!',{pf:1,it:1,s:44,op:tw(t,64.45)})+roll(B,99,90,250,0,15,{th:17,full:1})+kb(375,125,{});return o}],
[66.09,'end',function(t){return bach(60,50,1.75,1)+tx(690,170,'What Mr Bach wanted',{pf:1,it:1,s:40,op:tw(t,66.5)})+tx(690,225,'from the keyboard:',{pf:1,it:1,s:40,op:tw(t,67.81)})+tx(690,345,'Make it sing.',{pf:1,it:1,s:68,f:C,op:tw(t,69.08)})}]
];
function at(t){var s=SC[0];SC.forEach(function(x){if(t>=x[0])s=x});return s}
function fmt(t){t=Math.max(0,Math.floor(t));return Math.floor(t/60)+':'+('0'+t%60).slice(-2)}
function show(t){var s=at(t);sv.innerHTML=s[2](t);sv.dataset.scene=s[1];var j=0;L.forEach(function(l,k){if(l.t<=t+.02)j=k});
 if(j!==last){last=j;li.forEach(function(e,k){e.classList.toggle('on',k===j)});who.textContent=WHO[L[j].w];cx.textContent=L[j].x||(L[j].w==='piano'?'♪':'Three knocks at the door.')}
 tm.textContent=fmt(t)+' / '+fmt(DUR)}
function loop(){if(!au.paused){show(au.currentTime);requestAnimationFrame(loop)}}
au.addEventListener('play',function(){requestAnimationFrame(loop);go.textContent='❚❚ Pause';go.setAttribute('aria-label','Pause');if(!started){started=true;pbEv('chapter_play',{clip:'mr-bach-visits'})}});
au.addEventListener('pause',function(){go.textContent='▶ Play';go.setAttribute('aria-label','Play')});
au.addEventListener('ended',function(){go.textContent='▶ Play again';show(DUR);pbEv('chapter_done',{clip:'mr-bach-visits'})});
au.addEventListener('seeked',function(){show(au.currentTime)});
go.onclick=function(){if(au.paused)au.play().catch(function(){});else au.pause()};
li.forEach(function(e){e.onclick=function(){au.currentTime=+e.dataset.t+.01;au.play().catch(function(){})}});
window.pbShow=show;window.pbScenes=SC.map(function(s){return [s[0],s[1]]});show(0);
})();
