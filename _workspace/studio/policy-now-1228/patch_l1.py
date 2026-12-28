# Studio L1 (her 28 Dec 21:20-21:23): lesson.html shows her CURRENT policy (2 days' notice: change, cancel or online)
# until NEW_POLICY_FROM, a Sydney date she sets; from that day the 2027 policy (no make-up; online by 2 hours).
# The current policy's words and answers are the page of b59534c (5 Dec), her "1. 응". The server already
# decides "in time" at 48 hours and takes 'move' (phase F, K): no migration.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)

rep('<div class="policy"><b>Studio policy</b><ul>\n  <li>Your lesson time',
    '''<div class="policy" id="polOld"><b>Studio policy</b><ul>
  <li>Changes and cancellations need <strong>2 days’ notice (48 hours)</strong>.</li>
  <li>With 2 days’ notice: we arrange another time or an online lesson.</li>
  <li>Less than 2 days: the full lesson fee applies and there is no make-up lesson. You can still have the lesson <strong>online at the usual time</strong>.</li>
</ul></div>

<div class="policy" id="polNew" hidden><b>Studio policy</b><ul>
  <li>Your lesson time''')
rep('''    <button type="button" class="opt" id="o-online" aria-pressed="false"><b>Have it online at the usual time</b><span>Same day and time, by video call.</span></button>
    <button type="button" class="opt" id="o-miss"''',
    '''    <button type="button" class="opt" id="o-online" aria-pressed="false"><b>Have it online at the usual time</b><span>Same day and time, by video call.</span></button>
    <button type="button" class="opt" id="o-move" aria-pressed="false"><b>Change the time</b><span>We can’t come at the usual time.</span></button>
    <button type="button" class="opt" id="o-miss"''')
rep("  var KINDS = ['online','miss'];\n  var token = '', info = null, skew = 0, notice = 2 /* hours: online at the usual time */,",
    """  // The 2027 policy (no make-up; online by 2 hours) starts on this Sydney date, 'YYYY-MM-DD'. Empty: her current policy
  // (2 days' notice: another time or online; under 2 days full fee, no make-up). Her 28 Dec: change it next year, after notice.
  var NEW_POLICY_FROM = '';
  var NEWPOL = false;   // set in start() from the server's clock
  var KINDS = ['online','move','miss'];
  var token = '', info = null, skew = 0, notice = 48 /* hours */,""")
# lesson list line
rep("""      var ok = hoursLeft(t) >= notice, p = syd(t);
      var b = document.createElement('button');""", """      var ok = hoursLeft(t) >= notice, p = syd(t);
      var b = document.createElement('button');""")
rep("""        + '<span class="t"><b>' + clock(p) + ' · ' + esc(info.minutes) + ' min</b><span>' + (ok ? 'Online possible: ask by ' + longDate(deadline(t)) : 'Starts in less than 2 hours') + '</span></span>'
        + (ok ? '' : '<span class="tag late">Under 2 hours</span>');""",
    """        + '<span class="t"><b>' + clock(p) + ' · ' + esc(info.minutes) + ' min</b><span>' + (NEWPOL ? (ok ? 'Online possible: ask by ' + longDate(deadline(t)) : 'Starts in less than 2 hours')
            : (ok ? 'Changes possible until ' + longDate(deadline(t)) : 'Less than 2 days away')) + '</span></span>'
        + (NEWPOL ? (ok ? '' : '<span class="tag late">Under 2 hours</span>') : '<span class="tag ' + (ok ? 'ok' : 'late') + '">' + (ok ? '2 days’ notice' : 'Under 2 days') + '</span>');""")
# answers
rep("""    var t = lessons[pick], ok = hoursLeft(t) >= notice, when = longDate(t), html;
    if (choice === 'online' && ok) {""", """    var t = lessons[pick], ok = hoursLeft(t) >= notice, when = longDate(t), html;
    if (!NEWPOL) return drawChoiceOld(t, ok, when);
    if (choice === 'online' && ok) {""")
rep("""  KINDS.forEach(function(k){ $('o-' + k).onclick = function(){ choice = k; drawChoice(); }; });""",
    """  // her current policy: the answers of 5 Dec (b59534c)
  function drawChoiceOld(t, ok, when){
    var a = $('answer'), f = $('form'), html;
    if (choice === 'online') {
      html = '<h3>Online at the usual time</h3><p>Your lesson on ' + when + ' will be online. The video link will be sent before the lesson.</p><p>The lesson fee is the same as usual.</p>';
      a.className = 'answer ok';
    } else if (ok) {
      html = choice === 'move'
        ? '<h3>That’s in time</h3><p>You are giving 2 days’ notice or more, so we can look for another time this week or next, or have it online.</p><p>Tell me the times that suit you below. I will confirm one.</p>'
        : '<h3>That’s in time</h3><p>You are giving 2 days’ notice or more. I will offer another time or an online lesson for ' + when + '.</p>';
      a.className = 'answer ok';
    } else {
      html = '<h3>This lesson is less than 2 days away</h3><p>As in the studio policy, the full lesson fee applies and there is no make-up lesson for ' + when + '.</p>'
        + '<p><strong>The lesson can still go ahead online at the usual time.</strong> Choose “Have it online” above if that works.</p>';
      a.className = 'answer late';
    }
    a.innerHTML = html; a.hidden = false; f.hidden = false;
    var moveOk = choice === 'move' && ok;
    $('noteLabel').textContent = moveOk ? 'Times that suit you' : 'Anything I should know? (optional)';
    $('note').placeholder = moveOk ? 'For example: Tuesday after 4, or Wednesday 5 pm.' : 'For example: ' + info.name + ' has a cold.';
    $('send').textContent = choice === 'online' ? 'Ask for an online lesson' : (ok ? 'Send' : (choice === 'miss' ? 'Tell the teacher we will miss it' : 'Send anyway'));
  }
  KINDS.forEach(function(k){ $('o-' + k).onclick = function(){ choice = k; drawChoice(); }; });""")
# result after sending
rep("""    var h = Math.floor(+j.hours_before), ok = +j.hours_before >= notice;
    var what = choice === 'online' ? 'Online at the usual time' : 'Will miss the lesson';
    var result = choice === 'online'""", """    var h = Math.floor(+j.hours_before), ok = NEWPOL ? +j.hours_before >= notice : !!j.in_time;
    var what = choice === 'online' ? 'Online at the usual time' : choice === 'move' ? 'Change the time' : 'Will miss the lesson';
    var result = !NEWPOL ? (choice === 'online' ? 'Online lesson at the usual time. Usual fee.'
        : ok ? 'In time (2 days’ notice or more). The teacher will offer another time or an online lesson.'
        : 'Less than 2 days’ notice. Full fee, no make-up. Online at the usual time is still possible.')
      : choice === 'online'""")
open(dst, 'w', encoding='utf-8').write(s); print('ok')
s = open(dst, encoding='utf-8').read()
rep("""    var st = Date.parse(info.server_time); if (!isNaN(st)) skew = st - Date.now();
    $('sname').textContent = info.name;""", """    var st = Date.parse(info.server_time); if (!isNaN(st)) skew = st - Date.now();
    // which policy: today's Sydney date against NEW_POLICY_FROM (?policy=new|old for a look before the day)
    var pq = /[?&]policy=(new|old)\\b/.exec(location.search || ''), sp = syd(serverNow());
    NEWPOL = pq ? pq[1] === 'new' : (YMD.test(NEW_POLICY_FROM) && ymdUTC(new Date(Date.UTC(sp.y, sp.mo - 1, sp.d))) >= NEW_POLICY_FROM);
    if (NEWPOL) { KINDS = ['online','miss']; notice = 2; $('o-move').hidden = true; $('polOld').hidden = true; $('polNew').hidden = false; }
    $('sname').textContent = info.name;""")
rep("      : { ok: true, data: { ok: true, hours_before: Math.round((new Date(args.p_lesson_at) - Date.now()) / 36e4) / 10 } };",
    "      : { ok: true, data: { ok: true, hours_before: Math.round((new Date(args.p_lesson_at) - Date.now()) / 36e4) / 10, in_time: new Date(args.p_lesson_at) - Date.now() >= 48 * 36e5 } };")
open(dst, 'w', encoding='utf-8').write(s); print('ok2')
