"""Sums of the tallies in the output files (so that no total is added by hand)."""
import re
import sys

pat = re.compile(r"kind (a=0|a>=1|a=m \(excluded\)): cases (\d+), with a bad signing (\d+), count > bound (\d+), "
                 r"count = bound (\d+), largest count/bound (\S+)")
grand = {}
for name in sys.argv[1:]:
    tot = {}
    ms = 0
    for line in open(name):
        m = pat.match(line)
        if m:
            k = m.group(1)
            v = [int(m.group(i)) for i in (2, 3, 4, 5)]
            tot[k] = [x + y for x, y in zip(tot.get(k, [0, 0, 0, 0]), v)]
            grand[k] = [x + y for x, y in zip(grand.get(k, [0, 0, 0, 0]), v)]
            tot.setdefault("ratios " + k, []).append(m.group(6))
        if line.startswith("multisets: "):
            ms += int(line.split()[1])
    print(name, "multisets", ms)
    for k in ("a=0", "a>=1", "a=m (excluded)"):
        if k in tot:
            c, p, f, e = tot[k]
            print(f"   {k}: cases {c}, with a bad signing {p}, count > bound {f}, count = bound {e}, "
                  f"largest ratios {sorted(set(tot['ratios ' + k]))}")
    grand["multisets"] = grand.get("multisets", 0) + ms
print("ALL FILES GIVEN: multisets", grand["multisets"])
for k in ("a=0", "a>=1", "a=m (excluded)"):
    c, p, f, e = grand[k]
    print(f"   {k}: cases {c}, with a bad signing {p}, count > bound {f}, count = bound {e}")
c0, c1 = grand["a=0"], grand["a>=1"]
print(f"   within the hypothesis (a < m): cases {c0[0] + c1[0]}, with a bad signing {c0[1] + c1[1]}, "
      f"count > bound {c0[2] + c1[2]}, count = bound {c0[3] + c1[3]}")
