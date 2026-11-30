# cells3.py -- (made from cells2.py; adds the part of T(M) outside F_0 and outside Pure_i)
# cells2.py -- the two-sided necessary sets for ALL five heavy structures (referee; an upper bound for |S'| - 2
# that follows from Lemma H as proved, applied to A = C u Y and to A' = C u Z at once).
# For a vector a the signings eta of N°(A) satisfy, by the PROOF of Lemma H, a condition on the sums D_t of eta on
# the sets A n c_t:
#   (a) all even:                        D = (2u, 2u, 2u, 2u, 2u)
#   (b) (6,3,3,1,1), (6,5,1,1,1):        D = -6v on the six, v elsewhere
#       (8,3,1,1,1):                     v on the single elements and on the three; on the eight 8v or -6v
#                                        (the nine signs (eta|D_1, -v) are bad at 7^l: their sum is +-7, Fact O's proof)
#       (10,1,1,1,1):                    v on the single elements; on the ten 8v, -6v (at 7^l) or -10v (at 11)
#   (c) (5,5;2,2,0):                     (5w, 5w, 0, 0, -)
#       (10;2,2,0,0):                    on the ten +-10 or +-2; 0 on the pairs
# T(M) = the signings with D(eta) allowed for a, D(eta') allowed for a', sigma(Y) = sigma(Z).  |S'| <= 2 + |T(M)|.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import numpy as np
import rfc

HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
S18 = rfc.signs(18)
NS = S18.shape[0]


def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


KS = list(comps(4, 5))


def allowed(s, a, D):
    """mask of the signings whose sums D[t] on A n c_t are allowed by Lemma H for (s, a); None if N°(A) is empty"""
    def eq(vals):
        m = np.ones(NS, dtype=bool)
        for t, v in enumerate(vals):
            if v is not None:
                m &= (D[t] == v)
        return m
    if min(a) > 0 and all(x % 2 == 0 for x in a):
        return eq([2] * 5) | eq([-2] * 5)
    if (s, a) in (((6, 4, 4, 2, 2), (6, 3, 3, 1, 1)), ((6, 6, 2, 2, 2), (6, 5, 1, 1, 1))):
        return eq([-6, 1, 1, 1, 1]) | eq([6, -1, -1, -1, -1])
    if (s, a) == ((6, 6, 2, 2, 2), (5, 6, 1, 1, 1)):
        return eq([1, -6, 1, 1, 1]) | eq([-1, 6, -1, -1, -1])
    if (s, a) == ((8, 4, 2, 2, 2), (8, 3, 1, 1, 1)):
        return eq([8, 1, 1, 1, 1]) | eq([-6, 1, 1, 1, 1]) | eq([-8, -1, -1, -1, -1]) | eq([6, -1, -1, -1, -1])
    if (s, a) == ((10, 2, 2, 2, 2), (10, 1, 1, 1, 1)):
        m = np.zeros(NS, dtype=bool)
        for v in (1, -1):
            for x in (8, -6, -10):
                m |= eq([x * v, v, v, v, v])
        return m
    if s == (6, 6, 2, 2, 2) and a[:2] == (5, 5) and sorted(a[2:]) == [0, 2, 2]:
        return eq([5, 5] + [0 if x else None for x in a[2:]]) | eq([-5, -5] + [0 if x else None for x in a[2:]])
    if s == (10, 2, 2, 2, 2) and a[0] == 10 and sorted(a[1:]) == [0, 0, 2, 2]:
        m = np.zeros(NS, dtype=bool)
        for x in (10, -10, 2, -2):
            m |= eq([x] + [0 if y else None for y in a[1:]])
        return m
    return None


for s in HEAVY:
    results = []
    nmat = 0
    for ky in KS:
        for kz in KS:
            if ky > kz:
                continue          # Y and Z exchanged give the same count
            c = tuple(z - x - y for x, y, z in zip(ky, kz, s))
            if min(c) < 0:
                continue
            nmat += 1
            a = tuple(z - x for x, z in zip(kz, s))
            a2 = tuple(z - x for x, z in zip(ky, s))
            # cheap test first: is N° empty on one side?
            dummy = [np.zeros(1, dtype=np.int64)] * 5
            cell = {}
            pos = 0
            for t in range(5):
                for r, cnt in enumerate((c[t], ky[t], kz[t])):
                    cell[(r, t)] = list(range(pos, pos + cnt))
                    pos += cnt
            sig = {key: (S18[:, idx].sum(axis=1) if idx else np.zeros(NS, dtype=np.int64)) for key, idx in cell.items()}
            m1 = allowed(s, a, [sig[(0, t)] - sig[(1, t)] for t in range(5)])
            if m1 is None:
                continue
            m2 = allowed(s, a2, [sig[(0, t)] - sig[(2, t)] for t in range(5)])
            if m2 is None:
                continue
            sY = sum(sig[(1, t)] for t in range(5))
            sZ = sum(sig[(2, t)] for t in range(5))
            T = m1 & m2 & (sY == sZ)
            col = [sig[(0, t)] + sig[(1, t)] + sig[(2, t)] for t in range(5)]
            tot = sum(col)
            pure = (col[0] == col[1]) & (col[1] == col[2]) & (col[2] == col[3]) & (col[3] == col[4])
            results.append((2 * int((T & (tot != 0) & ~pure).sum()), 2 * int((T & (tot != 0)).sum()), 2 * int(T.sum()), c, ky, kz))
    results.sort(reverse=True)
    print(s, ': %d matrices with both vectors listed; (|T(M) outside F_0 and outside Pure_i|, |T(M) outside F_0|, |T(M)|) met: %s'
          % (len(results), sorted(set(r[:3] for r in results))))
    for r in results[:4]:
        print('      outside F_0 and Pure_i %d, outside F_0 %d, |T| %d  C %s  Y %s  Z %s' % r)
print('done')
