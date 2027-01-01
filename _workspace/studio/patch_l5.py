#!/usr/bin/env python3
"""Studio M13 (her 1 Jan 2027): the parents' page lists lessons in the school holidays too; only closed ranges and
Settings days are left out (the server's pb_day_off after phase S says the same). Usage: patch_l5.py <in> <out>"""
import sys
src = open(sys.argv[1], encoding="utf-8").read()
def rep(old, new, label):
    global src
    n = src.count(old)
    if n != 1: sys.exit(f"{label}: expected 1 match, found {n}")
    src = src.replace(old, new)
rep("""  // why a day has no lesson ('' when it has one): a closed range, a Settings day, or a day on or after the first
  // term's first day that is in no term (Studio phase K; the dashboard's stOffWhy and the server's pb_day_off).""",
    """  // why a day has no lesson ('' when it has one): a closed range or a Settings day (Studio phase K; since M13 / phase S
  // the school holidays between terms are lessons, as on the dashboard and in the server's pb_day_off).""", "comment")
rep("""    if (terms.length && ymd >= terms.map(function(t){ return t.start; }).sort()[0] && !terms.some(function(t){ return ymd >= t.start && ymd <= t.end; })) return 'Holidays';
""", "", "holidays rule")
open(sys.argv[2], "w", encoding="utf-8").write(src); print("ok")
