# totals over the saved rtest outputs, by kind
import re, sys, glob
from fractions import Fraction as Fr
files = ["out_exh.txt", "out_s11exh.txt", "out_s11rand11.txt", "out_s11rand21.txt", "out_rand12.txt", "out_s11comp31b.txt", "out_s11comp32.txt"]
tot = {}; best = {}; per = {}
for fn in files:
    for line in open(fn):
        m = re.match(r"\s+(.*?): (\d+)\s*$", line)
        if m and not line.strip().startswith("largest"):
            tot[m.group(1)] = tot.get(m.group(1), 0) + int(m.group(2)); per.setdefault(m.group(1), []).append((fn, int(m.group(2))))
        m = re.match(r"\s+largest K_other in shape (\w+): (\S+) = (\S+)\s+L = (\d+) D = (.*)$", line)
        if m:
            v = Fr(m.group(2))
            if m.group(1) not in best or v > best[m.group(1)][0]: best[m.group(1)] = (v, m.group(4), m.group(5).strip(), fn)
print("files:", files)
for k in sorted(tot): print(f"{k}: {tot[k]}   by run: {[n for _, n in per[k]]}")
for s in sorted(best): print(f"largest K_other in shape {s}: {best[s][0]} = {float(best[s][0]):.6f} on Z_{best[s][1]} {best[s][2]} ({best[s][3]})")
