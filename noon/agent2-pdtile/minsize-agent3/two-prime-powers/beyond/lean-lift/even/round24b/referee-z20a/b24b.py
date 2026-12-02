# Referee z20a, for part F (Remark 10's lead; outside my part): two multisets of twenty-four elements on Z_42525 = Z_(3^5 * 5^2 * 7), all 2^24
# signings at every divisor, exact (my criterion (T)): the total number of bad signings and the numbers by the least bad divisor.
#   "rec":  section 43's multiset reduced modulo 42525 (the residues modulo 11 dropped): the class of twenty misses a class modulo 7.
#   "alt":  the same, but the class of twenty takes the residues modulo 7 of Fact 8 (a) (so that |Z(C)| = 31850), and the two pairs go
#           into two classes of two of C modulo 7 (B is again (4,4,4,4,4,2,2) modulo 7).
import sys, json
import numpy as np
import zdef
from gen import crt

rng = np.random.default_rng(24)
j43 = json.load(open('/home/agent3/lean/lift-check/even/twenty-four/final43.json'))['24']
B43 = sorted(j43['elements']); n = 42525
A = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
rec = [b % n for b in B43]
C = [b for b in rec if b % 3 == 0]; PP = [b for b in rec if b % 3 != 0]
assert len(C) == 20 and sorted(((b // 3) % 81, b % 25) for b in C) == sorted((a % 81, a % 25) for a in A)
pool = {}
for a in A:
    pool.setdefault((a % 81, a % 25), []).append(a % 7)
altC = []
for b in C:
    r7 = pool[((b // 3) % 81, b % 25)].pop()
    altC.append(crt([b % 6075, r7], [6075, 7]))
cnt7 = {}
for b in altC:
    cnt7[b % 7] = cnt7.get(b % 7, 0) + 1
twos = sorted(r for r in cnt7 if cnt7[r] == 2)
P = [b for b in PP if b % 3 == 1]; P2 = [b for b in PP if b % 3 == 2]
alt = altC + [crt([b % 6075, twos[0]], [6075, 7]) for b in P] + [crt([b % 6075, twos[1]], [6075, 7]) for b in P2]


def count(name, B):
    m = len(B); N = 1 << m
    first = np.zeros(N, dtype=np.int32)
    for d in zdef.divisors(n):
        V = zdef.tensor_rows(B, d)
        r = rng.integers(1, 1 << 20, size=V.shape[1], dtype=np.int64)
        S = zdef.half_sums(V @ r, m)
        cand = np.nonzero(S == 0)[0]
        del S
        step = max(1, min(1 << 16, (1 << 22) // max(1, V.shape[1])))
        keep = np.zeros(len(cand), dtype=bool)
        for i in range(0, len(cand), step):
            keep[i:i + step] = ~np.any(zdef.signs_of(cand[i:i + step], m) @ V, axis=1)
        idx = cand[keep]
        idx = idx[first[idx] == 0]
        first[idx] = d
    vals, cnts = np.unique(first[first > 0], return_counts=True)
    cl = lambda p: sorted([sum(1 for b in B if b % p == c) for c in set(b % p for b in B)], reverse=True)
    Cc = [b for b in B if b % 3 == 0]
    print("%s: %s on Z_%d; classes modulo 3: %s, 5: %s, 25: %s, 7: %s; the class of twenty modulo 7: %s; bad signings: %d of %d; by the least bad divisor: %s" % (
        name, sorted(B), n, cl(3), cl(5), cl(25), cl(7), sorted([sum(1 for b in Cc if b % 7 == c) for c in set(b % 7 for b in Cc)], reverse=True),
        int((first > 0).sum()), N, dict(zip(vals.tolist(), cnts.tolist()))), flush=True)
    return Cc


alt2 = altC + [crt([b % 6075, twos[0]], [6075, 7]) for b in P + P2]
for name, B in (("alt2", alt2),):
    Cc = count(name, B)
    line, P_ = zdef.report(name + ", its class of twenty", Cc, n, rng)
    print("   " + line[:400], flush=True)
