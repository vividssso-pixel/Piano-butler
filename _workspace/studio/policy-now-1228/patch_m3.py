# Studio M3, the parents' page (her 29 Dec 00:23 "응"): a family with no lesson time yet (phase M: info.no_slot) sees
# "Lesson times for X", one welcome line, any offered time and "Times that suit you"; no lessons, no policy box.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
rep('''<h1>Lesson changes for <span id="sname"></span></h1>
<p class="sub">Tell me here instead of by text. It keeps a dated record for both of us.</p>''',
    '''<h1><span id="htitle">Lesson changes for</span> <span id="sname"></span></h1>
<p class="sub" id="hsub">Tell me here instead of by text. It keeps a dated record for both of us.</p>''')
rep('''    $('sname').textContent = info.name;
    try {''', '''    $('sname').textContent = info.name;
    if (info.no_slot) {   // Studio M3: no lesson time yet: only the times (and an offer)
      $('htitle').textContent = 'Lesson times for';
      $('hsub').textContent = 'There is no regular lesson time for ' + info.name + ' yet. Mark the times that suit you below and press Save. If one of them is free, I will offer it at the top of this page.';
      $('polOld').hidden = true; $('polNew').hidden = true; $('pickBox').hidden = true; $('tlink').hidden = true;
      $('main').hidden = false; startTimes(true); startOffers(); return;
    }
    try {''')
open(dst, 'w', encoding='utf-8').write(s); print('ok')
s = open(dst, encoding='utf-8').read()
rep('''  async function startTimes(){''', '''  async function startTimes(only){''')
rep('''    $('times').hidden = false; $('tlink').hidden = false;''', '''    $('times').hidden = false; $('tlink').hidden = !!only;''')
open(dst, 'w', encoding='utf-8').write(s); print('ok2')
s = open(dst, encoding='utf-8').read()
# reviewer B3: words for a family with no lesson time yet
rep("""      $('main').hidden = false; startTimes(true); startOffers(); return;""",
    """      var ts = document.querySelector('#times .sub'); if (ts) ts.innerHTML = 'Tap the times <span class="tn"></span> could come for a lesson each week, and say from when. Only I see it.';
      var ng = $('tnog'); if (ng) ng.textContent = 'This is a request, not a booking. If one of these times is free, I will offer it at the top of this page and you can confirm it.';
      $('main').hidden = false; startTimes(true); startOffers(); return;""")
rep("""+ (o.status === 'sent' ? '<p>Does this work for ' + esc(info.name) + '? Your answer confirms the change; until then the lesson time stays as it is.</p>""",
    """+ (o.status === 'sent' ? '<p>Does this work for ' + esc(info.name) + '? ' + (info.no_slot ? 'Your Yes books this time.' : 'Your answer confirms the change; until then the lesson time stays as it is.') + '</p>""")
rep(""".tgrid .c{height:24px}.tgrid .hh{height:24px;line-height:24px}""", """.tgrid .c{height:28px}.tgrid .hh{height:28px;line-height:28px}""")
open(dst, 'w', encoding='utf-8').write(s); print('ok3')
