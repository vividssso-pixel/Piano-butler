#!/usr/bin/env python3
# Studio F7 (11 Dec 2026): what a studio-management tool does for a solo teacher, without new accounts or a database change.
#   - extra lines on an invoice (books, a discount), in the text, the PDF and the totals
#   - a CSV of the term's invoices for the accountant
#   - "Studio office" on Today: what needs sending or chasing now (invoices, reminders, overdue, missing details)
#   - lesson notes to the parent in one tap, from any lesson in the student's history
# Run from the repo root.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'teacher-dashboard.html'
s = open(p, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit('expected 1, found %d: %r' % (n, old[:90]))
    s = s.replace(old, new)

# 1. extras in the sums
rep('''  const fee = +s.fee || 0, sub = fee * lessons, gst = studio.gst ? sub * 0.1 : 0;
  return { term, inv, dates, credits, auto, lessons, fee, sub, gst, total: sub + gst,''',
    '''  const extras = (inv.extras || []).filter(x => x && x.label && +x.amount), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);
  const fee = +s.fee || 0, lessonSub = fee * lessons, sub = Math.max(0, lessonSub + extraSum), gst = studio.gst ? sub * 0.1 : 0;
  return { term, inv, dates, credits, auto, lessons, fee, lessonSub, extras, sub, gst, total: sub + gst,''')

# 2. extras in the message
rep('''  const sum = c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.sub) + (studio.gst ? " + GST " + feeMoney(c.gst) + " = " + feeMoney(c.total) : "");''',
    '''  const sum = c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.lessonSub)
    + c.extras.map(x => "\\n" + x.label + ": " + (+x.amount < 0 ? "-" : "") + feeMoney(Math.abs(+x.amount))).join("")
    + (c.extras.length ? "\\nSubtotal " + feeMoney(c.sub) : "") + (studio.gst ? " + GST " + feeMoney(c.gst) + " = " + feeMoney(c.total) : "");''')

# 3. extras on the printed invoice
rep('''+ '</small></td><td class="r">' + c.lessons + '</td><td class="r">' + feeMoney(c.fee) + '</td><td class="r">' + feeMoney(c.sub) + '</td></tr>'
    + (studio.gst ?''',
    '''+ '</small></td><td class="r">' + c.lessons + '</td><td class="r">' + feeMoney(c.fee) + '</td><td class="r">' + feeMoney(c.lessonSub) + '</td></tr>'
    + c.extras.map(x => '<tr><td>' + e(x.label) + '</td><td></td><td></td><td class="r">' + (+x.amount < 0 ? '-' : '') + feeMoney(Math.abs(+x.amount)) + '</td></tr>').join('')
    + (studio.gst ?''')

# 4. extras in the row: list, add, remove
rep('''            {!c.fee ? <p className="text-xs mt-2" style={{color:"#b8421f"}} data-testid="fee-need">Set the fee per lesson to make this invoice.</p> : null}''',
    '''            {c.extras.map((x, i) => (
              <div key={i} className="flex items-center gap-2 text-sm mt-1" style={{color:"#4a4d86"}} data-testid="fee-extra">
                <span>{x.label}</span><b>{+x.amount < 0 ? "-" : "+"}{feeMoney(Math.abs(+x.amount))}</b>
                <button className="text-xs underline" style={{color:"#9a9cc0"}} onClick={() => patchInv(s, { extras: (inv.extras || []).filter((_, j) => j !== i) })} aria-label={"Remove " + x.label}>remove</button>
              </div>
            ))}
            {!c.fee ? <p className="text-xs mt-2" style={{color:"#b8421f"}} data-testid="fee-need">Set the fee per lesson to make this invoice.</p> : null}''')
rep('''                  <option value="transfer">Pays by bank transfer</option><option value="cash">Pays in cash</option>
                </select>
              </div>''',
    '''                  <option value="transfer">Pays by bank transfer</option><option value="cash">Pays in cash</option>
                </select>
                <form className="flex flex-wrap items-center gap-2" style={{gridColumn:"1 / -1"}} data-testid="fee-extra-form"
                  onSubmit={e => { e.preventDefault(); const f = e.target, label = f.elements.label.value.trim(), amount = +f.elements.amount.value; if (!label || !amount) return; patchInv(s, { extras: (inv.extras || []).concat([{ label: label.slice(0, 60), amount }]) }); f.reset(); }}>
                  <span className="text-xs" style={{color:"#6d6f9c"}}>Extra line on this term’s invoice:</span>
                  <input name="label" className="input" style={{padding:"6px 10px",fontSize:13,width:170}} placeholder="Books, sibling discount…" aria-label="Extra line"/>
                  <input name="amount" type="number" step="0.01" className="input" style={{padding:"6px 10px",fontSize:13,width:96}} placeholder="25 or -20" aria-label="Amount (a minus for a discount)"/>
                  <button className="pb-act" type="submit" data-testid="fee-extra-add">Add</button>
                  <span className="text-xs" style={{color:"#9a9cc0"}}>{studio.gst ? "before GST; " : ""}a minus is a discount</span>
                </form>
              </div>''')

# 5. CSV for the accountant
rep('''  const bankMissing = !(studio.bsb && studio.account);
  return (
    <div data-testid="fees">''',
    '''  const bankMissing = !(studio.bsb && studio.account);
  const exportCsv = () => {
    const q = (v) => '"' + String(v == null ? "" : v).replace(/"/g, '""') + '"';
    const head = ["Invoice", "Student", "Parent", "Term", "Lessons", "Fee per lesson", "Extras", "Subtotal", "GST", "Total", "Sent", "Paid", "Paid by"];
    const lines = rows.filter(r => !r.s.test && r.c.fee > 0).map(({ s, c }) => [c.inv.no || "", s.name, s.payer || "", feeTermLabel(cur), c.lessons, c.fee.toFixed(2),
      c.extras.map(x => x.label + " " + (+x.amount).toFixed(2)).join("; "), c.sub.toFixed(2), c.gst.toFixed(2), c.total.toFixed(2), c.inv.sentAt || "", c.inv.paidAt || "", c.inv.paidAt ? (c.inv.paidBy === "cash" ? "cash" : "bank transfer") : ""].map(q).join(","));
    const url = URL.createObjectURL(new Blob(["\\ufeff" + [head.map(q).join(",")].concat(lines).join("\\r\\n")], { type: "text/csv" }));
    const a = document.createElement("a"); a.href = url; a.download = "clara-music-fees-" + cur + ".csv"; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 2000);
  };
  return (
    <div data-testid="fees">''')
rep('''        <span>Not sent yet <b>{real.filter(r => !r.c.inv.sentAt && !r.c.inv.paidAt).length}</b></span>
      </div>''',
    '''        <span>Not sent yet <b>{real.filter(r => !r.c.inv.sentAt && !r.c.inv.paidAt).length}</b></span>
        <button className="text-xs underline" style={{color:"#6d6f9c",marginLeft:"auto"}} onClick={exportCsv} data-testid="fees-csv">Download this term as a spreadsheet (CSV)</button>
      </div>''')

# 6. Studio office on Today, and lesson notes to the parent
OFFICE = r'''// Studio F7: what the office needs today, worked out from the Fees tab's own numbers. Nothing shows when nothing is due.
function StudioOffice({ students, logs, onOpenFees }) {
  const [studio, setStudio] = useState(null);
  useEffect(() => {
    _supabase.auth.getUser().then(({ data }) => { const m = data && data.user && data.user.user_metadata && data.user.user_metadata.studio; setStudio({ ...STUDIO_DEFAULT, ...(m || {}), terms: { ...STUDIO_DEFAULT.terms, ...((m && m.terms) || {}) } }); }, () => {});
  }, []);
  if (!studio) return null;
  const today = todayStr(), keys = Object.keys(studio.terms).sort();
  const cur = keys.find(k => studio.terms[k].end >= today); if (!cur) return null;
  const term = studio.terms[cur], days = Math.round((new Date(term.start + "T12:00:00") - new Date(today + "T12:00:00")) / 864e5);
  if (days > 35) return null;   // nothing to do yet: the term is more than five weeks away
  const rows = students.filter(s => !s.paused && !s.test).map(s => ({ s, c: feeCalc(s, cur, studio, logs) }));
  const names = (list) => list.slice(0, 6).map(r => firstNameOf(r.s.name)).join(", ") + (list.length > 6 ? " and " + (list.length - 6) + " more" : "");
  const noFee = rows.filter(r => !r.c.fee), noContact = rows.filter(r => r.c.fee && !r.s.mobile && !r.s.email);
  const toSend = rows.filter(r => r.c.fee && r.c.lessons > 0 && !r.c.inv.sentAt && !r.c.inv.paidAt);
  const unpaid = rows.filter(r => r.c.inv.sentAt && !r.c.inv.paidAt);
  const overdue = unpaid.filter(r => today > r.c.first), dueSoon = unpaid.filter(r => today <= r.c.first && Math.round((new Date(r.c.first + "T12:00:00") - new Date(today + "T12:00:00")) / 864e5) <= 3);
  const items = [];
  if (!(studio.bsb && studio.account)) items.push(["Add your bank details (they go on every invoice)", ""]);
  if (noFee.length) items.push(["Set the fee for " + noFee.length + " student" + (noFee.length === 1 ? "" : "s"), names(noFee)]);
  if (noContact.length) items.push(["Add a mobile or email for " + noContact.length, names(noContact)]);
  if (toSend.length && days <= 14) items.push([(days >= 0 ? "Send " : "Still to send: ") + toSend.length + " " + feeTermLabel(cur) + " invoice" + (toSend.length === 1 ? "" : "s"), names(toSend)]);
  if (dueSoon.length) items.push(["Remind " + dueSoon.length + ": fees due in 3 days or less", names(dueSoon)]);
  if (overdue.length) items.push([overdue.length + " overdue: lessons pause from the second week", names(overdue)]);
  if (!items.length) return null;
  return (
    <div className="card p-5 mb-6 fade-in" data-testid="office">
      <div className="flex items-center justify-between gap-3 mb-1">
        <h2 className="font-bold" style={{fontSize:15,color:"#26296b"}}>Studio office <span className="text-xs font-normal" style={{color:"#6d6f9c"}}>· {feeTermLabel(cur)} {days > 0 ? "starts in " + days + " day" + (days === 1 ? "" : "s") : "is on"}</span></h2>
        <button className="pb-act primary" onClick={onOpenFees} data-testid="office-open">Open Fees & notices</button>
      </div>
      {items.map(([t, d], i) => <div key={i} className="py-1.5 text-sm" style={{borderTop: i ? "1px solid #ecebf3" : "none", color:"#26296b"}} data-testid="office-item"><b>{t}</b>{d ? <span style={{color:"#6d6f9c"}}> · {d}</span> : null}</div>)}
    </div>
  );
}
// Studio F7: this lesson's notes to the parent, in her own Messages or Mail. Only what is written for the student goes
// (the pieces and "For the student"); her own notes stay with her.
function LogSend({ student, log }) {
  if (!log || noLesson(log) || (!student.mobile && !student.email)) return null;
  const hw = hwLines(log.homework).map(x => "- " + x.text), rep = String(log.repertoire || "").trim();
  if (!hw.length && !rep) return null;
  const first = firstNameOf(student.name);
  const text = "Hi" + (student.payer ? " " + firstNameOf(student.payer) : "") + ", here are " + first + "'s notes from the lesson on " + fmtShort(log.date) + "."
    + (rep ? "\nPieces: " + rep.replace(/\s*\n\s*/g, "; ") : "") + (hw.length ? "\nThis week:\n" + hw.join("\n") : "");
  const cls = "text-xs text-slate-400 hover:text-indigo-600 px-2 py-1 rounded-lg hover:bg-indigo-50";
  return <>
    {student.mobile ? <a className={cls} href={feeSms(student, text)} data-testid="log-text">Text parent</a> : null}
    {student.email ? <a className={cls} href={feeMail(student, first + "'s piano lesson, " + fmtShort(log.date), text)} data-testid="log-email">Email parent</a> : null}
  </>;
}

'''
rep('''/* ═══════════════════════════════════════════════════════════════════════════
   LESSON CHANGE REQUESTS (Studio F3, 5 Dec 2026;''', OFFICE + '''/* ═══════════════════════════════════════════════════════════════════════════
   LESSON CHANGE REQUESTS (Studio F3, 5 Dec 2026;''')
rep('''        {tab==="today" && (
          <RequestsInbox userId={userId}''', '''        {tab==="today" && <StudioOffice students={students} logs={logs} onOpenFees={() => setTab("fees")}/>}
        {tab==="today" && (
          <RequestsInbox userId={userId}''')
rep('''                  <button onClick={()=>onEditLog(log)} className="text-xs text-slate-400 hover:text-indigo-600 px-2 py-1 rounded-lg hover:bg-indigo-50">Edit</button>''',
    '''                  <LogSend student={student} log={log}/>
                  <button onClick={()=>onEditLog(log)} className="text-xs text-slate-400 hover:text-indigo-600 px-2 py-1 rounded-lg hover:bg-indigo-50">Edit</button>''')

open(p, 'w', encoding='utf-8').write(s)
print('ok')
