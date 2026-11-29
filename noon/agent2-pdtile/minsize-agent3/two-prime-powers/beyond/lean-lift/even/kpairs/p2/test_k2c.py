"""Lemma J (ii), the case with nonconstant cells (W_beta): structures C and C' with the rows of single elements in ONE
class modulo p (in test_k2.py the rows of structure C had the same row label in two cells, which is not the same class
modulo p, so NS failed there and the case was not met).  22 elements, all signings, as in test_k2.py."""
import sys, time, random
import test_k2 as t2
from test_k2 import *
def row_of(L, d0, c, rho, p):   # the row label i of the cell c whose elements are = rho modulo p
    return ((rho - c) * pow(d0, -1, p)) % p
def build_c(L, p, q, d0, struct, rng):
    rho = rng.randrange(1, p); c1 = rng.randrange(1, d0); c2 = rng.choice([c for c in range(1, d0) if c != c1]); D = []
    if struct == 'C':     # two cells with a row of single elements each (same class rho modulo p); zero cell: pairs in column 0
        for c in (c1, c2): D += [place(L, d0, c, row_of(L, d0, c, rho, p), x, p, q) for x in range(q)]
        D += [place(L, d0, 0, j, 0, p, q) for j in range(1, p) for _ in range(2)]
    if struct == "C'":    # zero cell: a row of single elements (class rho) and pairs in column 0; one more cell with a row of single elements
        i0 = row_of(L, d0, 0, rho, p)
        D += [place(L, d0, 0, i0, x, p, q) for x in range(q)] + [place(L, d0, 0, j, 0, p, q) for j in range(1, p) for _ in range(2)]
        D += [place(L, d0, c1, row_of(L, d0, c1, rho, p), x, p, q) for x in range(q)]
    return D
if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); it = 0
    confs = [(245, 5, 7, 7), (175, 7, 5, 5)]
    while time.time() - t0 < secs:
        L, p, q, d0 = confs[(it + seed) % 2]; struct = ("C", "C'")[(it // 2) % 2]; it += 1
        D = build_c(L, p, q, d0, struct, rng); tag = f"structure {struct} on Z_{L}"
        if it > 4 and rng.random() < .4:
            a = rng.choice(D)
            if D.count(a) >= 2: D.remove(a); D.remove(a); b = rng.randrange(L); D += [b, b]; tag += ", one pair moved"
        if len(D) > 22: continue
        t2.check(D, L, tag)
    for kk in sorted(t2.STAT): print(f"{kk}: {t2.STAT[kk]}")
    t2.ROWS.sort(reverse=True, key=lambda z: z[0])
    print("positive cases, largest ratio share/bound first (ratio, share, bound, (p, a, q, b), kind, k, tag):")
    for w in t2.ROWS[:12]: print("  ", str(w[0]), str(w[1]), str(w[2]), w[3], w[4], w[5], w[6])
