#!/usr/bin/env python3
"""Studio F13: fitting times, part B (her 12 Dec 22:00: families mark THEIR available times on their own lesson page; nothing of
her timetable shown). Exact-once replacements on lesson.html as committed in fc33d7c (md5 0480ec2b...).
Needs migrations/2026-12-13_phaseH_family-times.sql (pb_avail_get, pb_save_avail). Until it is run, the new section stays hidden
(pb_avail_get answers 404) and the page works exactly as before.
Usage: python3 patch_f13_lesson.py <in.html> <out.html>"""
import sys
src = open(sys.argv[1], encoding='utf-8').read()
R = []
def rep(old, new, tag): R.append((old, new, tag))

rep("""     lesson.html#demo shows sample data and sends nothing. -->""",
"""     lesson.html#demo shows sample data and sends nothing.
     Studio F13 (13 Dec 2026; her 12 Dec 22:00): "Times that suit you": the family marks the times their child can come each week
     (30-minute cells, Monday to Sunday, 7 am to 9 pm) and a 1st, 2nd and 3rd preferred time, for planning the next term. Reads
     pb_avail_get and writes pb_save_avail (migrations/2026-12-13_phaseH_family-times.sql); nothing of the teacher's timetable is
     shown. The section stays hidden until those functions exist. lesson.html#k=<token>&times opens at the section. -->""", 'comment')

rep("""[hidden]{display:none!important}
</style>""", """[hidden]{display:none!important}
/* Studio F13: times that suit you */
.tlink{display:inline-block;margin:-8px 0 18px;font-size:14px;font-weight:600;color:var(--ink)}
.times{background:var(--card);border:1.5px solid var(--line);border-radius:14px;padding:16px 12px 14px;margin-top:26px}
.times h2{margin-top:0}
.times .sub{margin:0 0 12px;font-size:14.5px}
.tgrid{display:grid;grid-template-columns:34px repeat(7,minmax(0,1fr));gap:2px;user-select:none;-webkit-user-select:none;touch-action:pan-y}
.tgrid .dh{font-size:11.5px;font-weight:700;text-align:center;padding-bottom:2px}
.tgrid .hh{font-size:10px;color:var(--soft);text-align:right;padding-right:3px;line-height:17px;height:17px;white-space:nowrap}
.tgrid .c{height:17px;border-radius:3px;background:#f1ede2;border:0;padding:0;cursor:pointer;border-top:1px solid transparent}
.tgrid .c.hr{border-top-color:rgba(38,41,107,.18)}
.tgrid .c[aria-pressed="true"]{background:var(--ink)}
.tgrid .c{-webkit-tap-highlight-color:transparent}
@media (pointer:coarse){.tgrid .c{height:24px}.tgrid .hh{height:24px;line-height:24px}}
.tkey{display:flex;align-items:center;gap:6px;font-size:12.5px;color:var(--soft);margin:8px 0 0}
.tkey i{display:inline-block;width:14px;height:12px;border-radius:3px;background:var(--ink)}
.prefs{margin-top:14px}
.prow{display:flex;align-items:center;gap:8px;margin-bottom:6px}
.prow b{width:30px;font-size:13px}
.prow select{flex:1;min-width:0;font:inherit;font-size:14px;border:1.5px solid var(--line);border-radius:10px;padding:8px;background:#fff;color:var(--ink)}
.tsaved{margin-top:10px;font-size:14px;font-weight:600;color:var(--good)}
.tclear{background:none;border:0;color:var(--soft);text-decoration:underline;font:600 13px Inter,sans-serif;cursor:pointer;padding:0;margin-top:8px}
</style>""", 'css')

rep("""<p class="sub">Tell me here instead of by text. It keeps a dated record for both of us.</p>
""", """<p class="sub">Tell me here instead of by text. It keeps a dated record for both of us.</p>
<a class="tlink" id="tlink" href="#times" hidden>Planning the next term? Mark the times that suit you ↓</a>
""", 'link')

rep("""<div class="done" id="done" hidden></div>
</div>
""", """<div class="done" id="done" hidden></div>

<section class="times" id="times" hidden>
  <h2>Times that suit you</h2>
  <p class="sub">To help me plan the next term, tap the times <span class="tn"></span> could come for a lesson each week. This does not change your lesson time now. Only I see it.</p>
  <div class="tgrid" id="tgrid" role="group" aria-label="Times in the week"></div>
  <p class="tkey"><i></i> Can come · Sydney time</p>
  <button type="button" class="tclear" id="tclear">Clear the times</button>
  <div class="prefs">
    <h2>Best times, if you have them</h2>
    <div id="prefs"></div>
  </div>
  <label for="tnote">Anything I should know? (optional)</label>
  <textarea id="tnote" maxlength="300" placeholder="For example: not on Wednesdays during swimming term."></textarea>
  <button type="button" class="send" id="tsave">Save these times</button>
  <div class="tsaved" id="tsaved" role="status" hidden></div>
  <div class="err" id="terr" role="alert" hidden></div>
</section>
</div>
""", 'section')

rep("""  async function start(){""", r"""  // ── Studio F13: times that suit you (the family's own times; nothing of the teacher's timetable) ──
  var T_DAYS = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'], T_FROM = 7 * 60, T_TO = 21 * 60, T_ORD = ['1st','2nd','3rd'];
  var tCells = {}, tPaint = null, tSaving = false;
  function hhmm(m){ return String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); }
  function tClock(t){ var p = t.split(':'); return clock({ h: +p[0], mi: +p[1] }); }
  function tTimes(){ var out = []; for (var m = T_FROM; m < T_TO; m += 30) out.push(hhmm(m)); return out; }
  function tSet(btn, on){ var k = btn.getAttribute('data-k'); if (on) tCells[k] = 1; else delete tCells[k]; btn.setAttribute('aria-pressed', String(on)); $('tsaved').hidden = true; }
  function tDraw(av){
    var g = $('tgrid'), html = '<div></div>';
    tCells = {}; ((av && av.cells) || []).forEach(function(c){ tCells[c] = 1; });
    T_DAYS.forEach(function(d){ html += '<div class="dh">' + d.slice(0, 3) + '</div>'; });
    tTimes().forEach(function(t){
      var h = +t.slice(0, 2), full = t.slice(3) === '00';
      html += '<div class="hh">' + (full ? (h % 12 || 12) + (h < 12 ? 'am' : 'pm') : '') + '</div>';
      T_DAYS.forEach(function(d){ var k = d + ' ' + t;
        html += '<button type="button" class="c' + (full ? ' hr' : '') + '" data-k="' + k + '" aria-pressed="' + (tCells[k] ? 'true' : 'false') + '" aria-label="' + d + ' ' + tClock(t) + '"></button>'; });
    });
    g.innerHTML = html;
    var pr = (av && av.pref) || [], box = $('prefs'), opts = tTimes();
    box.innerHTML = '';
    for (var i = 0; i < 3; i++) {
      var p = pr[i] || {}, row = document.createElement('div'); row.className = 'prow';
      row.innerHTML = '<b>' + T_ORD[i] + '</b><select data-pd="' + i + '" aria-label="' + T_ORD[i] + ' best day"><option value="">Day</option>'
        + T_DAYS.map(function(d){ return '<option' + (p.day === d ? ' selected' : '') + '>' + d + '</option>'; }).join('') + '</select>'
        + '<select data-pt="' + i + '" aria-label="' + T_ORD[i] + ' best time"><option value="">Time</option>'
        + opts.map(function(t){ return '<option value="' + t + '"' + (p.time === t ? ' selected' : '') + '>' + tClock(t) + '</option>'; }).join('') + '</select>';
      box.appendChild(row);
    }
    $('tnote').value = (av && av.note) || '';
  }
  // Mouse or pen: press and drag to paint. Touch: tap each time (so the page still scrolls under a finger). Keyboard: Enter or Space.
  var tDown = false;
  $('tgrid').addEventListener('pointerdown', function(e){
    var b = e.target.closest && e.target.closest('.c'); if (!b || e.pointerType === 'touch') return;
    e.preventDefault(); tDown = true; tPaint = b.getAttribute('aria-pressed') !== 'true'; tSet(b, tPaint);
  });
  $('tgrid').addEventListener('pointermove', function(e){
    if (tPaint === null) return;
    var el = document.elementFromPoint(e.clientX, e.clientY), b = el && el.closest && el.closest('.c');
    if (b && $('tgrid').contains(b)) tSet(b, tPaint);
  });
  $('tgrid').addEventListener('click', function(e){
    var b = e.target.closest && e.target.closest('.c'); if (!b) return;
    if (tDown) { tDown = false; return; }      // already painted on pointerdown
    tSet(b, b.getAttribute('aria-pressed') !== 'true');
  });
  window.addEventListener('pointerup', function(){ tPaint = null; setTimeout(function(){ tDown = false; }, 0); });
  window.addEventListener('pointercancel', function(){ tPaint = null; });
  $('tclear').onclick = function(){ Array.prototype.forEach.call($('tgrid').querySelectorAll('.c[aria-pressed="true"]'), function(b){ tSet(b, false); }); };
  function tValue(){
    var pref = [];
    for (var i = 0; i < 3; i++) {
      var d = document.querySelector('[data-pd="' + i + '"]').value, t = document.querySelector('[data-pt="' + i + '"]').value;
      if (d && t) pref.push({ day: d, time: t });
    }
    return { cells: Object.keys(tCells).sort(), pref: pref, note: $('tnote').value.trim() };
  }
  var T_REASONS = { link: REASONS.link, note: 'The note is too long (300 characters at most).', too_many: 'The times were saved many times today. Please try again tomorrow or message me directly.', value: 'Something went wrong. Please reload the page.' };
  $('tsave').onclick = async function(){
    if (tSaving) return;
    var v = tValue(); $('terr').hidden = true; $('tsaved').hidden = true;
    tSaving = true; $('tsave').disabled = true;
    var r = await rpc('pb_save_avail', { p_token: token, p_avail: v });
    tSaving = false; $('tsave').disabled = false;
    var j = r.ok ? r.data : null;
    if (!j || !j.ok) { $('terr').textContent = j && T_REASONS[j.reason] ? T_REASONS[j.reason] : 'It could not be saved. Check the internet connection and try again.'; $('terr').hidden = false; return; }
    var n = v.cells.length, at = j.at ? new Date(j.at) : serverNow();
    $('tsaved').textContent = 'Saved, ' + longDate(at) + '. ' + (n || v.pref.length ? 'Thank you: I will use these when I plan the term.' : 'No times are marked now.');
    $('tsaved').hidden = false;
  };
  async function startTimes(){
    var r = await rpc('pb_avail_get', { p_token: token });
    var j = r.ok ? r.data : null;
    if (!j || !j.ok) return;                    // not set up yet (no migration) or not this link: the page stays as it was
    Array.prototype.forEach.call(document.querySelectorAll('.times .tn'), function(el){ el.textContent = info.name; });
    tDraw(j.avail);
    $('times').hidden = false; $('tlink').hidden = false;
    if (/(?:^#|&)times\b/.test(location.hash || '')) $('times').scrollIntoView({ block: 'start' });
  }

  async function start(){""", 'times-js')

rep("""    if (demo) return fn === 'pb_lesson_info'
      ? { ok: true, data: { name: 'Clara', lessons: [{ day: 'Monday', time: '16:00' }], minutes: 30, server_time: new Date().toISOString() } }
      : { ok: true, data: { ok: true, hours_before: Math.round((new Date(args.p_lesson_at) - Date.now()) / 36e4) / 10 } };""",
"""    if (demo) return fn === 'pb_lesson_info'
      ? { ok: true, data: { name: 'Clara', lessons: [{ day: 'Monday', time: '16:00' }], minutes: 30, server_time: new Date().toISOString() } }
      : fn === 'pb_avail_get' ? { ok: true, data: { ok: true, from: 'none', avail: { cells: ['Tuesday 16:00', 'Tuesday 16:30', 'Thursday 15:30', 'Thursday 16:00'], pref: [{ day: 'Thursday', time: '15:30' }], note: '' } } }
      : fn === 'pb_save_avail' ? { ok: true, data: { ok: true, at: new Date().toISOString() } }
      : { ok: true, data: { ok: true, hours_before: Math.round((new Date(args.p_lesson_at) - Date.now()) / 36e4) / 10 } };""", 'demo')

rep("""    $('main').hidden = false; drawLessons();
  }""", """    $('main').hidden = false; drawLessons();
    startTimes();
  }""", 'start')

for old, new, tag in R:
    n = src.count(old)
    if n != 1: sys.exit('patch %s: found %d times' % (tag, n))
    src = src.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print('ok', len(R), 'replacements')
