#!/usr/bin/env python3
"""Remove the typed-in lesson schedule (first names with lesson days and times, typed in
on 26 Apr 2026) from every old version of the files that held it, in the whole git history.

Why: the GitHub repository is public. The list left the live files on 23 Dec 2026
(4c5a4be, teacher-dashboard.html and its review copy) and in June (1bccbd5,
import-schedule.html), but old commits still hold it.

What it changes: only the lines that look like
    { name:"...", lessonDay:"...", lessonTime:"...", ... }
in the old versions of the three files below. Every other file, every commit message,
author and date stays the same. Today's files are untouched (the newest tree is checked
to be identical). The commit ids change from the first commit on.

Run from the repository folder (Python 3.8+ and git; no extra packages):

    python3 _workspace/history-clean-1229/clean_history.py            # dry run: builds refs/clean/*, checks, changes nothing else
    python3 _workspace/history-clean-1229/clean_history.py --apply    # builds, checks, moves the local branches, force-pushes main

--apply stops before changing anything if: the working tree has staged changes, a branch
moved while it ran, the cleaned newest tree differs, or any cleaned version still holds a line.
The push uses --force-with-lease, so it refuses if GitHub's main is not what this clone last saw.
"""
import re, subprocess, sys

PATHS = [
    "teacher-dashboard.html",
    "_workspace/chapter-review/g476/x/files/teacher-dashboard.html",
    "import-schedule.html",
]
LINE = re.compile(rb'^[ \t]*\{[ \t]*name:[ \t]*"[^"\n]*",[ \t]*lessonDay:[ \t]*"[^"\n]*",[ \t]*lessonTime:[ \t]*"[^"\n]*".*\n?', re.M)
BRANCHES = ["main", "backup-main-20260920", "push-batch"]


def git(*a, inp=None, ok=(0,)):
    p = subprocess.run(["git", *a], input=inp, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode not in ok:
        sys.exit("git " + " ".join(a[:3]) + " failed:\n" + p.stderr.decode("utf-8", "replace"))
    return p.stdout


def rev(r):
    out = git("rev-parse", "--verify", "-q", r, ok=(0, 1)).strip().decode()
    return out or None


def main():
    apply = "--apply" in sys.argv
    if git("rev-parse", "--is-inside-work-tree").strip() != b"true":
        sys.exit("Run this inside the Piano Butler folder.")
    branches = [b for b in BRANCHES if rev("refs/heads/" + b)]
    before = {b: rev("refs/heads/" + b) for b in branches}
    print("Branches:", ", ".join(b + " " + before[b][:7] for b in branches))

    # 1. every version of the three files, and a cleaned copy of each one that holds the list
    raw = git("log", "-m", "--format=", "--raw", "--no-abbrev", *["refs/heads/" + b for b in branches], "--", *PATHS)
    blobs = set()
    for ln in raw.splitlines():
        f = ln.split()
        if len(f) >= 5 and ln.startswith(b":"):
            for s in (f[2], f[3]):
                if s.strip(b"0"):
                    blobs.add(s.decode())
    swap, removed = {}, 0
    for b in sorted(blobs):
        data = git("cat-file", "blob", b)
        n = len(LINE.findall(data))
        if n:
            new = LINE.sub(b"", data)
            swap[b] = git("hash-object", "-w", "--stdin", inp=new).strip().decode()
            removed += n
    print("Versions of the three files:", len(blobs), "| holding the list:", len(swap), "| lines taken out:", removed)
    if not swap:
        print("Nothing to clean."); return

    # 2. the whole history as a stream that names blobs by id (no file contents), with those ids swapped
    stream = git("-c", "core.ignorecase=false", "fast-export", "--no-data", "--signed-tags=strip", "--tag-of-filtered-object=drop",
                 *["refs/heads/" + b for b in branches])
    out, i, n = [], 0, len(stream)
    mline = re.compile(rb"^M ([0-7]{6}) ([0-9a-f]{40}) (.*)$")
    hits = 0
    while i < n:
        j = stream.find(b"\n", i)
        if j < 0:
            j = n
        ln = stream[i:j]
        i = j + 1
        if ln.startswith(b"data "):
            size = int(ln[5:])
            out.append(ln + b"\n" + stream[i:i + size])
            i += size
            continue
        m = mline.match(ln)
        if m and m.group(2).decode() in swap:
            ln = b"M " + m.group(1) + b" " + swap[m.group(2).decode()].encode() + b" " + m.group(3)
            hits += 1
        elif ln.startswith(b"commit refs/heads/") or ln.startswith(b"reset refs/heads/"):
            ln = ln.replace(b" refs/heads/", b" refs/clean/", 1)
        out.append(ln)
    print("File changes repointed:", hits)
    git("-c", "core.ignorecase=false", "fast-import", "--quiet", "--force", inp=b"\n".join(out) + b"\n")

    # 3. checks
    bad = []
    for b in branches:
        c = rev("refs/clean/" + b)
        if not c:
            bad.append(b + ": no cleaned branch"); continue
        if b == "main" and rev(c + "^{tree}") != rev(before[b] + "^{tree}"):
            bad.append(b + ": newest files differ")
        other = [x for x in git("-c", "core.ignorecase=false", "diff", "--name-only", before[b], c).decode("utf-8", "replace").splitlines() if x not in PATHS]
        if other:   # the two old backup branches end before the list left, so only the three files may differ there
            bad.append(b + ": other files differ: " + ", ".join(other[:5]))
        if git("rev-list", "--count", c).strip() != git("rev-list", "--count", before[b]).strip():
            bad.append(b + ": number of commits differs")
    left = 0
    raw2 = git("log", "-m", "--format=", "--raw", "--no-abbrev", *["refs/clean/" + b for b in branches], "--", *PATHS)
    seen = set()
    for ln in raw2.splitlines():
        f = ln.split()
        if len(f) >= 5 and ln.startswith(b":"):
            for s in (f[2], f[3]):
                s = s.decode()
                if s.strip("0") and s not in seen:
                    seen.add(s)
                    if LINE.search(git("cat-file", "blob", s)):
                        left += 1
    if left:
        bad.append(str(left) + " cleaned versions still hold a line")
    for b in branches:
        print("  " + b + ": " + before[b][:7] + " -> " + rev("refs/clean/" + b)[:7])
    if bad:
        sys.exit("STOPPED, nothing else changed:\n  " + "\n  ".join(bad))
    print("Checks: newest files identical, same number of commits, no list line left in any version.")

    if not apply:
        print("Dry run only. Nothing else changed. Run again with --apply to switch and push.")
        return

    # 4. switch the local branches (only if none moved meanwhile), then push main
    if git("diff", "--cached", "--name-only").strip():
        sys.exit("STOPPED: something is staged (another window is committing). Run again in a minute.")
    for b in branches:
        git("update-ref", "-m", "clean history 1229", "refs/heads/" + b, rev("refs/clean/" + b), before[b])
    remote_main = rev("refs/remotes/origin/main")
    print("Local branches switched. Pushing main to GitHub...")
    p = subprocess.run(["git", "push", "--force-with-lease=main:" + (remote_main or ""), "origin", "main"])
    if p.returncode:
        sys.exit("The push did not go through. Local branches are switched; run: git push --force-with-lease origin main")
    git("fetch", "origin", ok=(0, 1, 128))
    print("Done. GitHub's main now has the cleaned history.")


if __name__ == "__main__":
    main()
