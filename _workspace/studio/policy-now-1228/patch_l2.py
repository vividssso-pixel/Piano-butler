# Studio L2, the parents' page: "Times that suit you" says FROM WHEN and that nothing is guaranteed; the teacher's
# offered time shows at the top with Yes / No (phase L: pb_offer_get, pb_offer_answer; avail.from). Without migration L
# pb_offer_get is missing (404): no offer box; 'from' is sent but dropped by phase H's pb_avail_clean.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
rep('.tsaved{', '''.offer{background:var(--card);border:1.5px solid var(--ink);border-radius:14px;padding:16px;margin:0 0 22px}
.offer small{display:block;font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--coral);margin-bottom:6px}
.offer h3{margin:0 0 4px;font-size:19px}.offer p{margin:0 0 10px;font-size:14.5px;color:var(--soft)}
.offer .yn{display:flex;gap:10px;flex-wrap:wrap}.offer .yn button{font:inherit;font-weight:700;border-radius:10px;padding:10px 16px;cursor:pointer;border:1.5px solid var(--ink)}
.offer .yes{background:var(--ink);color:#fff}.offer .no{background:#fff;color:var(--ink)}
.offer.done{border-color:var(--line)}.offer .ans{font-weight:700;color:var(--ink);margin:0}
.tfrom{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:14px 0 4px}.tfrom input{font:inherit;padding:8px 10px;border:1.5px solid var(--line);border-radius:10px;color:var(--ink);background:#fff}
.tfrom button{font:inherit;font-size:13.5px;border:1.5px solid var(--line);background:#fff;border-radius:99px;padding:6px 12px;cursor:pointer;color:var(--ink)}.tfrom button[aria-pressed="true"]{border-color:var(--ink);background:var(--ink);color:#fff}
.tnog{font-size:13.5px;color:var(--soft);margin:10px 0 0}
.tsaved{''')
rep('''<a class="tlink" id="tlink" href="#times" hidden>Planning the next term? Mark the times that suit you ↓</a>''',
    '''<a class="tlink" id="tlink" href="#times" hidden>Want a different regular lesson time? Mark the times that suit you ↓</a>
<div id="offers" hidden></div>''')
rep('''  <p class="sub">To help me plan the next term, tap the times <span class="tn"></span> could come for a lesson each week. This does not change your lesson time now. Only I see it.</p>''',
    '''  <p class="sub">Want a different regular lesson time, or helping me plan the next term? Tap the times <span class="tn"></span> could come for a lesson each week, and say from when. Only I see it.</p>''')
rep('''  <label for="tnote">Anything I should know? (optional)</label>
  <textarea id="tnote"''', '''  <div class="prefs"><h2>From when?</h2>
    <div class="tfrom" id="tfrom"><input type="date" id="tfromd" aria-label="From this date"></div>
  </div>
  <p class="tnog" id="tnog">This is a request, not a booking: a new time is not guaranteed. Your lesson time stays as it is until we agree a new one. If one of these times is free, I will offer it at the top of this page and you can confirm it.</p>
  <label for="tnote">Anything I should know? (optional)</label>
  <textarea id="tnote"''')
# send from; show from
rep("""    return { cells: Object.keys(tCells).sort(), pref: pref, note: $('tnote').value.trim() };""",
    """    var fr = $('tfromd').value; return { cells: Object.keys(tCells).sort(), pref: pref, note: $('tnote').value.trim(), from: YMD.test(fr) ? fr : '' };""")
rep("""    $('tnote').value = (av && av.note) || '';
  }""", """    $('tnote').value = (av && av.note) || '';
    tFrom(av && av.from);
  }
  // From when: a date, with the start of each coming term as a quick choice (terms come with phase K)
  function tFrom(v){
    var box = $('tfrom'), inp = $('tfromd'), today = ymdUTC((function(p){ return new Date(Date.UTC(p.y, p.mo - 1, p.d)); })(syd(serverNow())));
    inp.min = today; inp.value = YMD.test(v || '') ? v : '';
    Array.prototype.forEach.call(box.querySelectorAll('button'), function(b){ b.remove(); });
    var terms = (info && info.off && Array.isArray(info.off.terms) ? info.off.terms : []).filter(function(t){ return t && YMD.test(t.start) && t.start > today; })
      .sort(function(a, b){ return a.start < b.start ? -1 : 1; }).slice(0, 4);
    terms.forEach(function(t){ var b = document.createElement('button'); b.type = 'button'; b.setAttribute('data-from', t.start);
      var c = new Date(t.start + 'T12:00:00Z'); b.textContent = (t.name || t.label ? (t.name || t.label) + ' · ' : 'Term from ') + DAYS[c.getUTCDay()] + ' ' + c.getUTCDate() + ' ' + MONTHS[c.getUTCMonth()];
      b.onclick = function(){ inp.value = t.start; tFromMark(); $('tsaved').hidden = true; }; box.insertBefore(b, inp); });
    inp.oninput = function(){ tFromMark(); $('tsaved').hidden = true; }; tFromMark();
  }
  function tFromMark(){ var v = $('tfromd').value; Array.prototype.forEach.call($('tfrom').querySelectorAll('button'), function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-from') === v)); }); }""")
rep("""    $('tsaved').textContent = 'Saved, ' + longDate(at) + '. ' + (n || v.pref.length ? 'Thank you: I will use these when I plan the term.' : 'No times are marked now.');""",
    """    $('tsaved').textContent = 'Saved, ' + longDate(at) + '. ' + (n || v.pref.length ? 'Thank you. If one of these times is free' + (v.from ? ' from ' + dayDate(new Date(v.from + 'T12:00:00Z')) : '') + ', I will offer it here.' : 'No times are marked now.');""")
# offers
rep("""  async function startTimes(){""", """  // ── Studio L2: the teacher's offered regular time; the family says Yes or No once ──
  function offerWhat(o){ var c = new Date(o.from + 'T12:00:00Z');
    return o.day + 's ' + tClock(o.time) + (o.minutes ? ' · ' + o.minutes + ' min' : '') + ', from ' + DAYS[c.getUTCDay()] + ' ' + c.getUTCDate() + ' ' + MONTHS[c.getUTCMonth()] + ' ' + c.getUTCFullYear(); }
  function drawOffers(list){
    var box = $('offers'); box.innerHTML = '';
    list.forEach(function(o){
      var d = document.createElement('div'); d.className = 'offer' + (o.status === 'sent' ? '' : ' done'); d.setAttribute('data-offer', o.id);
      d.innerHTML = '<small>A new lesson time</small><h3>' + esc(offerWhat(o)) + '</h3>' + (o.note ? '<p>' + esc(o.note) + '</p>' : '')
        + (o.status === 'sent' ? '<p>Does this work for ' + esc(info.name) + '? Your answer confirms the change; until then the lesson time stays as it is.</p><div class="yn"><button type="button" class="yes">Yes, that works</button><button type="button" class="no">No, it doesn’t</button></div><div class="err" role="alert" hidden></div>'
          : '<p class="ans">' + (o.status === 'yes' ? 'Confirmed. Thank you!' : 'You said no. I will look for another time.') + '</p>');
      if (o.status === 'sent') {
        d.querySelector('.yes').onclick = function(){ answerOffer(o, true, d); };
        d.querySelector('.no').onclick = function(){ answerOffer(o, false, d); };
      }
      box.appendChild(d);
    });
    box.hidden = !list.length;
  }
  var offerBusy = false;
  async function answerOffer(o, yes, el){
    if (offerBusy) return; offerBusy = true;
    var r = await rpc('pb_offer_answer', { p_token: token, p_id: o.id, p_yes: yes }); offerBusy = false;
    var j = r.ok ? r.data : null;
    if (!j || !j.ok) {
      if (j && j.reason === 'answered') { o.status = j.status || o.status; startOffers(); return; }
      var e = el.querySelector('.err'); e.textContent = j && j.reason === 'link' ? REASONS.link : 'It could not be sent. Check the internet connection and try again.'; e.hidden = false; return;
    }
    o.status = j.status; o.answered_at = new Date().toISOString(); drawOffers(offerList);
  }
  var offerList = [];
  async function startOffers(){
    var r = await rpc('pb_offer_get', { p_token: token });
    var j = r.ok ? r.data : null;
    if (!j || !j.ok || !Array.isArray(j.offers)) return;   // no migration L yet: nothing shown
    offerList = j.offers.filter(function(o){ return o && /^\\d{4}-\\d{2}-\\d{2}$/.test(o.from || '') && DAY_NAMES.indexOf(o.day) >= 0 && /^\\d\\d:\\d\\d$/.test(o.time || ''); });
    drawOffers(offerList);
  }
  async function startTimes(){""")
rep("""    startTimes();
  }
  start();""", """    startTimes(); startOffers();
  }
  start();""")
# demo answers
rep("""      : fn === 'pb_save_avail' ? { ok: true, data: { ok: true, at: new Date().toISOString() } }""",
    """      : fn === 'pb_save_avail' ? { ok: true, data: { ok: true, at: new Date().toISOString() } }
      : fn === 'pb_offer_get' ? { ok: true, data: { ok: true, offers: [{ id: 1, day: 'Thursday', time: '15:30', minutes: 30, from: demoFrom(), note: '', status: 'sent' }] } }
      : fn === 'pb_offer_answer' ? { ok: true, data: { ok: true, status: args.p_yes ? 'yes' : 'no' } }""")
rep("""  function ymdUTC(c){""", """  function demoFrom(){ var p = syd(new Date()); return ymdUTC(new Date(Date.UTC(p.y, p.mo - 1, p.d + 42))); }
  function ymdUTC(c){""")
open(dst, 'w', encoding='utf-8').write(s); print('ok')
