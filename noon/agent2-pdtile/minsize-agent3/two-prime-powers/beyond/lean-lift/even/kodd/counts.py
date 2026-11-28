"""Adds up the counters of the test outputs (one line per counter, summed over the runs named on the command line)."""
import sys, re, collections
tot = collections.Counter(); per = {}
for f in sys.argv[1:]:
    for line in open(f):
        m = re.match(r"  (.+): (\d+)$", line.rstrip())
        if m: tot[m.group(1)] += int(m.group(2)); per.setdefault(m.group(1), []).append(int(m.group(2)))
        if line.startswith("FAILURES"): tot["FAILURES (sum)"] += int(line.split()[1]); per.setdefault("FAILURES (sum)", []).append(int(line.split()[1]))
for k in sorted(tot): print(f"{k}: {tot[k]}   (by run: {per[k]})")
from fractions import Fraction as Fr
best = {}
for f in sys.argv[1:]:
    for line in open(f):
        m = re.match(r"  largest K_other in shape (\w+): (\d+)(?:/(\d+))? = [0-9.]+ at (.*)$", line.rstrip())
        if m:
            v = Fr(int(m.group(2)), int(m.group(3) or 1))
            if v > best.get(m.group(1), (Fr(-1),))[0]: best[m.group(1)] = (v, m.group(4), f)
for k in sorted(best): print(f"largest K_other in shape {k} over these runs: {best[k][0]} = {float(best[k][0]):.6f} at {best[k][1]} ({best[k][2]})")
