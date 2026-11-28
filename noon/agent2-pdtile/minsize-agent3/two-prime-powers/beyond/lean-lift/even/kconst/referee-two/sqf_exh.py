# Referee: exhaustive tests on a squarefree modulus L, all multisets without zeros of r elements, rmin <= r <= rmax.
# Tests, from the definitions (kcore.py):
#  - Lemma C2 for every composite d | L and every pair of primes q < r of d
#  - the one-prime lemma (i), (ii)
#  - Theorem B: the intermediate inequality K_same <= 1 + sum_p P(new at p, same) + sum_d P(C2 event at d, two largest primes)
#    and the final bound; the same for K_other
#  - the parity fact (all values at d have one parity)
#  - for L = 15: statement (M) of the text's section 8(b)
# usage: sqf_exh.py L rmin rmax
import sys, itertools, time
from fractions import Fraction as Fr
import numpy as np
from kcore import Mod, primes_of, multisets

L, rmin, rmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
mod = Mod(L)
P = mod.primes
assert all(L % (p * p) for p in P)
comp = [d for d in mod.divs if len(primes_of(d)) >= 2]
pairs = {d: list(itertools.combinations(primes_of(d), 2)) for d in comp}
e = {p: (Fr(17, 128) if p == 3 else Fr(1, 4 ** (p - 2))) for p in P}
f = {p: Fr(1, 2 ** (p - 2)) for p in P}
c2b = lambda q, r: Fr(1, 2 ** (q + r - 4))
Bsame = 1 + sum(e.values()) + sum(c2b(*primes_of(d)[-2:]) for d in comp)
Bother = sum(f.values()) + sum(c2b(*primes_of(d)[-2:]) for d in comp)
print("L", L, "Theorem B bounds: K_same <=", Bsame, float(Bsame), " K_other <=", Bother, float(Bother), flush=True)

t0 = time.time()
tot = 0
fails = []
stat = {}  # (d,q,r) -> [possible count, max share, times max]
maxK = Fr(0); argK = None; maxO = Fr(0); argO = None
maxratio_same = Fr(0); maxratio_other = Fr(0)
max_p_same = {p: Fr(0) for p in P}; max_p_other = {p: Fr(0) for p in P}
parity_viol = 0
M_noadm = 0; M_noadm_same_only = 0; M_examples = []
inter_fail = 0
for r in range(rmin, rmax + 1):
    n = 1 << r
    cnt_r = 0
    for D in multisets(range(1, L), r):
        cnt_r += 1
        ex, val = mod.values(D)
        v1 = val[1]
        # parity per divisor
        same = {}
        for d in mod.divs[1:]:
            if ex[d].any():
                par = (np.round(val[d][ex[d]]).astype(np.int64) - r) % 2
                if par.min() != par.max():
                    parity_viol += 1
                same[d] = (par[0] == 0)
        # one prime
        sum_same = Fr(1); sum_other = Fr(0)
        for p in P:
            if p in same:
                newp = int(np.count_nonzero(ex[p] & (val[p] != v1)))
                allp = int(np.count_nonzero(ex[p]))
                if same[p]:
                    s = Fr(newp, n)
                    if s > e[p]:
                        fails.append(("one-prime (i)", D, p, s))
                    if s > max_p_same[p]:
                        max_p_same[p] = s
                    sum_same += s
                else:
                    s = Fr(allp, n)
                    if s > f[p]:
                        fails.append(("one-prime (ii)", D, p, s))
                    if s > max_p_other[p]:
                        max_p_other[p] = s
                    # every existing value of the other parity differs from v_1
                    sum_other += s
        # composite
        for d in comp:
            if d not in same:
                continue
            for (q, rr) in pairs[d]:
                ev = ex[d] & ~(ex[d // q] & (val[d // q] == val[d])) & ~(ex[d // rr] & (val[d // rr] == val[d]))
                c = int(np.count_nonzero(ev))
                key = (d, q, rr)
                st = stat.setdefault(key, [0, Fr(0), 0])
                if c:
                    s = Fr(c, n)
                    st[0] += 1
                    if s > st[1]:
                        st[1] = s; st[2] = 1
                    elif s == st[1]:
                        st[2] += 1
                    if s > c2b(q, rr):
                        fails.append(("C2", D, key, s))
                    if (q, rr) == tuple(primes_of(d)[-2:]):
                        sum_same += s
                        sum_other += s
        ks, ko, per = mod.K(D, ex, val)
        if ks > sum_same or ko > sum_other:
            inter_fail += 1
            fails.append(("Theorem B intermediate", D, ks, sum_same, ko, sum_other))
        if ks > Bsame or ko > Bother:
            fails.append(("Theorem B", D, ks, ko))
        if ks > maxK:
            maxK = ks; argK = D
        if ko > maxO:
            maxO = ko; argO = D
        if L == 15:
            n3 = per[3]; n5 = per[5]; n15 = per[15]
            adm = False; adm_same = False
            for t3 in "so":
                for t5 in "so":
                    ok3s = (n3[0] <= e[3]) if t3 == "s" else (n3[0] == 0)
                    ok3o = (n3[1] <= f[3]) if t3 == "o" else (n3[1] == 0)
                    ok5s = (n5[0] <= e[5]) if t5 == "s" else (n5[0] == 0)
                    ok5o = (n5[1] <= f[5]) if t5 == "o" else (n5[1] == 0)
                    b15s = {"ss": e[3] * e[5], "oo": f[3] * f[5]}.get(t3 + t5, Fr(0))
                    b15o = {"so": e[3] * f[5], "os": f[3] * e[5]}.get(t3 + t5, Fr(0))
                    oks = ok3s and ok5s and n15[0] <= b15s
                    oko = ok3o and ok5o and n15[1] <= b15o
                    if oks:
                        adm_same = True
                    if oks and oko:
                        adm = True
            if not adm:
                M_noadm += 1
                if len(M_examples) < 5:
                    M_examples.append((D, [str(x) for x in n3 + n5 + n15]))
            if not adm_same:
                M_noadm_same_only += 1
    tot += cnt_r
    print("r", r, "decorations", cnt_r, "time %.0fs" % (time.time() - t0), flush=True)

print("total decorations", tot)
print("parity violations", parity_viol)
print("failures", len(fails))
for x in fails[:20]:
    print("  FAIL", x)
for key in sorted(stat):
    st = stat[key]
    print("C2 at (d,q,r) =", key, ": event possible in", st[0], "decorations; largest share", st[1], "(bound", c2b(key[1], key[2]), ") met", st[2], "times")
for p in P:
    print("prime", p, ": largest new same-parity share", max_p_same[p], "(bound", e[p], "); largest other-parity share", max_p_other[p], "(bound", f[p], ")")
print("largest K_same", maxK, float(maxK), "at", argK, " ratio to Theorem B bound", float(maxK / Bsame))
print("largest K_other", maxO, float(maxO), "at", argO, " ratio to Theorem B bound", float(maxO / Bother))
if L == 15:
    print("(M): no admissible types in", M_noadm, "decorations; same-parity part alone fails in", M_noadm_same_only)
    for x in M_examples:
        print("   e.g.", x)
