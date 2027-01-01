import sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("""  function nextLessons(from){
    var out = [], base = syd(from); skipped = [];""","""  function nextLessons(from){
    var out = [], base = syd(from); skipped = [];
    // Phase R (her 1 Jan 2027): the server sends each real lesson date, with the teacher's moves and one-offs.
    // Without phase R (no 'sessions') the usual day and time below are used, as before.
    if (Array.isArray(info.sessions)) {
      var end = from.getTime() + 60 * 864e5;
      info.sessions.forEach(function(x){
        if (!x || typeof x !== 'object') return;
        var dm = /^(\\d{4})-(\\d{2})-(\\d{2})$/.exec(x.date || ''), hm = /^(\\d{1,2}):(\\d{2})/.exec(typeof x.time === 'string' ? x.time : '');
        if (!dm || !hm) return;
        var t = sydInstant(+dm[1], +dm[2], +dm[3], +hm[1], +hm[2]);
        if (t <= from || t.getTime() > end) return;
        var why = dayOff(x.date);
        if (why) skipped.push({ t: t, why: why }); else out.push(t);
      });
    } else""")
rep("""    (Array.isArray(info.lessons) ? info.lessons : []).forEach(function(l){""","""    (Array.isArray(info.lessons) ? info.lessons : []).forEach(function(l){   // (before phase R)""")
open(dst,"w",encoding="utf-8").write(s); print("ok")
