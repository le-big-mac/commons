# pairs-unique.py K HMIN HMAX : the referee's finding at its eighth look, checked again in exact fractions.  In the pair form of the balance
# (the unknowns and the conditions are those of pairs-pin.py: the share x(P) of every kind P, the joinings E{P,Q} between every two kinds
# that can stand side by side; every layer that P leaves uncovered is held by exactly one neighbour; K neighbours in all; the shares sum
# to 1), how many solutions do the conditions have, signs set aside?  The claim: for piles of at most SIX layers exactly ONE, and it is
#        x(P) = pi(P) / Z,     E{P,Q} = K W(P,Q) / Z            (pi, W as in five.py; Z the sum of the pi(P)),
# for every K >= 2.  So there every negative W is a proof that no finite graph exists.  From seven layers on the solution is not unique.
import sys
from fractions import Fraction as F
K = int(sys.argv[1]); HMIN = int(sys.argv[2]); HMAX = int(sys.argv[3]); A = F(1, K - 1)
def types(h):
    out = [()]
    def rec(start, cur):
        for z in range(start, h + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
for H in range(HMIN, HMAX + 1):
    T = types(H); n = len(T); unc = []
    for P in T:
        cov = set()
        for z in P: cov |= {z - 1, z, z + 1}
        unc.append([z for z in range(1, H + 1) if z not in cov])
    pairs = [(i, j) for i in range(n) for j in range(i, n) if set(T[j]) <= set(unc[i]) and (i != j or not T[i])]
    col = {pq: n + c for c, pq in enumerate(pairs)}; ncol = n + len(pairs)
    E = lambda i, j: col[(i, j) if i <= j else (j, i)]
    nb = [[] for _ in range(n)]
    for i, j in pairs:
        nb[i].append(j)
        if i != j: nb[j].append(i)
    rows = []
    for i in range(n):
        for z in unc[i]:
            r = [F(0)] * (ncol + 1); r[i] = F(-1)
            for j in nb[i]:
                if z in T[j]: r[E(i, j)] += 1
            rows.append(r)
        r = [F(0)] * (ncol + 1); r[i] = F(-K)
        for j in nb[i]: r[E(i, j)] += 1
        rows.append(r)
    r = [F(1)] * n + [F(0)] * len(pairs) + [F(1)]; rows.append(r); m = len(rows)
    # the formula's values
    rr = [F(1), F(1), F(1)]
    while len(rr) <= H + 3: rr.append(rr[-1] - A * rr[-2])
    def pi(P):
        if not P: return F(K)
        w = (K * A if P[0] >= 3 else F(1)) * (K * A if P[-1] <= H - 2 else F(1))
        for a, b in zip(P, P[1:]): w *= (A if b - a == 3 else K * A * A)
        return w
    def W(P, Q):
        Zs = sorted(P + Q)
        if not Zs: return (K - 1) * rr[H + 1]
        w = rr[Zs[0] - 1] * rr[H - Zs[-1]]
        for a, b in zip(Zs, Zs[1:]): w *= A * rr[b - a - 2]
        return w
    Z = sum(pi(P) for P in T); form = [pi(P) / Z for P in T] + [K * W(T[i], T[j]) / Z for i, j in pairs]
    fits = all(sum(r[c] * form[c] for c in range(ncol)) == r[ncol] for r in rows)
    # the rank, by elimination in fractions
    M = [list(r) for r in rows]; rank = 0
    for c in range(ncol):
        p = next((i for i in range(rank, m) if M[i][c] != 0), None)
        if p is None: continue
        M[rank], M[p] = M[p], M[rank]; d = M[rank][c]; M[rank] = [v / d for v in M[rank]]
        for i in range(m):
            if i != rank and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[rank])]
        rank += 1
    consistent = all(M[i][ncol] == 0 for i in range(rank, m)); free = ncol - rank; neg = sum(1 for v in form if v < 0)
    print('k = %d, h = %d: %d kinds, %d pairs, %d conditions; the formula\'s values %s every condition; the conditions leave %s; of the formula\'s %d values %s' % (
          K, H, n, len(pairs), m, 'meet' if fits else 'DO NOT MEET', ('exactly ONE solution' if free == 0 else '%d free dimensions: the solution is not unique' % free) if consistent else 'NO solution at all',
          ncol, ('%d are negative: NO finite graph' % neg) if neg and free == 0 else ('%d are negative' % neg) if neg else 'none is negative'), flush=True)
