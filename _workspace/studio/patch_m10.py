#!/usr/bin/env python3
"""Studio M10 (her 30 Dec 17:09): a new regular time (a "from this week on" change, as Confirm makes) is coloured
"New time" only on its first lesson; from the next week it looks like any other lesson. One-week moves stay "Moved"."""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit("expected %d, found %d: %r" % (count, n, old[:90]))
    s = s.replace(old, new)

rep('''  moved:   { bg: "#fff4cc", line: "#c99a06", ink: "#5f4700", word: "Moved" },''',
    '''  moved:   { bg: "#fff4cc", line: "#c99a06", ink: "#5f4700", word: "Moved" },
  newtime: { bg: "#e2effa", line: "#2f6fb0", ink: "#1e4f80", word: "New time" },   // Studio M10: the first lesson at a new regular time''')
rep('''      const st = closed && !(w && w.st === "anyway") ? "holiday" : w && w.st === "cant" ? "cant" : moved ? "moved" : closed ? "anyway" : "";
      out.push({ student: s, slotIdx: slot, kind: "regular", day, date, time, dur: sxDur(s, weekKey, slot),''',
    '''      // Studio M10: a new regular time (from a week on): "New time" on its first lesson that is not a closed day, then plain
      let first = "";
      if (moved && ov.fromWeek && !o[wkKey] && FEE_DAYS.includes(ov.day)) {
        const d = new Date(ov.fromWeek + "T12:00:00"); d.setDate(d.getDate() + ((FEE_DAYS.indexOf(ov.day) + 6) % 7));
        for (let i = 0; i < 30 && (sxClosed(studio, ymdLocal(d)) || stOutTerm(studio, ymdLocal(d))); i++) d.setDate(d.getDate() + 7);
        first = ymdLocal(d);
      }
      const settled = !!first && date > first;
      const st0 = closed && !(w && w.st === "anyway") ? "holiday" : w && w.st === "cant" ? "cant" : moved ? "moved" : closed ? "anyway" : "";
      const st = st0 === "moved" && first ? (date === first ? "newtime" : settled ? "" : st0) : st0;
      out.push({ student: s, slotIdx: slot, kind: "regular", day, date, time, dur: sxDur(s, weekKey, slot), newFirst: first,''')
rep('''        isOverridden: moved, skipped: !!(ov && ov.skip), fortnightly,''',
    '''        isOverridden: moved && !settled, skipped: !!(ov && ov.skip), fortnightly,''')
rep('''    const fromDay      = slot.isOverridden
      ? (weekOverrides[overrideKey]?.day  || origDay)
      : (slot.student[slotIdx===2 ? "lessonDay2"  : "lessonDay"]  || origDay);
    const fromTime     = slot.isOverridden
      ? (weekOverrides[overrideKey]?.time || "09:00")
      : (slot.student[slotIdx===2 ? "lessonTime2" : "lessonTime"] || "09:00");''', '''    const fromDay      = slot.day || origDay;   // Studio M10: the time the slot shows (a new regular time included)
    const fromTime     = slot.time || "09:00";''')
rep('''                            const fromD = slot.isOverridden ? weekOverrides[slot.overrideKey]?.day  : s[slot.slotIdx===2?"lessonDay2":"lessonDay"];
                            const fromT = slot.isOverridden ? weekOverrides[slot.overrideKey]?.time : (s[slot.slotIdx===2?"lessonTime2":"lessonTime"] || "09:00");''', '''                            const fromD = slot.day, fromT = slot.time || "09:00";   // Studio M10''')
open(dst, "w", encoding="utf-8").write(s)
print("ok", len(s))
