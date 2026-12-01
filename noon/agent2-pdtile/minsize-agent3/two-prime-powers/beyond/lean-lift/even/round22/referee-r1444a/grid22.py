# Referee's grid (for E): a class C of fourteen elements (given on Z_m) tripled into the class 0 modulo 3 of Z_{3m},
# with Y = one element four times (class 1 modulo 3) and Z = one element four times (class 2 modulo 3), over the
# unordered pairs of residues of the two elements modulo the part of 3m prime to 3 (the count is symmetric in the two
# residues, and the 3-part of a constant class does not enter).  MODE "same5": only pairs congruent modulo 5.
# usage: grid22.py M "c1 c2 ... c14" MODE SECONDS LABEL
import sys, time
from zz14lib import *
from row22chk import check

m = int(sys.argv[1]); C = [int(x) for x in sys.argv[2].split()]; mode = sys.argv[3]; budget = float(sys.argv[4]); lab = sys.argv[5]
n = 3 * m
k3 = v3(n); n0 = n // 3 ** k3
C3 = [3 * x % n for x in C]
def el(cls, r):
    # congruent to cls modulo 3^k3 and to r modulo n0
    for x in range(cls, n, 3 ** k3):
        if x % n0 == r:
            return x
t0 = time.time()
done = 0
for ra in range(n0):
    for rb in range(ra, n0):
        if mode == "same5" and (ra - rb) % 5:
            continue
        if time.time() - t0 > budget:
            print("STOPPED by the clock before the pair", ra, rb, flush=True)
            sys.exit(0)
        a = el(1, ra); b = el(2, rb)
        r = check(C3 + [a] * 4 + [b] * 4, n, "%s grid %d %d" % (lab, ra, rb))
        done += 1
        print(r, flush=True)
print("DONE", lab, done, "multisets", round(time.time() - t0), "seconds", flush=True)
