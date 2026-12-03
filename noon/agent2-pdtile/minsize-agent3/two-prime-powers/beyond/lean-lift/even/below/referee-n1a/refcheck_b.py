# refcheck_b.py -- referee n1a.  (1) Lemma N4 held against values formed beyond the author's tables:
# q_e(M), q_o(M) with the whole range of s, S for every even M from 1002 to MX (tables up to SX by lgamma).
# (2) Lemma N3 held against the exact largest value of prod a_c - prod b_c over ALL lists of class sizes
# of k cells with m elements (Pareto fronts of (prod a, prod b)); floating point.
# Usage: refcheck_b.py
import math, sys, time
from math import lgamma, log, exp, sqrt
import numpy as np

t0 = time.time()
NEG = float('-inf')
LN2 = log(2.0)


def lc(r):
    return lgamma(r + 1) - lgamma(r // 2 + 1) - lgamma(r - r // 2 + 1) - r * LN2


def logS(n, w, zero):
    """log of sum over u (u != 0 unless zero) of P_n(u)^w."""
    j = np.arange(0, n + 1)
    lp = np.array([lgamma(n + 1) - lgamma(x + 1) - lgamma(n - x + 1) for x in j]) - n * LN2
    if not zero:
        lp = np.delete(lp, n // 2)
    mx = lp.max()
    return w * mx + log(np.exp(w * (lp - mx)).sum())


def tables(p, smax):
    w = p - 1
    lSe = [NEG] * (smax + 1)
    lSo = [NEG] * (smax + 1)
    for n in range(1, smax + 1):
        if n % 2 == 0:
            lSe[n] = logS(n, w, False)
        else:
            lSo[n] = logS(n, w, True)

    def layers(lS):
        base = np.array(lS)
        cur = base.copy()
        for _ in range(w - 1):
            nxt = np.full(smax + 1, NEG)
            for n in range(1, smax + 1):
                if base[n] == NEG:
                    continue
                cand = cur[:smax + 1 - n] + base[n]
                seg = nxt[n:]
                np.maximum(seg, cand, out=seg)
            cur = nxt
        return cur

    lHe = layers(lSe) / w
    lHo = layers(lSo) / w
    lHoo = np.full(smax + 1, NEG)
    for s1 in range(w, smax + 1, 2):
        if lHo[s1] == NEG:
            continue
        cand = lHo[:smax + 1 - s1] + lHo[s1]
        seg = lHoo[s1:]
        np.maximum(seg, cand, out=seg)
    return dict(p=p, w=w, lSe=lSe, lSo=lSo, lHe=lHe, lHo=lHo, lHoo=lHoo)


def Qe(T, M):
    p, w = T['p'], T['w']
    best, arg = NEG, None
    s = 2 * w
    while p * s <= w * M:
        v = T['lHe'][s] + lc(M - s)
        if v > best:
            best, arg = v, s
        s += 2
    return best, arg


def Qo(T, M):
    p, w = T['p'], T['w']
    best, arg = NEG, None
    S = 2 * w
    while p * S <= w * (M + 2):
        v = T['lHoo'][S] + lc(max(1, M - S))
        if v > best:
            best, arg = v, S
        S += 2
    return best, arg


# ---------------------------------------------------------------- (1) beyond the tables
SX, MX = 2100, 2400
KN = {5: (0.007906365, 0.015687720), 7: (0.000494354, 0.000982461)}   # the text's K_e, K_o
for p in (5, 7):
    T = tables(p, SX)
    w = T['w']
    print('p = %d: tables up to %d at %.1f s; He(%d) = %.12g, Hoo(%d) = %.12g' % (p, SX, time.time() - t0, 4 * w, exp(T['lHe'][4 * w]), 2 * w, exp(T['lHoo'][2 * w])), flush=True)
    worst_e = (0.0, None, None)
    worst_o = (0.0, None, None)
    args_e, args_o = set(), set()
    tail_e = (0.0, None, None)   # the largest part s > 860 of q_e(M)
    tail_o = (0.0, None, None)
    for M in range(1002, MX + 1, 2):
        assert w * M <= p * SX
        v, a = Qe(T, M)
        q = exp(v - lc(M))
        args_e.add(a)
        if q > worst_e[0]:
            worst_e = (q, M, a)
        v, a = Qo(T, M)
        q = exp(v - lc(M))
        args_o.add(a)
        if q > worst_o[0]:
            worst_o = (q, M, a)
        s = 862
        while p * s <= w * M:
            x = exp(T['lHe'][s] + lc(M - s) - lc(M))
            if x > tail_e[0]:
                tail_e = (x, M, s)
            s += 2
        S = 862
        while p * S <= w * (M + 2):
            x = exp(T['lHoo'][S] + lc(max(1, M - S)) - lc(M))
            if x > tail_o[0]:
                tail_o = (x, M, S)
            S += 2
    print('  every even M from 1002 to %d, the whole range of s and S:' % MX)
    print('    largest q_e(M) = %.12f at M = %d (s = %d); the text\'s K_e = %.9f; holds: %s; places of the maximum: s in %s' % (
        worst_e + (KN[p][0], worst_e[0] <= KN[p][0], sorted(args_e))))
    print('    largest q_o(M) = %.12f at M = %d (S = %d); the text\'s K_o = %.9f; holds: %s; places of the maximum: S in %s' % (
        worst_o + (KN[p][1], worst_o[0] <= KN[p][1], sorted(args_o))))
    print('    the part s > 860 of q_e: largest %.3e at M = %d, s = %d;  the part S > 860 of q_o: largest %.3e at M = %d, S = %d' % (tail_e + tail_o))
    # the largest S_e, S_o up to SX
    ne = max(range(2, SX + 1, 2), key=lambda n: T['lSe'][n])
    no = max(range(1, SX + 1, 2), key=lambda n: T['lSo'][n])
    print('    largest S_e for even n <= %d at n = %d, largest S_o at n = %d' % (SX, ne, no))
    # He(s)/He(4w) at some s (Remark N7 for p = 5)
    if p == 5:
        print('    He(s)/He(16) at s = 8, 18, 20, 100, 200, 400, 860: ' + ', '.join('%.4f' % exp(T['lHe'][s] - T['lHe'][16]) for s in (8, 18, 20, 100, 200, 400, 860)))

# ---------------------------------------------------------------- (2) exact maxima over all lists of k cells


def pareto(pairs):
    """keep (A, B) with no other (A', B') having A' >= A and B' <= B."""
    pairs = sorted(set(pairs), key=lambda t: (-t[0], t[1]))
    out = []
    minb = float('inf')
    for A, B in pairs:
        if B < minb:
            out.append((A, B))
            minb = B
    return out


def cellfronts(p, rmax):
    """for each R <= rmax: the pairs (a, b) of one cell with R elements that can matter."""
    U = rmax
    Pv = [None] * (rmax + 1)
    for n in range(1, rmax + 1):
        v = np.zeros(2 * U + 1)
        for x in range(n + 1):
            v[2 * x - n + U] = exp(lgamma(n + 1) - lgamma(x + 1) - lgamma(n - x + 1) - n * LN2)
        Pv[n] = v
    fr = {R: [] for R in range(1, rmax + 1)}
    cnt = [0]

    def rec(parts_left, maxpart, total, vec, par):
        if parts_left == 0:
            a = float(vec.sum())
            b = float(vec[U]) if par == 0 else 0.0
            fr[total].append((a, b))
            cnt[0] += 1
            return
        n = maxpart
        while n >= 1:
            if total + n + (parts_left - 1) <= rmax:
                rec(parts_left - 1, n, total + n, vec * Pv[n], par)
            n -= 2
    for par in (0, 1):
        top = rmax if (rmax % 2 == par) else rmax - 1
        n = top
        while n >= 1:
            if n + (p - 1) <= rmax:
                rec(p - 1, n, n, Pv[n].copy(), par)
            n -= 2
    out = {}
    for R in range(1, rmax + 1):
        L = fr[R]
        if R % 2 == 0:
            L = L + [(exp(lc(R)), exp(lc(R)))]      # a cell that is not full: one class
            out[R] = pareto(L)
        else:
            out[R] = [(max(a for a, b in L), 0.0)] if L else []
    return out, cnt[0]


for p, rmax, kmax in ((5, 80, 6), (7, 64, 4)):
    T = tables(p, 200)
    w = T['w']
    F1, nlists = cellfronts(p, rmax)
    print('\np = %d: %d lists of p classes of one parity with at most %d elements; largest front of one cell: %d pairs; %.1f s' % (
        p, nlists, rmax, max(len(v) for v in F1.values()), time.time() - t0), flush=True)
    cur = {n: F1[n] for n in F1}
    for k in range(1, kmax + 1):
        if k > 1:
            nxt = {}
            for n in range(2 * k, rmax + 1):
                L = []
                for R in range(2, n - 2 * (k - 1) + 1):
                    A1 = F1.get(R, [])
                    A2 = cur.get(n - R, [])
                    if not A1 or not A2:
                        continue
                    for a, b in A1:
                        for A, B in A2:
                            L.append((a * A, b * B))
                nxt[n] = pareto(L) if L else []
            cur = nxt
        worst = (0.0, None)
        eq = []
        line = []
        f2bad = []
        for m in range(2 * p - 2 + 2 * (k - 1), rmax + 1, 2):
            if not cur.get(m):
                continue
            val = max(A - B for A, B in cur[m])
            M = m - 2 * (k - 1)
            bnd = NEG
            if M >= 2 * p:
                bnd = max(bnd, Qe(T, M)[0])
            if k >= 2 and M >= 2 * p - 2:
                bnd = max(bnd, Qo(T, M)[0])
            if bnd == NEG:
                if val > 1e-15:
                    print('   !!! a positive value where the lemma says 0: k = %d, m = %d, %.3e' % (k, m, val))
                continue
            bound = exp(bnd) * 2.0 ** (-(k - 1))
            r = val / bound
            if r > worst[0]:
                worst = (r, m)
            if abs(r - 1) < 1e-10:
                eq.append(m)
            if m in (rmax, rmax - 1, 40, 60) or m == rmax - (rmax % 2):
                line.append('%d: %.6f' % (m, r))
            if k == 2 and p == 5 and m >= 10:
                if abs(val - exp(lc(m - 9)) / 128) > 1e-12 * val:
                    f2bad.append(m)
        print('  k = %d: largest (exact maximum)/(bound of Lemma N3) = %.9f at m = %d; equal to 1 at m in %s; ratios at some m: %s; largest front %d; %.1f s' % (
            k, worst[0], worst[1], eq, ', '.join(line), max(len(v) for v in cur.values()), time.time() - t0), flush=True)
        if k == 2 and p == 5:
            print('     k = 2: the exact maximum differs from c_(m-9)/128 at m in %s' % f2bad)
print('done %.1f s' % (time.time() - t0))
