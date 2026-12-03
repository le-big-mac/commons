# Second side check: over ALL lists of class sizes with two to four cells and at most 20 elements (cells of one parity each;
# an odd class only in a full cell), is the number of signings with all cells flat and sum not 0 (an upper bound for n_d)
# above 2^m 2^-(k-1) Q_o(M)/2 anywhere?  Cell probabilities in exact fractions, Q_o in floating point (halfq.Qo).
import itertools
from fractions import Fraction as F
from math import comb
def P(n, u):
    if (n + u) % 2 or abs(u) > n:
        return F(0)
    return F(comb(n, (n + u) // 2), 2**n)
def c(r):
    return comb(r, r // 2) / 2**r
def Qo(M, p):
    w = p - 1; top = M + 4
    So = {n: float(sum(P(n, u)**w for u in range(-n, n + 1))) for n in range(1, top, 2)}
    best = [dict() for _ in range(w + 1)]; best[0][0] = 1.0
    for j in range(1, w + 1):
        for t, v in best[j - 1].items():
            for n in So:
                if t + n <= top and v * So[n] > best[j].get(t + n, 0.0):
                    best[j][t + n] = v * So[n]
    Ho = {s: v**(1.0 / w) for s, v in best[w].items()}
    q = 0.0; S = 2 * w
    while p * S <= w * (M + 2):
        q = max(q, max(Ho[s1] * Ho[S - s1] for s1 in Ho if (S - s1) in Ho) * c(max(1, M - S)))
        S += 2
    return q
def parts(R, j, mx, step_par):
    if j == 0:
        if R == 0:
            yield ()
        return
    lo = 2 if step_par == 0 else 1
    a = min(R, mx)
    if a % 2 != step_par:
        a -= 1
    while a >= lo:
        if a * j >= R and R - a >= lo * (j - 1):
            for rest in parts(R - a, j - 1, a, step_par):
                yield (a,) + rest
        a -= 2
for p in (5, 7):
    cellsof = {}
    for R in range(2, 21):
        L = []
        for j in range(1, p + 1):
            for par in (0, 1):
                if par == 1 and j != p:
                    continue
                if (R - par * j) % 2:
                    continue
                for pt in parts(R, j, R, par):
                    if j == p:
                        dist = {}
                        for u in range(-min(pt), min(pt) + 1):
                            pr = F(1)
                            for n in pt:
                                pr *= P(n, u)
                            if pr:
                                dist[p * u] = pr
                    else:
                        pr = F(1)
                        for n in pt:
                            pr *= P(n, 0)
                        dist = {0: pr}
                    L.append((pt, dist, par))
        cellsof[R] = L
    for k in (2, 3, 4):
        n = 0; nodd = 0; above = 0; worst = (0.0, None); worst_odd = (0.0, None)
        for m in range(2 * p, 21, 2):
            M = m - 2 * (k - 1)
            if M < 2 * p - 2:
                continue
            bound = 2.0**(-(k - 1)) * Qo(M, p) / 2
            def comps(rem, kk, mx):
                if kk == 0:
                    if rem == 0:
                        yield ()
                    return
                for a in range(min(rem, mx), 1, -1):
                    if a * kk >= rem and rem - a >= 2 * (kk - 1):
                        for rest in comps(rem - a, kk - 1, a):
                            yield (a,) + rest
            for sizes in comps(m, k, m):
                if not all(R in cellsof for R in sizes):
                    continue
                for combo in itertools.product(*[cellsof[R] for R in sizes]):
                    if any(sizes[i] == sizes[i + 1] and combo[i][0] < combo[i + 1][0] for i in range(k - 1)):
                        continue
                    if not any(len(cl[0]) == p for cl in combo):
                        continue
                    tot = {0: F(1)}
                    for pt, dist, par in combo:
                        nt = {}
                        for s, q in tot.items():
                            for u, r in dist.items():
                                nt[s + u] = nt.get(s + u, F(0)) + q * r
                        tot = nt
                    not0 = float(sum(q for s, q in tot.items() if s != 0))
                    if not0 == 0.0:
                        continue
                    n += 1
                    isodd = any(par for pt, dist, par in combo)
                    nodd += isodd
                    if not0 > bound * (1 + 1e-12):
                        above += 1
                    r = not0 / bound
                    if r > worst[0]:
                        worst = (r, ([cl[0] for cl in combo], m))
                    if isodd and r > worst_odd[0]:
                        worst_odd = (r, ([cl[0] for cl in combo], m))
        print('p = %d, k = %d: lists with a signing bad at d and not at 1, at most 20 elements: %d (%d with odd cells); above 2^-(k-1) Q_o(M)/2: %d; largest quotient %.6f at %s; with odd cells %.6f at %s'
              % (p, k, n, nodd, above, worst[0], worst[1], worst_odd[0], worst_odd[1]))
