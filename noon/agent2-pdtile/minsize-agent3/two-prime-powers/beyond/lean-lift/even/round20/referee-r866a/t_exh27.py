# t_exh27.py PART -- Lemma L8 (and S8 as it stands) on ALL multisets of eight elements of Z_27 that contain 0
# (every multiset up to translation), in two parts: PART 0: the second element is 0, 1 or 2; PART 1: it is 3 or more.
import sys, time
from itertools import combinations_with_replacement as cwr
import exact3 as ex, chk

part = int(sys.argv[1])
t0 = time.time()
n = 27
c = 0
nO = 0
two = 0
firsts = range(0, 3) if part == 0 else range(3, 27)
for f in firsts:
    for rest in cwr(range(f, n), 6):
        K = [0, f] + list(rest)
        c += 1
        a = chk.check8(K, n)
        if a['O']:
            nO += 1
            if len(set(a['lev'].values())) > 1:
                two += 1
    print("second element %d done: %d multisets, failures %d, seconds %.0f" % (f, c, len(chk.FAIL), time.time() - t0), flush=True)
print("Z_27, 8 elements, part %d: %d multisets containing 0, %d with O nonempty, %d with two levels" % (part, c, nO, two))
print("largest values met:")
for name in sorted(chk.MET):
    print("   ", name, "=", chk.MET[name])
print("FAILURES:", len(chk.FAIL))
for f in chk.FAIL[:40]:
    print("   ", f)
