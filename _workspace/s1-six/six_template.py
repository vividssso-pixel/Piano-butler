"""The six-section Learn chapter template (15 Dec 2026, Director's note 17:18).

Every chapter page built with six_page() has the same six sections in the same
order, and only two box styles:

  1  The question   one line, the hook                       (no box)
  2  The idea       a dictionary-short definition + ONE picture (no box)
  3  Listen & watch the moving picture, the dialogue, the player;
                    ALL the fun lives here                    (coral left bar: dialogue)
  4  Try it         one task at the keys                     (navy border)
  5  Good to know   one fact, collapsed until tapped         (coral left bar)
  6  Check          three questions; the third returns to the
                    hook and reveals its answer on tap        (navy border)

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
.kick{color:var(--soft);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin:0}
h1{font-family:PF;font-size:40px;line-height:1.15;margin:10px 0 10px}
.by{font-size:13px;font-weight:600;color:var(--soft);margin:0}
.lab{display:flex;align-items:center;gap:10px;margin:0 0 14px}
.lab:before{content:"";flex:none;width:10px;height:10px;border-radius:50%;background:var(--coral)}
.lab h2{font-family:PF;font-size:26px;line-height:1.2;margin:0}
p{margin:0}p+p{margin-top:12px}
.def p{font-size:18px}.def b{font-weight:700}
.pic{margin:22px 0 0}.pic img{width:100%;height:auto;display:block;border-radius:12px}
.pic figcaption{font-size:14px;color:var(--soft);margin-top:8px;line-height:1.45}
.nb{background:#fff;border:2px solid var(--navy);border-radius:14px;padding:20px 20px 18px}
.cb{background:#fff;border-left:4px solid var(--coral);border-radius:0 12px 12px 0;padding:16px 18px}
.dlg p{font-size:17px;line-height:1.5}.dlg p+p{margin-top:12px}
.dlg p span{display:block;font-weight:700;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:2px}
.dlg .c{font-family:PF;font-style:italic;font-weight:700;color:var(--coral);font-size:18px;line-height:1.35}
.gap{margin-top:22px}
.hint{font-size:15px;color:var(--soft);margin:22px 0 10px}
.player{display:block;width:100%;height:900px;border:0;border-radius:14px;background:#fff}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}
.btns button{font:700 15px Inter,system-ui,sans-serif;border:2px solid var(--navy);background:#fff;color:var(--navy);border-radius:999px;padding:10px 14px;cursor:pointer;min-height:44px}
.btns button.a{background:var(--coral);border-color:var(--coral);color:#fff}
details summary{cursor:pointer;list-style:none;font-weight:700;min-height:32px}
details summary::-webkit-details-marker{display:none}
.ans summary{color:var(--coral);font-size:15px;margin-top:6px}
.ans summary:before{content:"Show answer ›"}.ans[open] summary:before{content:"Hide answer"}
.ans .a{margin-top:6px}
.reveal summary{color:var(--coral);margin-top:14px}
.reveal summary:after{content:" ›"}
.reveal p{margin-top:6px}
.gtk summary{display:flex;justify-content:space-between;align-items:center;gap:12px}
.gtk summary .t{font-family:PF;font-size:19px}
.gtk summary .o{font-size:13px;color:var(--coral);font-weight:700;white-space:nowrap}
.gtk summary .o:before{content:"Tap to open"}.gtk[open] summary .o:before{content:"Close"}
.gtk .body{margin-top:12px}
.src{font-size:13px;color:var(--soft);line-height:1.45;margin-top:12px}
.qs{margin:0;padding:0;list-style:none}
.qs li+li{margin-top:20px;padding-top:20px;border-top:1px solid var(--line)}
.qs .q{font-weight:700;font-size:17.5px}
.qs .q i{font-style:normal;color:var(--coral);margin-right:6px}
.foot{font-size:15px;color:var(--soft);border-top:1px solid var(--line);padding-top:16px}
.foot a{color:var(--navy)}
@media(max-width:520px){h1{font-size:32px}main{padding:28px 18px 60px}section{margin-bottom:52px}.lab h2{font-size:23px}.btns button{flex:1 1 100%}.nb{padding:16px 16px 14px}}
"""

HEADER = ('<header><a class="logo" href="/"><svg viewBox="0 0 40 24" width="34" height="20"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/>'
          '<path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a>\n'
          '<nav><a href="/">Find pieces</a><a class="on" href="index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>')

GA = ("<script async src=\"https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF\"></script><script>window.dataLayer=window.dataLayer||[];"
      "function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-D232EW4QWF');"
      "function pbEv(n,p){p=p||{};try{if(/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||''))p.held=true;"
      "p.page=%s;gtag('event',n,p)}catch(e){}}</script>")

# section scripts shared by every chapter: the player's height and events, the reveals
COMMON_JS = r"""<script>
addEventListener('message',function(e){var d=e.data||{},f=document.getElementById('rl');
 if(d.pb==='read-h'&&f)f.style.height=Math.max(500,d.h+4)+'px';
 if(d.pb==='read-play')pbEv('chapter_play',{chapter:CHK});
 if(d.pb==='read-done'){pbEv('chapter_done',{chapter:CHK});try{var K='pb_learn_done_v1',m=JSON.parse(localStorage.getItem(K)||'{}');m[CHK]=m[CHK]||Date.now();localStorage.setItem(K,JSON.stringify(m))}catch(x){}
  document.getElementById('try').scrollIntoView({behavior:'smooth',block:'start'});}});
var g=document.getElementById('gtk');if(g)g.addEventListener('toggle',function(){if(g.open)pbEv('gtk_open',{chapter:CHK})});
document.querySelectorAll('.ans').forEach(function(d,i){d.addEventListener('toggle',function(){if(d.open)pbEv('check_reveal',{chapter:CHK,q:i+1})})});
document.querySelectorAll('.foot a[data-book]').forEach(function(a){a.addEventListener('click',function(){pbEv('print_click',{chapter:CHK,book:a.dataset.book})})});
</script>"""


def esc(s):
    return _h.escape(s, quote=True)


def _lab(n, title):
    return f'<div class="lab"><h2>{title}</h2></div>'


def six_page(ch):
    """ch keys: id, page, title, description, canonical, kicker, byline, hook,
    idea (html), idea_pic {src, alt, w, h, cap}, motion {src, alt, w, h, cap},
    dialogue [(who, cls, html)], player_src, player_title, player_hint,
    try_html (inside the navy box), try_js (script tag or ''),
    gtk {title, html, src}, checks [(q, answer_html)] (exactly three; the
    third returns to the hook), print [(label, href, book)], extra_css."""
    assert len(ch['checks']) == 3, 'Check has exactly three questions'
    d = ch
    pic = lambda p, lazy=True: (f'<figure class="pic"><img src="{p["src"]}" alt="{esc(p["alt"])}" width="{p["w"]}" height="{p["h"]}"'
                                + (' loading="lazy"' if lazy else '') + f'><figcaption>{p["cap"]}</figcaption></figure>')
    dlg = ''.join(f'<p class="{c}"><span>{who}</span>{t}</p>' for who, c, t in d['dialogue'])
    checks = ''.join(f'<li><p class="q"><i>{i+1}</i>{q}</p><details class="ans"><summary></summary><div class="a">{a}</div></details></li>'
                     for i, (q, a) in enumerate(d['checks']))
    prints = ' · '.join(f'<a href="{href}" data-book="{book}">{label}</a>' for label, href, book in d['print'])
    head = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">'
            f'<!-- HELD six-section sample ({d["id"]}); built by _workspace/s1-six/ with six_page(); not linked, not in the sitemap -->'
            f'<link rel="canonical" href="{d["canonical"]}"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(d["title"])}</title><meta name="description" content="{esc(d["description"])}">'
            f'<style>{CSS}{d.get("extra_css","")}</style>' + GA % repr(d['page']) + '</head><body>')
    body = (HEADER + '<main>'
            # 1 the question
            f'<section id="q1"><p class="kick">{d["kicker"]}</p><h1>{d["hook"]}</h1><p class="by">{d["byline"]}</p></section>'
            # 2 the idea
            f'<section id="idea">{_lab(1, "The idea")}<div class="def">{d["idea"]}</div>{pic(d["idea_pic"], False)}</section>'
            # 3 listen and watch
            f'<section id="listen">{_lab(2, "Listen and watch")}{pic(d["motion"])}'
            f'<div class="cb dlg gap">{dlg}</div>'
            f'<p class="hint">{d["player_hint"]}</p>'
            f'<iframe id="rl" class="player" src="{d["player_src"]}" title="{esc(d["player_title"])}"></iframe></section>'
            # 4 try it
            f'<section id="try">{_lab(3, "Try it")}<div class="nb">{d["try_html"]}</div></section>'
            # 5 good to know
            f'<section id="good">{_lab(4, "Good to know")}<details class="cb gtk" id="gtk"><summary><span class="t">{d["gtk"]["title"]}</span><span class="o"></span></summary>'
            f'<div class="body">{d["gtk"]["html"]}' + (f'<p class="src">{d["gtk"]["src"]}</p>' if d['gtk'].get('src') else '') + '</div></details></section>'
            # 6 check
            f'<section id="check">{_lab(5, "Check")}<div class="nb"><ol class="qs">{checks}</ol></div></section>'
            f'<p class="foot">Print it: {prints} &nbsp;·&nbsp; <a href="index.html">All lessons</a></p>'
            '</main>'
            f'<script>var CHK={d["id"]!r};</script>' + COMMON_JS + d.get('try_js', '') + '</body></html>\n')
    return head + body
