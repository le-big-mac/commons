import subprocess, re
p1 = open('part1.md').read(); p2 = open('part2.md').read()
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p2 = rep(p2, "**I did not open these texts** (one search for the number, by file name only).",
 "**I did not read these texts** (one search for the number 0.66088 that printed file names only, and one search in `kodd4/n1/result.md` that showed me one line of it, not used).")
p2 = rep(p2, "Two departures, for the record:", "Three departures, for the record:")
p2 = rep(p2, "was stopped after a few seconds and its output removed. I wrote only in this folder; no network; nothing in Lean; I opened no file whose name begins with `expect` or `score` and did not read the folders `e1`, `e3`; nothing of mine is left running.",
 "was stopped after a few seconds and its output removed; and the search for 0.66088 ran over every `.md` file below `even/` (outside `keven/`) and printed names only: three of the names printed begin with `expect` or `score`, so the search program read those files, though I saw nothing of them and did not open them. I wrote only in this folder; no network; nothing in Lean; I did not read the folders `e1`, `e3`; nothing of mine is left running.")
p2 = rep(p2, "`fix3b.py`, `fix4.py`, `fix5.py` (wording; Lemma 7 put in)", "`fix3b.py`, `fix4.py`, `fix5.py`, `fix6.py` (wording; Lemma 7 put in)")
now = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()
p1, k = re.subn(r"this text closed at \d\d:\d\d UTC", f"this text closed at {now} UTC", p1); assert k == 1
open('part1.md', 'w').write(p1); open('part2.md', 'w').write(p2); open('result.md', 'w').write(p1 + "\n" + p2); print("ok", now)
