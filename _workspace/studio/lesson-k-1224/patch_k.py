import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b):
    global s
    n = s.count(a)
    assert n == 1, (n, a[:70])
    s = s.replace(a, b)
# 1 CSS: the closed-days note
rep(".lessons{display:grid;gap:10px}",
    ".lessons{display:grid;gap:10px}\n.offnote{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 14px;font-size:14px;color:var(--soft);margin:0 0 10px}\n.offnote b{color:var(--ink)}")
# 2 the note's place
rep('<div class="lessons" id="lessons"></div>\n</div>',
    '<div class="offnote" id="offnote" hidden></div>\n<div class="lessons" id="lessons"></div>\n</div>')
# 3 header comment
rep("     lesson.html#demo shows sample data and sends nothing.",
    "     lesson.html#demo shows sample data and sends nothing.\n     Phase K (24 Dec 2026, migrations/2026-12-24_phaseK_lesson-info-closed-days.sql): pb_lesson_info also sends `off`\n     (terms, days with no lesson, closed ranges); days with no lesson are left out of the list and named above it.\n     Without phase K (no `off`) the page works as before.")
# 4 demo data
rep("{ name: 'Clara', lessons: [{ day: 'Monday', time: '16:00' }, null], minutes: 30, server_time: new Date().toISOString() }",
    "{ name: 'Clara', lessons: [{ day: 'Monday', time: '16:00' }, null], minutes: 30, server_time: new Date().toISOString(), off: demoOff() }")
# 5 the rule (same as the dashboard's stOffWhy and the server's pb_day_off) + nextLessons
rep("  function nextLessons(from){\n    var out = [], base = syd(from);",
"""  // the demo's closed range: the 2nd and 3rd weeks from today
  function demoOff(){ var p = syd(new Date()), f = function(k){ return ymdUTC(new Date(Date.UTC(p.y, p.mo - 1, p.d + k))); };
    return { terms: [], days: [], closed: [{ from: f(8), to: f(21), label: 'Christmas break' }] }; }
  function ymdUTC(c){ return c.getUTCFullYear() + '-' + String(c.getUTCMonth() + 1).padStart(2, '0') + '-' + String(c.getUTCDate()).padStart(2, '0'); }
  var YMD = /^\\d{4}-\\d{2}-\\d{2}$/;
  // why a day has no lesson ('' when it has one): a closed range, a Settings day, or a day on or after the first
  // term's first day that is in no term (Studio phase K; the dashboard's stOffWhy and the server's pb_day_off).
  function dayOff(ymd){
    var off = info && info.off; if (!off || typeof off !== 'object') return '';
    var cl = Array.isArray(off.closed) ? off.closed : [], days = Array.isArray(off.days) ? off.days : [], terms = (Array.isArray(off.terms) ? off.terms : []).filter(function(t){ return t && YMD.test(t.start) && YMD.test(t.end); });
    for (var i = 0; i < cl.length; i++) { var c = cl[i]; if (c && YMD.test(c.from) && ymd >= c.from && ymd <= (YMD.test(c.to) ? c.to : c.from)) return c.label || 'Studio closed'; }
    if (days.indexOf(ymd) >= 0) return 'No lesson';
    if (terms.length && ymd >= terms.map(function(t){ return t.start; }).sort()[0] && !terms.some(function(t){ return ymd >= t.start && ymd <= t.end; })) return 'Holidays';
    return '';
  }
  var skipped = [];   // usual lessons left out because the studio is closed: [{ t, why }]
  function nextLessons(from){
    var out = [], base = syd(from); skipped = [];""")
rep("""      for (var k = 0; k < 21; k++) {
        var cal = new Date(Date.UTC(base.y, base.mo - 1, base.d + k));
        if (cal.getUTCDay() !== wd) continue;
        var t = sydInstant(cal.getUTCFullYear(), cal.getUTCMonth() + 1, cal.getUTCDate(), +hm[1], +hm[2]);
        if (t > from) out.push(t);
      }""",
"""      // 60 days ahead, as far as the server takes a request
      for (var k = 0; k < 60; k++) {
        var cal = new Date(Date.UTC(base.y, base.mo - 1, base.d + k));
        if (cal.getUTCDay() !== wd) continue;
        var t = sydInstant(cal.getUTCFullYear(), cal.getUTCMonth() + 1, cal.getUTCDate(), +hm[1], +hm[2]);
        if (t <= from) continue;
        var why = dayOff(ymdUTC(cal));
        if (why) skipped.push({ t: t, why: why }); else out.push(t);
      }""")
rep("""    out.sort(function(a, b){ return a - b; });
    return out.slice(0, SHOW);
  }""",
"""    out.sort(function(a, b){ return a - b; });
    out = out.slice(0, SHOW);
    // name only the closed days before the last lesson shown (or all, when no lesson is left in the 60 days)
    var last = out.length ? out[out.length - 1] : null;
    skipped = skipped.filter(function(x){ return !last || x.t < last; }).sort(function(a, b){ return a.t - b.t; });
    return out;
  }
  function dayDate(t){ var p = syd(t); return DAYS[p.wd] + ' ' + p.d + ' ' + MONTHS[p.mo - 1]; }
  function drawOff(){
    var el = $('offnote'), groups = [];
    // one line per run: the same reason with no lesson between (Easter Monday and Anzac Day stay two lines)
    skipped.forEach(function(x){ var g = groups[groups.length - 1];
      if (g && g.why === x.why && !lessons.some(function(t){ return t > g.b && t < x.t; })) g.b = x.t; else groups.push({ why: x.why, a: x.t, b: x.t }); });
    if (!groups.length) { el.hidden = true; el.innerHTML = ''; return; }
    el.innerHTML = groups.map(function(g){ return '<b>' + esc(g.why) + '</b>: no lesson ' + (+g.a === +g.b ? 'on ' + dayDate(g.a) : 'from ' + dayDate(g.a) + ' to ' + dayDate(g.b)) + '.'; }).join('<br>');
    el.hidden = false;
  }""")
# 6 draw it with the lessons
rep("    var box = $('lessons'); box.innerHTML = '';\n    if (!lessons.length) { box.innerHTML = '<p class=\"sub\">No usual lesson time is set for this link yet. Please message me directly.</p>'; return; }",
    "    var box = $('lessons'); box.innerHTML = ''; drawOff();\n    if (!lessons.length) { box.innerHTML = skipped.length ? '<p class=\"sub\">No lessons in the next 60 days.</p>' : '<p class=\"sub\">No usual lesson time is set for this link yet. Please message me directly.</p>'; return; }")
# 7 server's new reason
rep("    not_a_lesson: 'That is not one of the usual lesson times any more. Please reload the page.',",
    "    not_a_lesson: 'That is not one of the usual lesson times any more. Please reload the page.',\n    closed: 'There is no lesson on that day: the studio is closed. Please reload the page.',")
open(dst, 'w', encoding='utf-8').write(s)
print('ok')
