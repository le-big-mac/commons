# add up the referee's runs by case
import re, sys, glob
from collections import Counter
tot = Counter(); best = {}; fails = 0; files = []
for fn in sorted(glob.glob("rtest-*.out")):
    if fn == "rtest-random-1.out": continue   # the 20-second trial
    files.append(fn)
    for line in open(fn):
        if line.startswith("FAIL"): fails += 1
        m = re.match(r"(\S+)\s+n=\s*(\d+)\s+maxK=(\S+)=([\d.]+)", line)
        if m:
            c = m.group(1); tot[c] += int(m.group(2))
            if c not in best or float(m.group(4)) > best[c][0]:
                arg = line.split("arg=")[-1].strip()
                best[c] = (float(m.group(4)), m.group(3), arg, fn)
print("files:", files, " FAIL lines:", fails)
for c in sorted(tot): print("%-14s %7d   largest K_same %s = %.6f  %s  (%s)" % (c, tot[c], best[c][1], best[c][0], best[c][2], best[c][3]))
print("all:", sum(tot.values()), " outside EE:", sum(v for c, v in tot.items() if c != "EE"))
