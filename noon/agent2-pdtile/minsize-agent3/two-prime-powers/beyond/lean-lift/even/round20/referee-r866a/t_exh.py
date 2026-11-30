# t_exh.py -- Fact 3, Lemma L6, Lemma L8 (and K6, S8 as they stand) on ALL multisets (up to translation: those containing 0)
# of three, six and eight elements on small moduli.
import sys, time
from itertools import combinations_with_replacement as cwr
import exact3 as ex, chk

t0 = time.time()
jobs = [(9, 3), (27, 3), (15, 3), (21, 3), (45, 3), (63, 3), (81, 3), (9, 6), (9, 8), (15, 6), (21, 6), (27, 6), (15, 8)]
for n, m in jobs:
    c = 0
    nO = 0
    for rest in cwr(range(n), m - 1):
        K = [0] + list(rest)
        c += 1
        if m == 3:
            chk.check3(K, n)
        elif m == 6:
            a = chk.check6(K, n)
            nO += bool(a['O'])
        else:
            a = chk.check8(K, n)
            nO += bool(a['O'])
    print("Z_%d, %d elements: %d multisets containing 0, %d with O nonempty, failures so far %d, seconds %.0f"
          % (n, m, c, nO, len(chk.FAIL), time.time() - t0), flush=True)
print("largest values met:")
for name in sorted(chk.MET):
    print("   ", name, "=", chk.MET[name])
print("FAILURES:", len(chk.FAIL))
for f in chk.FAIL[:40]:
    print("   ", f)
