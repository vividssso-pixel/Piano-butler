/* A paid piece page: a visitor gets piece 1 and the price, a student's link opens everything (Director room, 31 Dec 2026; her 20:53:
   "링크만 보낼 수있는데 다른사람한테는 유료로 보이게"). In the page's <head>, not deferred:
     <script src="/lib/pb-lock.js" data-id="piece/mozart-k485" data-price="A$15" data-free="0"></script>
   data-free (her 2 Jan 2027 21:02): "all" = the whole page is free for everyone (no page today: the two free pieces, TRY below, carry no lock at all); "0" = a visitor gets the story only,
   no sound, no score, no practice; a number = that many pieces from piece 1, and the whole piece to hear (not used now).
   Who may open it is the database's answer (pb_can_open, migration N; the line 'piece/*' is migration P):
     a student link (page.html#k=<the student's own token>, kept on this device), a purchase with the signed-in email, or her own account.
   Her own account also gets a box to copy a student's link. Honest limit (until 1 Jan 2027): the page's files were public. Since migration S and the deploy's PB_PAGE_SECRET, the site carries a shell
   (piece 1 only) with data-full="<name>.pbx" data-v="<16 hex>" on this tag, and the full page encrypted; pb_page_key gives the key only when
   pb_can_open says yes. The key is kept on this device (pb_piece_key_v1:<id>), the page reloads, and the full page is decrypted and written in
   before the shell's own scripts run (.github/build-site.py wraps them in "if(!window.pbSwap)"). */
(function(){
'use strict';
var me=document.currentScript,ID=me.dataset.id,PRICE=me.dataset.price,ALL=me.dataset.free==='all',FREE=ALL?1e3:me.dataset.free==='0'?0:parseInt(me.dataset.free,10)||1,doc=document.documentElement;
var U='https://icefqxaccclwasnfzgnp.supabase.co',A='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImljZWZxeGFjY2Nsd2FzbmZ6Z25wIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzcwNjgzMTgsImV4cCI6MjA5MjY0NDMxOH0.lZ8BO_L8iOtET8RtUuk9trkf9bQbLqR8K6rKEfPtmtQ';   // the public anon key every page carries
var TK='pb_piece_link_v1',OK='pb_piece_open_v1:'+ID,RE=/^[A-Za-z0-9_-]{32,64}$/,DAYS=30,BK='pb_piece_buys_v1';
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}function put(k,v){try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}}
var m=/(?:^#|&)k=([^&]*)/.exec(location.hash),fresh=m&&RE.test(m[1])?m[1]:null;
var buys={};try{buys=JSON.parse(get(BK)||'{}')||{}}catch(e){}
if(fresh){if(/^[a-f0-9]{64}$/.test(fresh)){buys[ID]=fresh;put(BK,JSON.stringify(buys))}else put(TK,fresh)}   // 64 hex: a purchase of this piece; else a student's link
if(m)history.replaceState(null,'',location.pathname+location.search);   // the token does not stay in the address
var token=fresh||buys[ID]||get(TK)||get('pb_link_token_v1');if(token&&!RE.test(token))token=null;       // the second: the app's own student link on this device
var FULL=me.dataset.full||null,VER=me.dataset.v||'',KK='pb_piece_key_v1:'+ID,jwtNow=null,going=false,ST='pb_piece_try_v1:'+ID;
function sget(k){try{return sessionStorage.getItem(k)}catch(e){return null}}function sput(k,v){try{v==null?sessionStorage.removeItem(k):sessionStorage.setItem(k,v)}catch(e){}}
var kept=null;try{kept=JSON.parse(get(KK)||'null')}catch(e){}
if(FULL&&kept&&kept.v===VER&&/^[a-f0-9]{64}$/.test(kept.k||'')){
 window.pbSwap=true;doc.classList.add('pbWait');var hs=document.createElement('style');hs.textContent='.pbWait body{visibility:hidden}';document.head.appendChild(hs);
 var ETadd=EventTarget.prototype.addEventListener;EventTarget.prototype.addEventListener=function(t,f,o){if(this===window||this===document)return;return ETadd.call(this,t,f,o)};
 var back=function(){EventTarget.prototype.addEventListener=ETadd},fail=function(){if(!window.pbSwap)return;window.pbSwap=false;back();put(KK,null);var n=+(sget(ST)||0)+1;sput(ST,String(n));if(n<3)location.reload();else{doc.classList.remove('pbWait');alert('This page could not be opened just now. Please try again later.')}};
 var tm=setTimeout(fail,15000);
 (async function(){try{var raw=new Uint8Array(kept.k.match(/../g).map(function(h){return parseInt(h,16)})),key=await crypto.subtle.importKey('raw',raw,'AES-GCM',false,['decrypt']);
  var r=await fetch(FULL,{cache:'no-cache'});if(!r.ok)throw 0;var b=new Uint8Array(await r.arrayBuffer()),pt=await crypto.subtle.decrypt({name:'AES-GCM',iv:b.slice(0,12)},key,b.slice(12));
  var html=new TextDecoder().decode(pt);clearTimeout(tm);if(!window.pbSwap)return;back();sput(ST,null);document.open();document.write(html);document.close()}catch(e){clearTimeout(tm);fail()}})();
 return;
}
if(FULL)put(KK,null);
/* the shell: once the database says yes, ask for the key, keep it, and load again (the full page then comes in before any script of the shell runs) */
async function fetchKey(){if(going)return;going=true;var n=+(sget(ST)||0);if(n>=3){why('This page could not be opened just now. Please try again later.');return}
 var k=null;try{k=await ask('pb_page_key',{p_id:ID,p_v:VER,p_token:token},jwtNow)}catch(e){}
 if(typeof k==='string'&&/^[a-f0-9]{64}$/.test(k)){put(KK,JSON.stringify({v:VER,k:k}));sput(ST,String(n+1));location.reload()}
 else{going=false;why('We could not open the full page just now. Check the internet connection and open this page again.')}}
function freeT(s){return s.trim().split('+').every(function(x){return +x>=1&&+x<=FREE})}   // '2' or a join, '1+2'
var NOT='';for(var fi=0;fi<FREE;fi++)NOT+=':not([data-p="'+fi+'"])';
var seen=JSON.parse(get(OK)||'null'),known=seen&&Date.now()-seen.at<DAYS*864e5&&!fresh?seen:null,open=ALL||!!known&&!FULL,state=ALL?'free':open?known.who:'wait';
if(!open){doc.classList.add('pbL');if(!FREE)doc.classList.add('pb0');if(/^#\d/.test(location.hash)&&!freeT(location.hash.slice(1)))history.replaceState(null,'',location.pathname+location.search)}
var st=document.createElement('style');st.textContent='.pbL .piece'+NOT+',.pbL #whole,.pbL #whole~*:not(#words):not(.src):not(#pbBuy):not(.words),.pbL #check{display:none!important}'
+'.pbL.pb0 #pieces,.pbL.pb0 #pieces~*:not(#pbBuy):not(.src),.pbL.pb0 .lhint,.pbL.pb0 #practise>*:not(.pmap):not(#pbBuy){display:none!important}.pbL.pb0 .ls,.pbL.pb0 #listenFirst,.pbL.pb0 #lineGo{opacity:.42}#pbBuy .try a{display:inline-block;padding:10px 0;margin-right:18px;font-weight:700;color:#26296b}'
+'.pbL .lp'+NOT+',.pbL .ptab[data-lock]{opacity:.42}'
+'#pbBuy{margin:34px 0;padding:24px 22px;border:1.5px solid #26296b;border-radius:14px;background:#fff;color:#26296b;scroll-margin-top:90px}#pbBuy h2{margin:0;font:900 27px/1.15 "Playfair Display",Georgia,serif;border:0;padding:0;background:none;color:#26296b}#pbBuy p{margin:10px 0 0;font-size:16px;line-height:1.5}'
+'#pbBuy .pr{font:900 34px/1 "Playfair Display",Georgia,serif;margin-top:18px}#pbBuy .sm{font-size:14.5px;color:#4a4d86}#pbShop button{margin-top:16px;min-height:50px;min-width:150px;border:0;border-radius:99px;background:#e4572e;color:#fff;font:800 17px Inter,system-ui,sans-serif;padding:0 28px;cursor:pointer}#pbShop button:disabled{opacity:.6}#pbShop a{color:#26296b}#pbBuy .wr{color:#a83a19;font-weight:600}'
+'#pbYours{margin:16px 0 0;font-size:16px;line-height:1.45;color:#26296b}#pbYours b{display:block;font:900 27px/1.2 "Playfair Display",Georgia,serif;color:#e4572e}#pbYours i{display:block;margin-top:4px;font:italic 700 20px/1.3 "Playfair Display",Georgia,serif;color:#26296b}'
+'#pbGive{margin:18px 0;padding:14px 16px;border:1.5px dashed #8b8db4;border-radius:12px;color:#26296b;font-size:15px}#pbGive select,#pbGive button{min-height:44px;font:600 16px Inter,sans-serif;color:#26296b;border:1.5px solid #26296b;border-radius:10px;background:#fff;padding:0 12px;margin:8px 8px 0 0;max-width:100%}#pbGive button{background:#26296b;color:#fff;cursor:pointer}';
document.head.appendChild(st);
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
var ready=new Promise(function(r){document.readyState==='loading'?document.addEventListener('DOMContentLoaded',r):r()});
/* every way into a locked part ends at the price: numbers, practice numbers, and links to another piece */
function locked(t){if(!t||!t.closest)return null;var b=t.closest((FREE?'':'.ls,#listenFirst,#lineGo,')+'.lp,.ptab,a[href*="#"]');if(!b)return null;
 if(b.matches('.lp'))return +b.dataset.p<FREE?null:b;if(b.matches('.ptab'))return b.hasAttribute('data-lock')?b:null;if(b.matches('a')){var h=/#(?:piece)?(\d+)/.exec(b.getAttribute('href'));return h&&+h[1]>FREE?b:null}return b}
document.addEventListener('click',function(e){if(open)return;var b=locked(e.target);if(!b)return;e.preventDefault();e.stopImmediatePropagation();if(window.pbStop)window.pbStop();var p=document.getElementById('pbBuy');if(p){p.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'center'});p.focus({preventScroll:true})}if(window.pbEv)pbEv('lock_tap',{})},true);
/* the two pieces that are free as a whole: a visitor can try the real thing there */
var TRY=[['Mozart, Rondo from K. 545','mozart-rondo-sonata-c-major-k545'],['Debussy, Clair de lune','debussy-clair-de-lune']];
function tryIt(){var p=el('p','try','Try a whole piece free first: '),pr=/-practice\.html$/.test(location.pathname)?'-practice':'';p.append(el('br'));TRY.forEach(function(x){var a=el('a','',x[0]);a.href='/analysis/'+x[1]+pr+'.html';p.append(a)});return p}
function panel(){var n=document.querySelectorAll('.lp').length||document.querySelectorAll('.ptab:not(.join)').length,p=el('section');p.id='pbBuy';p.tabIndex=-1;p.setAttribute('aria-label','The full version');
 p.append(el('h2','','The whole piece'),el('p','',!FREE?'The full version opens the score with sound, plain words for all '+n+' pieces, and practice at your own speed, one hand or both.':(FREE>1?'Pieces 1 to '+FREE+' are free to try':'Piece 1 is free to try')+(document.getElementById('listenFirst')?', and you can hear the whole piece':'')+'. The full version opens all '+n+' pieces: plain words for every one, and practice at your own speed, one hand or both.'),el('div','pr',PRICE),el('p','','Buy it once and keep it. It is not on sale yet.'),shop(),FREE?'':tryIt(),el('p','sm','Do you have a link from your teacher? Open it once on this device, and everything opens.'));
 var w=el('p','sm wr');w.id='pbWhy';w.hidden=true;w.setAttribute('role','status');p.append(w);return p}
/* the Buy button: only while the product is switched on (admin-shop.html); name and price are the database's */
var PID='piece-'+ID.replace(/^piece\//,''),sale=null;
function shop(){var d=el('div');d.id='pbShop';fill(d);return d}
function fill(d){if(!sale||!d)return;var p=d.previousSibling,b=el('button','','Buy');d.textContent='';if(p)p.textContent='Buy it once and keep it, on all your devices. Secure payment by Stripe.';var q=d.parentNode&&d.parentNode.querySelector('.pr');if(q)q.textContent='A$'+(sale.price_cents%100?(sale.price_cents/100).toFixed(2):sale.price_cents/100);
 b.type='button';b.onclick=async function(){b.disabled=true;b.textContent='Opening…';why('');var r=null;try{var x=await fetch(U+'/functions/v1/create-checkout',{method:'POST',headers:{apikey:A,authorization:'Bearer '+A,'content-type':'application/json'},body:JSON.stringify({product_id:PID,back:'analysis/'+location.pathname.split('/').pop()})});r=await x.json()}catch(e){}
  if(r&&r.ok&&/^https:\/\/checkout\.stripe\.com\//.test(r.url)){location.href=r.url;return}b.disabled=false;b.textContent='Buy';why('The payment page could not be opened. Check the internet connection and try again.')};
 var s=el('p','sm','Bought it already? ');var a=el('a','','Sign in');a.href='/account.html';s.append(a,' with the email you paid with.');d.append(b,s)}
function look(){Promise.all([ask('pb_products_public',{}),ask('pb_shop_test',{}).catch(function(){return true})]).then(function(r){sale=(r[0]||[]).filter(function(p){return p.id===PID})[0]||null;ready.then(function(){var d=document.getElementById('pbShop');fill(d);if(sale&&r[1]!==false&&d)d.append(el('p','sm','Test mode: no real money.'))})},function(){})}
function draw(){[].forEach.call(document.querySelectorAll('.ptab'),function(b){if(!freeT(b.textContent))b.setAttribute('data-lock','')});
 if(document.getElementById('pbBuy'))return;var one=document.getElementById('piece'+FREE)||document.getElementById('piece1'),pr=document.getElementById('practise'),p=panel();var hd=!FREE&&document.getElementById('know');if(hd)hd.before(p);else if(one)one.after(p);else if(pr)pr.append(p)}
function why(t){ready.then(function(){if(t&&!open)draw();var w=document.getElementById('pbWhy');if(w){w.textContent=t;w.hidden=!t}})}
function unlock(who){if(FULL){fetchKey();return}open=true;state=who;doc.classList.remove('pbL');ready.then(function(){var p=document.getElementById('pbBuy');if(p)p.remove();[].forEach.call(document.querySelectorAll('[data-lock]'),function(b){b.removeAttribute('data-lock')});
 var s=document.querySelector('main .sub');if(who==='student'&&s&&!document.getElementById('pbYours')){var y=el('p');y.id='pbYours';y.append(el('b','',get(TK+':name')?'Hi '+get(TK+':name')+'!':'Hi!'),'I made this page for you. Try all the buttons first, then practise a little at a time.',el('i','','Clara'));s.after(y)}})}
function lock(){if(ALL)return;put(KK,null);if(open){open=false;doc.classList.add('pbL');if(window.pbStop)window.pbStop()}state='visitor';put(OK,null);ready.then(draw);look();var y=document.getElementById('pbYours');if(y)y.remove()}
if(open)unlock(state);else if(!token&&!get('sb-icefqxaccclwasnfzgnp-auth-token'))ready.then(draw);   // with a link or a sign-in the price waits for the answer, so a student never sees it
async function ask(fn,args,jwt){var c=new AbortController(),t=setTimeout(function(){c.abort()},9000);try{var r=await fetch(U+'/rest/v1/rpc/'+fn,{method:'POST',signal:c.signal,headers:{apikey:A,authorization:'Bearer '+(jwt||A),'content-type':'application/json'},body:JSON.stringify(args)});if(!r.ok)throw 0;return await r.json()}finally{clearTimeout(t)}}
function lib(){return new Promise(function(a,b){if(window.supabase)return a();var s=el('script');s.src='https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js';s.onload=a;s.onerror=b;document.head.append(s)})}
(async function(){
 var jwt=null,sb=null;
 if(get('sb-icefqxaccclwasnfzgnp-auth-token'))try{await lib();sb=window.supabase.createClient(U,A);var g=await sb.auth.getSession();jwt=g.data.session&&g.data.session.access_token||null}catch(e){}
 jwtNow=jwt;
 var yes;try{yes=await ask('pb_can_open',{p_id:ID,p_token:token},jwt)}catch(e){if(!open&&(token||jwt))why('We could not check your link just now. Check the internet connection and open this page again.');return}
 var who='visitor';if(yes===true)try{who=(await ask('pb_my_access',{p_token:token},jwt)).who||'student'}catch(e){who='student'}
 if(yes===true){if(who==='student')try{var nm=(await ask('pb_student_info',{p_token:token})).name;put(TK+':name',nm?String(nm).slice(0,40):null);var o=document.getElementById('pbYours');if(o)o.remove()}catch(e){}put(OK,JSON.stringify({at:Date.now(),who:who}));unlock(who);if(who==='admin'&&sb)give(sb)}
 else{lock();if(token&&!ALL)why('This link does not open the piece any more. Please ask your teacher for a new one.')}
})();
/* her own account: copy the link of one student */
async function give(sb){try{var r=await sb.from('student_links').select('display_name,token').eq('active',true).order('display_name');if(r.error||!r.data)return;await ready;
 var d=el('div');d.id='pbGive';d.append(el('b','','Only you see this. '),'Copy a student’s own link to this page.',el('br'));if(!r.data.length){d.append('No student has a link yet: make them in the dashboard, Families.')}
 else{var s=el('select'),b=el('button','','Copy link');s.setAttribute('aria-label','Student');b.type='button';r.data.forEach(function(x){var o=el('option','',x.display_name);o.value=x.token;s.append(o)});
  b.onclick=function(){var l=location.origin+location.pathname+'#k='+s.value;(navigator.clipboard?navigator.clipboard.writeText(l):Promise.reject()).then(function(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy link'},2000)},function(){prompt('Copy this link',l)})};d.append(s,b)}
 var a=document.querySelector('main .sub');(a||document.querySelector('main').firstChild).after(d)}catch(e){}}
})();
