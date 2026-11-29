"""Adds up the outputs of shape_e2.py and prints the largest K_same met by case; binomials for the exhaustive part of T3."""
import glob, re
from fractions import Fraction as Fr
from math import comb
tot = 0; cnt = {}; best = {}; files = sorted(glob.glob("shape-*.out"))
for f in files:
    for line in open(f):
        m = re.match(r"seed (\d+) : (\d+) decorations, (\d+) failures", line)
        if m: tot += int(m.group(2)); print(f, line.strip()); continue
        m = re.match(r"   (.+?)\s{2,}(\d+)$", line.rstrip())
        if m and " on Z_" not in line: cnt[m.group(1).strip()] = cnt.get(m.group(1).strip(), 0) + int(m.group(2)); continue
        m = re.match(r"   (.+?)\s{2,}(\d+(?:/\d+)?)\s+= ([\d.]+)  on (Z_\d+): (.*)$", line.rstrip())
        if m:
            k = m.group(1).strip(); v = Fr(m.group(2))
            if k not in best or v > best[k][0]: best[k] = (v, m.group(4), m.group(5))
print("files:", len(files), " decorations in all:", tot, " lines with FAIL:", sum(l.count("FAIL") for f in files for l in open(f)))
for k in sorted(cnt): print(f"   {k:55s} {cnt[k]}")
print("largest K_same met, by case, over all runs:")
for k in sorted(best): print(f"   {k:28s} {str(best[k][0]):12s} = {float(best[k][0]):.6f}  on {best[k][1]}: {best[k][2]}")
print("T3 exhaustive part: three elements", sum(comb(L + 1, 2) for L in (9, 15, 27, 45)), " five elements", sum(comb(L + 3, 4) for L in (9, 15, 27, 45)))
