"""The six-section Learn chapter template.

15 Dec 2026, Director's note 17:18: the first six-section version.
15 Dec 2026, Director's note 23:16 (her review of learn/s1-six-preview.html):
the NEW ORDER below, the same for every chapter.

  head   the hook question as the h1 (kicker, byline)          (no box)
  1  Picture          the chapter's main picture, moving where it has a
                      moving version, with the Butler's one line   (no box)
  2  The idea         the ONE definition                           (no box)
  3  Good to have first  the terms the chapter uses, each a dictionary
                      line with a link to its own chapter          (no box)
  4  Listen and watch the dialogue and the Read & listen player;
                      the fun lives here                (coral left bar: dialogue)
  5  Drill            the chapter's drill, in place; the score shows
                      on the page when it is finished      (navy border)
  6  Good to know · Check   one closing block: the hook's answer
                      (on tap), the one fact, three check questions
                      (answers on tap)                     (navy border)

Box styles: .nb (navy border) and .cb (coral left bar). Nothing else on the
page draws a box. Pictures and the player carry no border.

Use:  from six_template import six_page;  html = six_page(ch)
where ch is a dict; see make-s1-six.py for every key, with the S1 values.
"""
import html as _h

CSS = r"""
@font-face{font-family:PF;src:url(pf.woff2) format('woff2');font-weight:700}
:root{--navy:#26296b;--coral:#e4572e;--bg:#fbfaf6;--line:#e2e1ec;--soft:#6d6f9c}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--navy);font:17px/1.65 Inter,system-ui,sans-serif}
header{display:flex;align-items:center;gap:22px;padding:14px 24px;border-bottom:1px solid var(--line);background:#fff;flex-wrap:wrap}
.logo{font-family:PF;font-weight:700;font-size:20px;display:flex;align-items:center;gap:8px;text-decoration:none;color:inherit}
nav{display:flex;gap:18px;font-size:15px;font-weight:600}nav a{color:var(--navy);text-decoration:none}nav a.on{color:var(--coral)}
main{max-width:640px;margin:0 auto;padding:40px 20px 72px}
section{margin:0 0 64px}
.top{margin:0 0 28px}
.kick{color:var(--soft);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin:0}
h1{font-family:PF;font-size:40px;line-height:1.15;margin:10px 0 10px}
.by{font-size:13px;font-weight:600;color:var(--soft);margin:0}
.lab{display:flex;align-items:center;gap:10px;margin:0 0 14px}
.lab:before{content:"";flex:none;width:10px;height:10px;border-radius:50%;background:var(--coral)}
.lab h2{font-family:PF;font-size:26px;line-height:1.2;margin:0}
h3{font-family:PF;font-size:21px;line-height:1.25;margin:0 0 10px}
p{margin:0}p+p{margin-top:12px}
.pic{margin:0}.pic img{width:100%;height:auto;display:block;border-radius:12px}
.pic figcaption{font-size:14px;color:var(--soft);margin-top:8px;line-height:1.45}
.say{margin-top:18px;font-size:19px;line-height:1.45}
.say span{display:block;font-weight:700;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:2px}
.def p{font-size:19px;line-height:1.55}.def b{font-weight:700}
.pre{margin:0;padding:0;list-style:none}
.pre li{padding:12px 0;border-top:1px solid var(--line)}.pre li:last-child{border-bottom:1px solid var(--line)}
.pre b{font-weight:700}.pre a{display:inline-block;margin-top:2px;font-size:14px;font-weight:700;color:var(--coral);text-decoration:none}
.nb{background:#fff;border:2px solid var(--navy);border-radius:14px;padding:22px 20px 20px}
.cb{background:#fff;border-left:4px solid var(--coral);border-radius:0 12px 12px 0;padding:16px 18px}
.dlg p{font-size:17px;line-height:1.5}.dlg p+p{margin-top:12px}
.dlg p span{display:block;font-weight:700;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:2px}
.dlg .c{font-family:PF;font-style:italic;font-weight:700;color:var(--coral);font-size:18px;line-height:1.35}
.gap{margin-top:22px}
.hint{font-size:15px;color:var(--soft);margin:22px 0 10px}
.player{display:block;width:100%;height:900px;border:0;border-radius:14px;background:#fff}
.drill{display:block;width:100%;height:560px;border:0;border-radius:10px;background:var(--bg);margin-top:14px}
.res{margin-top:14px;font-weight:700;font-size:18px}.res b{color:var(--coral)}
details summary{cursor:pointer;list-style:none;font-weight:700;min-height:32px}
details summary::-webkit-details-marker{display:none}
.ans summary{color:var(--coral);font-size:15px;margin-top:6px}
.ans summary:before{content:"Show answer ›"}.ans[open] summary:before{content:"Hide answer"}
.ans .a{margin-top:6px}
.hk summary{color:var(--coral);font-size:17px}
.hk summary:after{content:" ›"}.hk[open] summary:after{content:""}
.hk .a{margin-top:8px}
.fact{margin-top:26px}.fact .pic{margin-top:14px}
.part+.part{margin-top:30px;padding-top:26px;border-top:1px solid var(--line)}
.src{font-size:13px;color:var(--soft);line-height:1.45;margin-top:12px}
.qs{margin:0;padding:0;list-style:none}
.qs li+li{margin-top:20px;padding-top:20px;border-top:1px solid var(--line)}
.qs .q{font-weight:700;font-size:17.5px}
.qs .q i{font-style:normal;color:var(--coral);margin-right:6px}
.foot{font-size:15px;color:var(--soft);border-top:1px solid var(--line);padding-top:16px}
.foot a{color:var(--navy)}
@media(max-width:520px){h1{font-size:32px}main{padding:28px 18px 60px}section{margin-bottom:52px}.lab h2{font-size:23px}.nb{padding:16px 14px 16px}.drill{height:600px}}
"""

HEADER = ('<header><a class="logo" href="/"><svg viewBox="0 0 40 24" width="34" height="20"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/>'
          '<path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a>\n'
          '<nav><a href="/">Find pieces</a><a class="on" href="index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>')

GA = ("<script async src=\"https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF\"></script><script>window.dataLayer=window.dataLayer||[];"
      "function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-D232EW4QWF');"
      "function pbEv(n,p){p=p||{};try{if(/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||''))p.held=true;"
      "p.page=%s;gtag('event',n,p)}catch(e){}}</script>")

# shared by every chapter: the player's height and events, the reveals, and the
# drill in place. The drill script is the one the Learn chapter pages already
# use (learn/s1-preview.html, learn/p9.html): it shows only the drill's
# question card inside the frame and sends drill_done with the score; here it
# also writes the score on the page under the frame.
COMMON_JS = r"""<script>
addEventListener('message',function(e){var d=e.data||{},f=document.getElementById('rl');
 if(d.pb==='read-h'&&f){const o=f.getBoundingClientRect().height,n=Math.max(500,d.h+2);if(n>o+2||n<o-40)f.style.height=n+'px';}
 if(d.pb==='read-play')pbEv('chapter_play',{chapter:CHK});
 if(d.pb==='read-done'){pbEv('chapter_done',{chapter:CHK});try{var K='pb_learn_done_v1',m=JSON.parse(localStorage.getItem(K)||'{}');m[CHK]=m[CHK]||Date.now();localStorage.setItem(K,JSON.stringify(m))}catch(x){}
  document.getElementById('drill').scrollIntoView({behavior:'smooth',block:'start'});}});
var hk=document.getElementById('hk');if(hk)hk.addEventListener('toggle',function(){if(hk.open)pbEv('gtk_open',{chapter:CHK})});
document.querySelectorAll('.ans').forEach(function(d,i){d.addEventListener('toggle',function(){if(d.open)pbEv('check_reveal',{chapter:CHK,q:i+1})})});
document.querySelectorAll('.foot a[data-book]').forEach(function(a){a.addEventListener('click',function(){pbEv('print_click',{chapter:CHK,book:a.dataset.book})})});
document.querySelectorAll('.pre a').forEach(function(a){a.addEventListener('click',function(){pbEv('prereq_click',{chapter:CHK,to:a.dataset.to})})});
(function(){var f=document.getElementById('dr'),res=document.getElementById('drres');if(!f)return;
var tidy=function(){var doc;try{doc=f.contentDocument}catch(e){return}if(!doc||!doc.body)return;
 var cards=[].slice.call(doc.querySelectorAll('.pb-main .card'));
 var card=cards.find(function(c){return /Question\s*\d+\s*\/\s*\d+/.test(c.textContent)})||cards.find(function(c){return /correct|Well done|Again|score/i.test(c.textContent)});
 if(!card)return;var main=card.closest('.pb-main');var tx=card.textContent;
 if(/Finished/.test(tx)){if(!f._sent){f._sent=1;var m=tx.match(/(\d+)\s*\/\s*(\d+)/);pbEv('drill_done',{chapter:CHK,score:m?+m[1]:-1});
   if(res&&m){res.innerHTML='Your score: <b>'+m[1]+' / '+m[2]+'</b>';res.hidden=false}}}
 else if(/Question\s*1\s*\//.test(tx)){f._sent=0;if(res)res.hidden=true}
 [].slice.call(main.querySelectorAll('[data-pbh]')).forEach(function(x){if(x.contains(card)){x.style.display='';x.removeAttribute('data-pbh')}});
 var n=card;while(n&&n!==main&&n.parentElement){[].slice.call(n.parentElement.children).forEach(function(x){if(x!==n&&!x.contains(card)){x.style.display='none';x.setAttribute('data-pbh','1')}});n=n.parentElement;}
 var mm=main;while(mm&&mm!==doc.body&&mm.parentElement){[].slice.call(mm.parentElement.children).forEach(function(x){if(x!==mm&&x.tagName!=='SCRIPT')x.style.display='none'});mm=mm.parentElement;}
 main.style.padding='8px';
 var h=card.getBoundingClientRect().bottom+(doc.defaultView.scrollY||0)+16;if(h>200)f.style.height=Math.round(h)+'px';};
var mo=null;var hook=function(){try{var b=f.contentDocument&&f.contentDocument.body;if(b&&b!==mo){mo=b;new MutationObserver(tidy).observe(b,{childList:true,subtree:true})}}catch(e){}tidy()};
f.addEventListener('load',hook);setInterval(hook,700);})();
</script>"""


def esc(s):
    return _h.escape(s, quote=True)


def _lab(title):
    return f'<div class="lab"><h2>{title}</h2></div>'


def _pic(p, lazy=True):
    cap = f'<figcaption>{p["cap"]}</figcaption>' if p.get('cap') else ''
    return (f'<figure class="pic"><img src="{p["src"]}" alt="{esc(p["alt"])}" width="{p["w"]}" height="{p["h"]}"'
            + (' loading="lazy"' if lazy else '') + f'>{cap}</figure>')


def six_page(ch):
    """ch keys:
    id, page, title, description, canonical, kicker, byline, hook (h1),
    picture {src, alt, w, h, cap}  the main picture (moving where it has a moving version),
    say (who, html)               the Butler's one line under it,
    idea (html)                   the ONE definition,
    prereqs [(term, definition, href, chapter name)]  Good to have first,
    dialogue [(who, cls, html)], player_src, player_title, player_hint,
    drill {src, title, lead, name}  the chapter's drill (drills.html?...),
    answer {summary, html, src}   the hook's answer, on tap,
    fact {html, pic?}             the one fact,
    checks [(q, answer_html)]     exactly three,
    print [(label, href, book)], extra_css."""
    d = ch
    assert len(d['checks']) == 3, 'Check has exactly three questions'
    assert 1 <= len(d['prereqs']) <= 6, 'Good to have first: one to six terms'
    assert 'drills.html?' in d['drill']['src'], 'the drill is a drills.html address'
    pre = ''.join(f'<li><b>{t}</b>: {df}<br><a href="{href}" data-to="{esc(href)}">{esc(name)} ›</a></li>'
                  for t, df, href, name in d['prereqs'])
    dlg = ''.join(f'<p class="{c}"><span>{who}</span>{t}</p>' for who, c, t in d['dialogue'])
    checks = ''.join(f'<li><p class="q"><i>{i+1}</i>{q}</p><details class="ans"><summary></summary><div class="a">{a}</div></details></li>'
                     for i, (q, a) in enumerate(d['checks']))
    prints = ' · '.join(f'<a href="{href}" data-book="{book}">{label}</a>' for label, href, book in d['print'])
    a = d['answer']; fact = d['fact']; dr = d['drill']
    head = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">'
            f'<!-- HELD six-section sample ({d["id"]}); built by _workspace/s1-six/ with six_page(); not linked, not in the sitemap -->'
            f'<link rel="canonical" href="{d["canonical"]}"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(d["title"])}</title><meta name="description" content="{esc(d["description"])}">'
            f'<style>{CSS}{d.get("extra_css","")}</style>' + GA % repr(d['page']) + '</head><body>')
    body = (HEADER + '<main>'
            f'<div class="top"><p class="kick">{d["kicker"]}</p><h1>{d["hook"]}</h1><p class="by">{d["byline"]}</p></div>'
            # 1 picture
            f'<section id="pic">{_pic(d["picture"], False)}<p class="say"><span>{d["say"][0]}</span>{d["say"][1]}</p></section>'
            # 2 the idea
            f'<section id="idea">{_lab("The idea")}<div class="def">{d["idea"]}</div></section>'
            # 3 good to have first
            f'<section id="first">{_lab("Good to have first")}<ul class="pre">{pre}</ul></section>'
            # 4 listen and watch
            f'<section id="listen">{_lab("Listen and watch")}<div class="cb dlg">{dlg}</div>'
            f'<p class="hint">{d["player_hint"]}</p>'
            f'<iframe id="rl" class="player" src="{d["player_src"]}" title="{esc(d["player_title"])}"></iframe></section>'
            # 5 drill
            f'<section id="drill">{_lab("Drill")}<div class="nb"><p>{dr["lead"]}</p>'
            f'<iframe id="dr" class="drill" src="{esc(dr["src"])}" title="{esc(dr["title"])}" loading="lazy"></iframe>'
            f'<p class="res" id="drres" hidden></p></div></section>'
            # 6 good to know + check, one closing block
            f'<section id="close">{_lab("Good to know · Check")}<div class="nb">'
            f'<div class="part"><h3>Good to know</h3><details class="hk" id="hk"><summary>{a["summary"]}</summary><div class="a">{a["html"]}'
            + (f'<p class="src">{a["src"]}</p>' if a.get('src') else '') + '</div></details>'
            f'<div class="fact">{fact["html"]}' + (_pic(fact['pic']) if fact.get('pic') else '') + '</div></div>'
            f'<div class="part"><h3>Check</h3><ol class="qs">{checks}</ol></div>'
            '</div></section>'
            f'<p class="foot">Print it: {prints} &nbsp;·&nbsp; <a href="index.html">All lessons</a></p>'
            '</main>'
            f'<script>var CHK={d["id"]!r};</script>' + COMMON_JS + '</body></html>\n')
    return head + body
