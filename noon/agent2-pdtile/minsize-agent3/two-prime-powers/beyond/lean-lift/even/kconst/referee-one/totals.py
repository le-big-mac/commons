# Adds up the report lines of the test outputs (exh_*.out, st_*.out) of this folder.
import re, glob, sys
from fractions import Fraction as Fr

files = sorted(glob.glob("exh_*.out") + glob.glob("st_*.out"))
tot = {}
ndec = 0
nfail_lines = 0
heads = []
pat = re.compile(r"^  (.+?)\s+cases\s+(\d+)\s+positive\s+(\d+)\s+equal\s+(\d+)\s+FAIL (\d+)\s+largest value/bound (\S+)")
for f in files:
    lines = open(f).read().split("\n")
    if not lines or not lines[0].strip():
        continue
    heads.append("%s: %s" % (f, lines[0][:200]))
    done = False
    for ln in lines:
        m = re.match(r"^decorations: (\d+)", ln)
        if m:
            ndec += int(m.group(1))
        m = pat.match(ln)
        if m:
            name = m.group(1).strip()
            t = tot.setdefault(name, [0, 0, 0, 0, Fr(0)])
            t[0] += int(m.group(2))
            t[1] += int(m.group(3))
            t[2] += int(m.group(4))
            t[3] += int(m.group(5))
            if m.group(6) != '-':
                t[4] = max(t[4], Fr(m.group(6)))
        m = re.match(r"^  FAILURES: (\d+)", ln)
        if m:
            nfail_lines += int(m.group(1))
            done = True
    if not done:
        heads.append("   (no final line in %s: the run did not finish)" % f)
print("files: %d" % len(files))
for h in heads:
    print("  " + h)
print("decorations in all runs (counted once per run; the runs overlap a little): %d" % ndec)
print("failures in all runs: %d" % nfail_lines)
print("%-70s %10s %9s %8s %5s  %s" % ("check", "cases", "positive", "equal", "FAIL", "largest value/bound"))
for name in sorted(tot):
    t = tot[name]
    print("%-70s %10d %9d %8d %5d  %s" % (name, t[0], t[1], t[2], t[3], ("%s = %.4f" % (t[4], float(t[4]))) if t[1] else "-"))
