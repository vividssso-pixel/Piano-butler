# Studio L1, dashboard side: messages, invoice policy line and the requests inbox follow her CURRENT policy
# (2 days' notice) until PB_NEW_POLICY_FROM (same date as lesson.html's NEW_POLICY_FROM), then the 2027 policy.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
i = s.index('const LESSON_LINK_MSG = (url) =>'); j = s.index('\n', i)
old_msg = s[i:j]
s = s[:i] + '''// Studio L1 (her 28 Dec): her current policy (2 days' notice) until this Sydney date 'YYYY-MM-DD'; from it the 2027 policy.
// Keep it the same as NEW_POLICY_FROM in lesson.html.
const PB_NEW_POLICY_FROM = "";
const pbNewPol = () => /^\\d{4}-\\d{2}-\\d{2}$/.test(PB_NEW_POLICY_FROM) && todayStr() >= PB_NEW_POLICY_FROM;
const LESSON_LINK_MSG_2027 = ''' + old_msg[len('const LESSON_LINK_MSG = '):] + '''
const LESSON_LINK_MSG = (url) => pbNewPol() ? LESSON_LINK_MSG_2027(url) : "Hi! For lesson changes or cancellations, please use this link instead of texting:\\n" + url + "\\nPlease tell me at least 2 days (48 hours) before the lesson: then we can arrange another time or an online lesson. It shows the studio policy and keeps a record for both of us.";''' + s[j:]
rep('''It explains the studio policy every time (no make-ups; online at the usual time instead) and the request lands on your Today tab.''',
    '''It explains the studio policy every time ({pbNewPol() ? "no make-ups; online at the usual time instead" : "2 days' notice: another time or online; under 2 days the full fee, no make-up"}) and the request lands on your Today tab.''')
rep('''    + (link ? "\\nIf " + first + " can't come to a lesson, it can be online at the usual time: " + link : "");''',
    '''    + (link ? (pbNewPol() ? "\\nIf " + first + " can't come to a lesson, it can be online at the usual time: " : "\\nLesson changes and cancellations (2 days' notice): ") + link : "");''')
rep('''A lesson your child misses is not made up, refunded or carried over; instead it can be online at the usual time (ask through your lesson link by 2 hours before), and every term has one studio class for all students.''',
    '''' + (pbNewPol() ? 'A lesson your child misses is not made up, refunded or carried over; instead it can be online at the usual time (ask through your lesson link by 2 hours before), and every term has one studio class for all students.' : 'Changes and cancellations need 2 days’ notice (48 hours): then another time or an online lesson is arranged. With less notice the full lesson fee applies and there is no make-up lesson; it can still be online at the usual time.') + ' ''')
# inbox
rep('''const isDone = r.status === "done", late = r.kind === "online" && +r.hours_before < 2;''',
    '''const isDone = r.status === "done", np = pbNewPol(), late = np ? r.kind === "online" && +r.hours_before < 2 : !r.in_time;''')
rep('''{late ? "Under 2 hours" : r.kind === "online" ? "Online" : "No make-up"}''',
    '''{np ? (late ? "Under 2 hours" : r.kind === "online" ? "Online" : "No make-up") : (late ? "Under 2 days" : "In time")}''')
rep('''{r.kind === "online" ? (late ? " · under 2 hours’ notice: message them if it can still be online" : " · send the video link") : r.kind === "move" ? " · times change only from a new term (2027 policy)" : " · not made up, refunded or carried over; send the home plan"}''',
    '''{np ? (r.kind === "online" ? (late ? " · under 2 hours’ notice: message them if it can still be online" : " · send the video link") : r.kind === "move" ? " · times change only from a new term (2027 policy)" : " · not made up, refunded or carried over; send the home plan")
                  : (r.kind === "online" ? " · send the video link" : late ? " · under 2 days: full fee, no make-up (online still possible)" : r.kind === "move" ? " · offer another time (their times are in the note)" : " · offer another time or online")}''')
open(dst, 'w', encoding='utf-8').write(s); print('ok')
