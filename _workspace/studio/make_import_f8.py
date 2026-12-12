#!/usr/bin/env python3
# Studio F8 (her 12 Dec 14:23-14:30): from her own sheet (a CSV kept in private-studio/, never committed) write
#   private-studio/import-students-2027.sql  - she runs it herself in Supabase's SQL editor
#   private-studio/import-preview.md         - per day, the lessons in time order, and the overlaps as written
# This script holds no student data. CSV columns: name,day,time_as_written,ampm,duration_min,rate_per_lesson,pay,notes
#   - two rows with the same name = one student with two weekly lessons (the first row is slot 1, the second slot 2)
#   - a row with no day = a student with no lesson time yet (extra.noSlot)
#   - pay B = bank transfer, C = cash, blank = not set
# The SQL finds her teacher id as the one account that owns the existing student named by --anchor, and stops when it
# finds none or more than one; an existing student with the same exact name (same teacher) is UPDATED, never doubled;
# it stops if a name matches two existing students. Safe to run twice. Run the dashboard's Studio F8 first (noSlot).
# python3 make_import_f8.py <students.csv> <out-dir> --anchor "<existing student's exact name>" [--start 2027-01-28]
import csv, json, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument('csv'); ap.add_argument('out'); ap.add_argument('--anchor', required=True); ap.add_argument('--start', default='2027-01-28')
a = ap.parse_args()
rows = list(csv.DictReader(open(a.csv, encoding='utf-8-sig')))
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
def t24(t, ap_):
    if not t: return ''
    h, m = map(int, t.split(':')); ap_ = (ap_ or '').strip().upper()
    if ap_ not in ('AM', 'PM'): sys.exit('am/pm not settled for a row: stop and ask her (' + repr(ap_) + ')')
    if not (1 <= h <= 12 and 0 <= m < 60): sys.exit('bad time ' + t)
    h = h % 12 + (12 if ap_ == 'PM' else 0)
    return '%02d:%02d' % (h, m)
studs, order = {}, []
for r in rows:
    n = r['name'].strip()
    if not n: continue
    day = r['day'].strip()
    if day and day not in DAYS: sys.exit('bad day ' + day)
    slot = {'day': day, 'time': t24(r['time_as_written'].strip(), r['ampm']) if day else '', 'dur': int(r['duration_min'] or 45),
            'rate': float(r['rate_per_lesson']) if r['rate_per_lesson'].strip() else None, 'pay': r['pay'].strip().upper()}
    if n not in studs: studs[n] = []; order.append(n)
    studs[n].append(slot)
for n in order:
    if len(studs[n]) > 2: sys.exit('more than two rows for one name')
    if len(studs[n]) == 2 and not all(s['day'] for s in studs[n]): sys.exit('two rows for one name but one has no day')
    if len({s['pay'] for s in studs[n]}) > 1: sys.exit('two rows for one name with different pay')
q = lambda v: "'" + str(v).replace("'", "''") + "'"
num = lambda x: ('%g' % x) if x is not None else None
PAY = {'B': 'transfer', 'C': 'cash', '': None}
out = ['-- PRIVATE (private-studio/, not in git). Her students for 2027, from her own sheet (12 Dec 2026).',
       '-- Run in Supabase: SQL editor, paste, Run. Safe to run twice. Run it AFTER the dashboard change "Studio F8" is live',
       '-- (it reads extra.noSlot; before that, a student without a lesson time would show on Monday 4 pm).',
       '-- It stops, changing nothing, if it cannot find exactly one teacher account owning the existing student ' + q(a.anchor) + ',',
       '-- or if a name matches more than one of your existing students.',
       'do $$', 'declare', '  t uuid; n int; ins int := 0; upd int := 0;', 'begin',
       "  if (select data_type from information_schema.columns where table_schema='public' and table_name='students' and column_name='extra') is distinct from 'text' then",
       "    raise exception 'students.extra is not a text column: stopped, nothing changed'; end if;",
       '  select count(distinct user_id) into n from public.students where name = %s;' % q(a.anchor),
       "  if n <> 1 then raise exception 'Expected one teacher account owning %%, found %%: stopped, nothing changed', %s, n; end if;" % q(a.anchor),
       '  select distinct user_id into t from public.students where name = %s;' % q(a.anchor),
       '  select count(*) into n from (select name from public.students where user_id = t and name in (%s) group by name having count(*) > 1) x;' % ', '.join(q(n_) for n_ in order),
       "  if n > 0 then raise exception 'A name matches % of your existing students more than once: stopped, nothing changed', n; end if;"]
for n in order:
    s1 = studs[n][0]; s2 = studs[n][1] if len(studs[n]) == 2 else None
    pay = PAY.get(s1['pay']);
    if s1['pay'] not in PAY: sys.exit('bad pay ' + s1['pay'])
    noslot = not s1['day']
    set_ = {'fee': s1['rate'], 'lessonsPerWeek': 2 if s2 else 1}
    drop = []
    if pay: set_['payBy'] = pay
    else: drop.append('payBy')
    if s2:
        set_['fee2'] = s2['rate']; set_['lessonDuration2'] = s2['dur']; set_['customDuration2'] = s2['dur'] not in (30, 45, 60)
    else: drop += ['fee2']
    set_['customDuration'] = s1['dur'] not in (30, 45, 60)
    if noslot: set_['noSlot'] = True
    else: drop.append('noSlot')
    if set_['fee'] is None: del set_['fee']
    js = json.dumps(set_, separators=(',', ':'))
    newx = json.dumps(dict(set_, startDate=a.start), separators=(',', ':'))
    d1, tm1 = (s1['day'], s1['time']) if not noslot else ('Monday', '16:00')
    d2 = q(s2['day']) if s2 else 'null'; tm2 = q(s2['time']) if s2 else 'null'
    dropx = ''.join(' - ' + q(k) for k in drop)
    out += ['  if exists (select 1 from public.students where user_id = t and name = %s) then' % q(n),
            '    update public.students set lesson_day = %s, lesson_time = %s, lesson_dur = %d, lesson_day2 = %s, lesson_time2 = %s,' % (q(d1), q(tm1), s1['dur'], d2, tm2),
            "      extra = ((coalesce(nullif(extra, ''), '{}')::jsonb%s) || %s::jsonb)::text where user_id = t and name = %s; upd := upd + 1;" % (dropx, q(js), q(n)),
            '  else',
            "    insert into public.students (user_id, name, grade, track, plan_months, start_phase, lesson_day, lesson_time, lesson_dur, lesson_day2, lesson_time2, extra)",
            "      values (t, %s, '', 'general', 3, 'foundation', %s, %s, %d, %s, %s, (%s::jsonb)::text); ins := ins + 1;" % (q(n), q(d1), q(tm1), s1['dur'], d2, tm2, q(newx)),
            '  end if;']
out += ["  raise notice 'Done: %% added, %% updated (%% people in the sheet)', ins, upd, %d;" % len(order), 'end $$;', '']
open(a.out + '/import-students-2027.sql', 'w', encoding='utf-8').write('\n'.join(out))
# preview
toMin = lambda t: int(t[:2]) * 60 + int(t[3:])
fmt = lambda m: '%d:%02d %s' % ((m // 60 - 1) % 12 + 1, m % 60, 'am' if m < 720 else 'pm')
L = ['# Import preview (PRIVATE: private-studio/, not in git)', '', 'From her sheet, 12 Dec 2026. Times read with the sheet\'s am/pm column. %d people, %d weekly lessons, %d without a lesson time yet.' %
     (len(order), sum(len([s for s in studs[n] if s['day']]) for n in order), sum(1 for n in order if not studs[n][0]['day'])), '']
lessons = [(s['day'], toMin(s['time']), s['dur'], n, i + 1, s['rate']) for n in order for i, s in enumerate(studs[n]) if s['day']]
overlaps = []
for d in DAYS:
    ls = sorted([x for x in lessons if x[0] == d], key=lambda x: x[1])
    if not ls: continue
    L += ['## ' + d, '', '| Start | End | Student | Min | Rate |', '|---|---|---|---|---|']
    for x in ls: L.append('| %s | %s | %s%s | %d | %s |' % (fmt(x[1]), fmt(x[1] + x[2]), x[3], ' (2nd lesson)' if x[4] == 2 else '', x[2], ('$%g' % x[5]) if x[5] is not None else ''))
    for i in range(len(ls)):
        for j in range(i + 1, len(ls)):
            A, B = ls[i], ls[j]
            if B[1] < A[1] + A[2]: overlaps.append((d, A, B, A[1] + A[2] - B[1]))
    L.append('')
L += ['## No lesson time yet', ''] + ['- ' + n for n in order if not studs[n][0]['day']] + ['']
L += ['## Overlaps as written (%d)' % len(overlaps), '', 'Left as written; move them in the Schedule tab after the import.', '']
L += ['%d. %s: %s %s-%s and %s %s-%s (%d min)' % (k + 1, d, A[3], fmt(A[1]), fmt(A[1] + A[2]), B[3], fmt(B[1]), fmt(B[1] + B[2]), m) for k, (d, A, B, m) in enumerate(overlaps)]
open(a.out + '/import-preview.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('people', len(order), 'lessons', len(lessons), 'no time', sum(1 for n in order if not studs[n][0]['day']), 'overlaps', len(overlaps))
