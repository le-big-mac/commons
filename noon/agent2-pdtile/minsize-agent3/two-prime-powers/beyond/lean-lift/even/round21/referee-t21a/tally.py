# Sums the statistic lines ("  key: number") of the outputs of chkm.py given on the command line; "max ..." lines by maximum.
import sys
from collections import Counter

tot = Counter()
heads = []
for name in sys.argv[1:]:
    for line in open(name):
        line = line.rstrip("\n")
        if line.startswith("seed"):
            heads.append(name + ": " + line)
            continue
        if not line.startswith("  ") or ": " not in line:
            continue
        key, val = line.strip().rsplit(": ", 1)
        if "different structures" in key or ";" in val:
            continue
        try:
            v = int(val)
        except ValueError:
            continue
        if key.startswith("max"):
            tot[key] = max(tot[key], v)
        else:
            tot[key] += v
for h in heads:
    print(h)
print("files:", len(sys.argv) - 1)
for k in sorted(tot):
    print("  %s: %d" % (k, tot[k]))
