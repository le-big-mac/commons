# Referee: an attack.  For a built multiset on the odd modulus L, choose the lowest digit as a pattern with the least X,
# then the second and third binary digits greedily (the best of all patterns that move one, two or three elements),
# and COUNT THE LIFT ON Z_(8L) FROM THE DEFINITION with the referee's counter.  Is any count above 2|A| - X, above 1894192?
import sys, time, itertools
import numpy as np
import rfcount as rc
import rf23 as r
import rffull as f

N, ALL, M = r.N, r.ALL, r.M
name = sys.argv[1]
nfirst = int(sys.argv[2]) if len(sys.argv) > 2 else 2
Z, z, T19, Tab, w23, expected = f.CASES[name]
B0, L = r.build(Z, z=z, T19=T19, Tab=Tab, with23=w23)
t0 = time.time()
sets = r.bad_sets(B0, L, key=name)
red, dropped = f.reduce_family(sets)
X, A, lab = r.X_all(red)
nA = int(A.sum())
inner = np.ones(N, dtype=bool)
inner[0] = inner[ALL] = False
least = int(X[inner].min())
firsts = [int(c) for c in np.flatnonzero(inner & (X == least)) if bin(int(c)).count('1') <= 11]
print('%s: |A| = %d on Z_%d; least X %d at %d patterns up to complement; %.0f s' % (name, nA, L, least, len(firsts), time.time() - t0), flush=True)
small = [0]
for k in (1, 2, 3):
    for cmb in itertools.combinations(range(M), k):
        small.append(sum(1 << i for i in cmb))
small = np.array(small, dtype=np.int64)
Aidx = np.flatnonzero(A).astype(np.int64)


def gains(V, U):
    g = np.zeros(len(small), dtype=np.int64)
    for i in range(0, len(small), 64):
        blk = small[i:i + 64]
        g[i:i + 64] = (~U[V[None, :] ^ blk[:, None]]).sum(axis=1)
    return g


best_overall = 0
for c1 in firsts[:nfirst]:
    C1 = {}
    for e, s in red.items():
        s = s.astype(np.int64)
        C1[e] = s[np.isin(s ^ c1, s)]
    V2 = np.unique(np.concatenate(list(C1.values())))
    U1 = A.copy()
    U1[Aidx ^ c1] = True
    n1 = int(U1.sum())
    assert n1 == 2 * nA - int((A & A[np.arange(N) ^ c1]).sum())
    g2 = gains(V2, U1)
    order2 = np.argsort(-g2)[:2]
    for i2 in order2:
        c2 = int(small[i2])
        C2 = {e: s[np.isin(s ^ c2, s)] for e, s in C1.items()}
        V3 = np.unique(np.concatenate(list(C2.values())))
        U2 = U1.copy()
        U2[V2 ^ c2] = True
        n2 = int(U2.sum())
        g3 = gains(V3, U2)
        i3 = int(np.argmax(g3))
        c3 = int(small[i3])
        pred = n2 + int(g3[i3])
        # the lift, counted from the definition
        rs = [((c1 >> i) & 1) + 2 * ((c2 >> i) & 1) + 4 * ((c3 >> i) & 1) for i in range(M)]
        n = 8 * L
        inv = pow(8, -1, L)
        B = [(rr + 8 * (((x - rr) * inv) % L)) % n for rr, x in zip(rs, B0)]
        assert all(b % L == x and b % 8 == rr for b, x, rr in zip(B, B0, rs))
        s8 = r.bad_sets(B, n, key=name + '-%d-%d-%d' % (c1, c2, c3))
        cnt = len(np.unique(np.concatenate(list(s8.values()))))
        bound = 2 * nA - int(X[c1])
        best_overall = max(best_overall, cnt)
        print('%s: residues modulo 8 %s: on Z_%d counted from the definition: %d (by the steps of the inequality: %d; on 2L: %d, on 4L: %d); bound 2*%d - %d = %d; count <= bound: %s; count <= 1894192: %s; %.0f s' % (
            name, ''.join(map(str, rs)), n, cnt, pred, n1, n2, nA, int(X[c1]), bound, cnt <= bound, cnt <= 1894192, time.time() - t0), flush=True)
        assert cnt == pred
print('%s: the largest count met: %d' % (name, best_overall), flush=True)
