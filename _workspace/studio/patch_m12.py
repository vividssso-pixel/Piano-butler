#!/usr/bin/env python3
"""Studio M12 (her 1 Jan 2027 "1234 오케이"):
 2. Fees: "Not sent yet" and the "Not sent" filter count the same thing: invoices that still need sending
    (a family is one invoice; not a test student; a fee and at least one lesson).
 3. The Week on a phone: seven days fit, names on two lines instead of cut.
 + the Week's "New time": a Sunday lesson's first week was counted a week late (Sunday opens the dashboard's week). Exact-once."""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit("expected %d, found %d: %r" % (count, n, old[:90]))
    s = s.replace(old, new)

# 2. one count
rep('''      st: f.paid ? "paid" : f.sent || part ? "sent" : "not", tone:''', '''      need: ready && !f.paid && !f.sent && !part,   // Studio M12: an invoice still to send
      st: f.paid ? "paid" : f.sent || part ? "sent" : "not", tone:''')
rep('''      st: paid ? "paid" : sent ? "sent" : "not", tone: paid ? "paid" : overdue ? "overdue" : sent ? "sent" : "not",
      word: paid ? "Paid" : overdue ? "Overdue" : sent ? "Sent" : "Not sent" });''', '''      need: !paid && !sent && !s.test && c.fee > 0 && c.lessons > 0,   // Studio M12: an invoice still to send
      st: paid ? "paid" : sent ? "sent" : "not", tone: paid ? "paid" : overdue ? "overdue" : sent ? "sent" : "not",
      word: paid ? "Paid" : overdue ? "Overdue" : sent ? "Sent" : c.fee > 0 && c.lessons > 0 ? "Not sent" : "Nothing to send" });''')
rep('''  const n = { all: items.length, not: 0, sent: 0, paid: 0 }; items.forEach(x => { n[x.st]++; });''',
    '''  const n = { all: items.length, not: 0, sent: 0, paid: 0 }; items.forEach(x => { if (x.st !== "not") n[x.st]++; else if (x.need) n.not++; });   // Studio M12''')
rep('''  const shown = items.filter(x => filter === "all" || x.st === filter);''', '''  const shown = items.filter(x => filter === "all" || (filter === "not" ? x.need : x.st === filter));   // Studio M12: only invoices still to send''')
rep('''        <span>Not sent yet <b>{real.filter(r => !r.c.inv.sentAt && !r.c.inv.paidAt && r.c.lessons > 0).length}</b></span>''',
    '''        <span>Invoices not sent yet <b data-testid="fees-notsent">{byMonth ? tItems.filter(x => x.need).length : real.filter(r => !r.c.inv.sentAt && !r.c.inv.paidAt && r.c.lessons > 0 && r.c.fee > 0).length}</b></span>''')

# + Sunday: the dashboard's week (key = Monday) runs Sunday (key - 1) to Saturday
rep('''        const d = new Date(ov.fromWeek + "T12:00:00"); d.setDate(d.getDate() + ((FEE_DAYS.indexOf(ov.day) + 6) % 7));''',
    '''        const d = new Date(ov.fromWeek + "T12:00:00"); d.setDate(d.getDate() - 1 + ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"].indexOf(ov.day));   // Studio M12: Sunday opens the week''')
# 3. the Week on a phone: all seven days in the width (a CSS variable sets the column minimum; names wrap)
rep('''        <div style={{minWidth: TIME_COL + 7 * 120}}>''', '''        <div className="wk-inner" style={{minWidth: "calc(" + TIME_COL + "px + 7 * var(--wk-col, 120px))"}}>''')
rep('''                flex:1, minWidth:120, textAlign:"center", padding:"10px 4px 9px",''', '''                flex:1, minWidth:"var(--wk-col, 120px)", textAlign:"center", padding:"10px 4px 9px",''')
rep('''              flex:1, position:"relative", height:gridH, minWidth:120,''', '''              flex:1, position:"relative", height:gridH, minWidth:"var(--wk-col, 120px)",''')
rep('''<span style={{display:"block", fontSize:11, color:"#6d6f9c", marginTop:2}}>{count ?''', '''<span className="wk-count" style={{display:"block", fontSize:11, color:"#6d6f9c", marginTop:2}}>{count ?''')
rep('''                        whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",
                        flex:1, lineHeight:"1.2"}}>''', '''                        whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",
                        flex:1, lineHeight:"1.2"}} className="wk-name">''')
rep('''                        <button
                          title="Reschedule"''', '''                        <button className="wk-edit"
                          title="Reschedule"''')
rep('''                      <span style={{fontSize:"10px",color:(isOffWeek||s.paused)?"#9b9cbd":"#6d6f9c",
                        fontWeight:600,whiteSpace:"nowrap",flexShrink:0,lineHeight:"1.2"}}>''', '''                      <span className="wk-time" style={{fontSize:"10px",color:(isOffWeek||s.paused)?"#9b9cbd":"#6d6f9c",
                        fontWeight:600,whiteSpace:"nowrap",flexShrink:0,lineHeight:"1.2"}}>''')
rep('''  @media (max-width: 640px) { [data-testid=sched-parts]''', '''  @media (max-width: 640px) {   /* Studio M12: the whole week in a phone's width */
    [data-testid=week-scroll] { --wk-col: 0px; }
    [data-testid=week-scroll] [data-day-head] { padding: 6px 0 5px !important; }
    [data-testid=week-scroll] [data-day-head] > span:first-child { font-size: 10px !important; }
    [data-testid=week-scroll] [data-day-head] > span:nth-child(2) { font-size: 15px !important; }
    [data-testid=week-scroll] .wk-count, [data-testid=week-scroll] .wk-edit, [data-testid=week-scroll] .skip-btn { display: none !important; }
    [data-testid=week-scroll] [data-slot] { left: 1px !important; right: 1px !important; padding: 2px 3px !important; border-left-width: 2px !important; }
    [data-testid=week-scroll] .wk-name { white-space: normal !important; overflow-wrap: anywhere; font-size: 9.5px !important; line-height: 1.1 !important; text-overflow: clip !important; }
    [data-testid=week-scroll] .wk-time { font-size: 8.5px !important; white-space: normal !important; }
  }
  @media (max-width: 640px) { [data-testid=sched-parts]''')
open(dst, "w", encoding="utf-8").write(s)
print("ok", len(s))
