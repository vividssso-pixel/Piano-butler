import sys
src,dst=sys.argv[1],sys.argv[2]; s=open(src,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
# best times: any minute (her 29 Dec 18:13: lessons can start at :10 or :15)
rep(""".prow select{flex:1;min-width:0;font:inherit;font-size:14px;border:1.5px solid var(--line);border-radius:10px;padding:8px;background:#fff;color:var(--ink)}""",
    """.prow select,.prow input{flex:1;min-width:0;font:inherit;font-size:14px;border:1.5px solid var(--line);border-radius:10px;padding:8px;background:#fff;color:var(--ink)}""")
rep("""        + '<select data-pt="' + i + '" aria-label="' + T_ORD[i] + ' best time"><option value="">Time</option>'
        + opts.map(function(t){ return '<option value="' + t + '"' + (p.time === t ? ' selected' : '') + '>' + tClock(t) + '</option>'; }).join('') + '</select>';""",
    """        + '<input type="time" step="300" data-pt="' + i + '" aria-label="' + T_ORD[i] + ' best time (any minute)" value="' + (/^\\d{2}:\\d{2}$/.test(p.time || '') ? p.time : '') + '">';""")
# From when: the term's number with its first day (Term 1 · Thu 28 Jan)
rep("""    terms.forEach(function(t){ var b = document.createElement('button'); b.type = 'button'; b.setAttribute('data-from', t.start);
      var c = new Date(t.start + 'T12:00:00Z'); b.textContent = (t.name || t.label ? (t.name || t.label) + ' · ' : 'Term from ') + DAYS[c.getUTCDay()] + ' ' + c.getUTCDate() + ' ' + MONTHS[c.getUTCMonth()];""",
    """    var all = (info && info.off && Array.isArray(info.off.terms) ? info.off.terms : []).filter(function(t){ return t && YMD.test(t.start); }).map(function(t){ return t.start; }).sort();
    var termNo = function(st){ var y = st.slice(0, 4); return all.filter(function(x){ return x.slice(0, 4) === y && x <= st; }).length; };   // the 1st, 2nd... term starting in that year
    terms.forEach(function(t){ var b = document.createElement('button'); b.type = 'button'; b.setAttribute('data-from', t.start);
      var c = new Date(t.start + 'T12:00:00Z'); b.textContent = (t.name || t.label ? (t.name || t.label) : 'Term ' + termNo(t.start)) + ' · ' + DAYS[c.getUTCDay()] + ' ' + c.getUTCDate() + ' ' + MONTHS[c.getUTCMonth()];""")
open(dst,"w",encoding="utf-8").write(s); print("ok")
