# rz1c.py -- referee z20ba: the assertions of rz1.py on classes of twenty whose split level is 2: a multiset of the families
# 'ny', 'rand' or 'bx' on a modulus n with one 3 is carried to Z_(3n): the class modulo 3 becomes 3*(class) modulo 9, the
# residues modulo n/3 stay.  (So all elements are congruent modulo 3 and the 3-split (16,2,2) is at 9.)
# usage: rz1c.py FAMILY seed count tmax
import sys, time, random
from rz1 import check, fam_ny, fam_rand, fam_bx, crt
from zcore import split
fam = sys.argv[1]; seed = int(sys.argv[2]); cnt = int(sys.argv[3]); tmax = float(sys.argv[4])
rng = random.Random(seed); gen = {'ny': fam_ny, 'rand': fam_rand, 'bx': fam_bx}[fam]
t0 = time.time(); tot = []; k = 0
while k < cnt and time.time() - t0 < tmax:
    g = gen(rng)
    if g is None: continue
    n, C = g
    if n % 9 == 0: continue
    m = n // 3
    C2 = [crt([3 * (b % 3), b % m], [9, m]) for b in C]
    j1, classes = split(3 * n, C2)
    if j1 != 2 or tuple(len(c) for c in classes) != (16, 2, 2): continue
    k += 1
    tot.append(check(f"{fam}-level2-{seed}-{k}", 3 * n, C2, sys.stdout))
print(f"SUMMARY {fam} at split level 2, seed {seed}: multisets {len(tot)}; with Y not empty {sum(1 for r in tot if r['nY'])}; largest |Y| {max(r['nY'] for r in tot)}; "
      f"largest |Z| {max(r['nZ'] for r in tot)}; multisets with a signing of Y in N'(C) {sum(1 for r in tot if r['yN'])}, such signings in all {sum(r['yN'] for r in tot)}; "
      f"multisets with two signings over one eta {sum(1 for r in tot if r['two'])}; largest |N'(A)|+|Exc(A)| {max(r['sA'] for r in tot)}; largest |Exc| {max(r['exc'] for r in tot)}; "
      f"multisets with a failed assertion {sum(1 for r in tot if r['fails'])}; {time.time()-t0:.0f}s", flush=True)
