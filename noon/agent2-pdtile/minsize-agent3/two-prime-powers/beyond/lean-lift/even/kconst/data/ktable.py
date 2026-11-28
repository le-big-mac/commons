"""Reads ktype outputs and prints, for each modulus and type at 3, the largest contribution found over the sizes r in the files."""
import sys, re
from fractions import Fraction
best = {}
for fn in sys.argv[1:]:
    cur = None
    for line in open(fn):
        m = re.match(r"n = (\d+) r = (\d+) type at 3: (\w+)", line)
        if m: cur = (int(m.group(1)), m.group(3)); r = int(m.group(2)); best.setdefault(cur, {}).setdefault('sizes', set()).add(r); continue
        m = re.match(r"\s+max of (.*?): (\S+) = ", line)
        if m and cur:
            k = m.group(1); x = Fraction(m.group(2)); b = best[cur]
            if x > b.get(k, (Fraction(-1), None))[0]: b[k] = (x, r)
for (n, t) in sorted(best):
    b = best[(n, t)]; sizes = sorted(b.pop('sizes'))
    print(f"Z_{n}, sizes {sizes}, type {t}: " + "; ".join(f"{k}: {x} (r = {r})" for k, (x, r) in b.items()))
