# mynum.py -- referee's own program for U(m), NP*(m), written from the words of
# Theorem A and Proposition A7 of sa/result.as-returned.md (Direct, T_C, T_J).
# Exact: integers over the common denominator 2^K, fractions for the final sum.
import sys, json, time
from fractions import Fraction as Fr
from math import comb
import numpy as np

MMIN = int(sys.argv[1]); MMAX = int(sys.argv[2]); OUT = sys.argv[3]
K = 1600
PR = [5, 7, 11, 13, 17, 19, 23, 29, 31]
CB = [comb(h, h // 2) for h in range(0, MMAX + 2)]
cint = [None] + [CB[h] << (K - h) for h in range(1, MMAX + 1)]      # c_h * 2^K
t0 = time.time()

def shr(x, e):
    assert e >= 0 and (x & ((1 << e) - 1)) == 0, "inexact shift"
    return x >> e

# ---------------------------------------------------------------- prime powers
def pp_tables(p, Rmax):
    """X_p(R) (sum over u != 0 of maxima), A_p(R)."""
    X = [0] * (Rmax + 1); M0 = [0] * (Rmax + 1)
    for u in range(0, Rmax // p + 1):
        lo = max(1, u)
        items = [(n, comb(n, (n + u) // 2)) for n in range(lo, Rmax + 1) if (n + u) % 2 == 0]
        cur = {0: 1}
        for j in range(p):
            nxt = {}
            for S, cS in cur.items():
                lim = Rmax - S - (p - j - 1) * lo
                for n, b in items:
                    if n > lim: break
                    v = cS * b; t = S + n
                    if v > nxt.get(t, 0): nxt[t] = v
            cur = nxt
        if u == 0:
            for R, v in cur.items(): M0[R] = v
        else:
            for R, v in cur.items(): X[R] += 2 * v
    Asum = [M0[R] + X[R] for R in range(Rmax + 1)]
    A = [max(CB[R] if R % 2 == 0 else 0, Asum[R]) for R in range(Rmax + 1)]
    return X, A

def x5_exact(Rmax):
    """exact max over lists of five positive numbers adding up to R of sum_{u!=0} prod C(n_y,(n_y+u)/2); even R."""
    X = [0] * (Rmax + 1); arg = {}
    H = Rmax // 2
    C2 = [[comb(2 * a, a + v) for v in range(0, a + 1)] for a in range(H + 1)]
    for n in range(5, H + 1):
        best = 0; ba = None
        for a1 in range(1, n // 5 + 1):
            r1 = C2[a1]
            for a2 in range(a1, (n - a1) // 4 + 1):
                r2 = C2[a2]
                for a3 in range(a2, (n - a1 - a2) // 3 + 1):
                    r3 = C2[a3]
                    for a4 in range(a3, (n - a1 - a2 - a3) // 2 + 1):
                        a5 = n - a1 - a2 - a3 - a4
                        r4 = C2[a4]; r5 = C2[a5]
                        s = 0
                        for v in range(1, a1 + 1):
                            s += r1[v] * r2[v] * r3[v] * r4[v] * r5[v]
                        if s > best: best = s; ba = (a1, a2, a3, a4, a5)
        X[2 * n] = 2 * best; arg[2 * n] = tuple(2 * a for a in ba)
    return X, arg

def direct_tables(X, A, nmax):
    """returns D[k][n] = (V_k(n), Pi°_k(n)) for even n."""
    kmax = nmax // 2
    Pi = [{0: 1}]; V = [{}]; Po = [({0: 1}, {}, {})]
    for k in range(1, kmax + 1):
        pk = {}; vk = {}
        prevP = Pi[k - 1]; prevV = V[k - 1]
        for n in range(2 * k, nmax + 1, 2):
            bestP = 0; bestV = 0
            for R in range(2, n - 2 * (k - 1) + 1, 2):
                pp = prevP.get(n - R, 0)
                if pp:
                    t = A[R] * pp
                    if t > bestP: bestP = t
                if k > 1:
                    t = X[R] * pp + A[R] * prevV.get(n - R, 0)
                    if t > bestV: bestV = t
            if k == 1: bestV = X[n]
            pk[n] = bestP; vk[n] = bestV
        Pi.append(pk); V.append(vk)
        po = ({}, {}, {})
        q0, q1, q2 = Po[k - 1]
        for n in range(2 * k, nmax + 1):
            b0 = b1 = b2 = 0
            for R in range(2, n - 2 * (k - 1) + 1):
                a = A[R]
                if a == 0: continue
                rest = n - R
                if R % 2 == 0:
                    v = q0.get(rest, 0)
                    if v and a * v > b0: b0 = a * v
                    v = q1.get(rest, 0)
                    if v and a * v > b1: b1 = a * v
                    v = q2.get(rest, 0)
                    if v and a * v > b2: b2 = a * v
                else:
                    v = q0.get(rest, 0)
                    if v and a * v > b1: b1 = a * v
                    v = max(q1.get(rest, 0), q2.get(rest, 0))
                    if v and a * v > b2: b2 = a * v
            if b0: po[0][n] = b0
            if b1: po[1][n] = b1
            if b2: po[2][n] = b2
        Po.append(po)
    return V, Po

def direct(V, Po, G, m):
    """2^m * Direct, with (k, which) of the maximum."""
    best = 0; where = None
    for k in range(G, m // 2 + 1):
        v = V[k].get(m, 0)
        if v > best: best = v; where = (k, "V")
        v = Po[k][2].get(m, 0)
        if v > best: best = v; where = (k, "Pi-odd")
    return best, where

# ---------------------------------------------------------------- two primes
def rho1_table(p, q):
    pq = p * q
    def cmax(e):
        if e == 0: return p + q
        return max(1 + (p - a) + (q - b) for a in range(1, p + 1) for b in range(1, q + 1) if a * b >= e)
    return [None] + [N - (cmax(pq - N) - 1) for N in range(1, pq + 1)]

BIG = 10 ** 9
def Rk_tables(rho1, pq, kmax, Nmax):
    """R_k(N) for k = 1..kmax, N <= Nmax (BIG if impossible), by min-plus."""
    r1 = np.full(Nmax + 1, BIG, dtype=np.int64)
    for N in range(1, min(pq, Nmax) + 1): r1[N] = rho1[N]
    tabs = [None, r1.copy()]
    for k in range(2, kmax + 1):
        prev = tabs[k - 1]; cur = np.full(Nmax + 1, BIG, dtype=np.int64)
        for N1 in range(1, min(pq, Nmax) + 1):
            cand = prev[:Nmax + 1 - N1] + r1[N1]
            np.minimum(cur[N1:], cand, out=cur[N1:])
        cur[cur >= BIG] = BIG
        tabs.append(cur)
    return tabs

def make_BT(s, Rmax):
    """g[t][S] = largest product of C(a, a//2) over s numbers >= t with the sum S; h[j][S] the same for j numbers >= 1."""
    g = {}; h = None
    for t in range(1, Rmax // s + 1):
        cur = {0: 1}; hh = [dict(cur)]
        for j in range(s):
            nxt = {}
            for S, cS in cur.items():
                lim = Rmax - S - (s - j - 1) * t
                for a in range(t, lim + 1):
                    v = cS * CB[a]
                    if v > nxt.get(S + a, 0): nxt[S + a] = v
            cur = nxt; hh.append(dict(cur))
        g[t] = cur
    # h[j][S]: j numbers >= 1 with the sum S, every S <= Rmax
    cur = {0: 1}; h = [dict(cur)]
    for j in range(s):
        nxt = {}
        for S, cS in cur.items():
            for a in range(1, Rmax - S + 1):
                v = cS * CB[a]
                if v > nxt.get(S + a, 0): nxt[S + a] = v
        cur = nxt; h.append(dict(cur))
    assert all(h[s].get(S, 0) == g[1].get(S, 0) for S in range(s, Rmax + 1))
    # monotony in the sum: g[t][S+1]/2^(S+1) <= g[t][S]/2^S
    mono = True
    for t, tab in g.items():
        for S in range(s * t, Rmax):
            if tab[S + 1] > 2 * tab[S]: mono = False
    return g, h, mono

BTcache = {}
def BT(s, g, h, mono, R, N):
    """largest product of c over the s (or N, if N < s) largest of N classes of >= 1 element holding R; as int over 2^K."""
    key = (s, R, N)
    if key in BTcache: return BTcache[key]
    assert R >= N >= 1
    if N <= s:
        val = h[N][R] << (K - R)
    else:
        val = 0
        for t in range(1, (R - N + s) // s + 1):
            lo = max(s * t, R - (N - s) * t); hi = R - (N - s)
            if lo > hi: continue
            if mono:
                v = g[t][lo] << (K - lo)
            else:
                v = max(g[t][S] << (K - S) for S in range(lo, hi + 1))
            if v > val: val = v
    BTcache[key] = val
    return val

def Wint(p, q, k):
    """W(k) as an int over 2^K: W'_alpha for (5,7), W_alpha otherwise (p the smaller prime)."""
    if (p, q) == (5, 7):
        H6 = Fr(4097, 8388608); H7 = Fr(16385, 134217728)
        w = Fr(1, 2) * (H6 * Fr(1, 2 ** (k - 1)) * (1 + (Fr(1, 8) if k >= 2 else 0)) + Fr(9, 8) * (k - 1) * H7 * (Fr(1, 2 ** (k - 2)) if k >= 2 else 0))
    else:
        eps = Fr(1, 2 ** (p - 2))
        w = (p - 1) * Fr(1, 2 ** (p - 2)) * Fr(1, 4 ** (q - 2)) * Fr(1, 2 ** (k - 1)) * (1 + (eps if k >= 2 else 0) + (k - 1) * (1 + eps) / 2)
    x = w * (1 << K)
    assert x.denominator == 1
    return x.numerator

def two_prime_k(p, q, m, rho1, Rk, bt):
    """for k = 1..kmax: (tC, tJ, tC without A6, tJ without A6) as ints over 2^K; index k."""
    pq = p * q
    kmax = (m - q) // 2 + 1
    res = [None]
    for k in range(1, kmax + 1):
        Emin = (k - 1) + (p - 2) + (q - 2)
        W = Wint(p, q, k)
        oldC = 0; oldJ = 0
        tab = Rk[k]
        for N in range(max(k, Emin + 1), min(k * pq, m) + 1):
            r = int(tab[N])
            if r >= BIG: continue
            e = max(Emin, r - 1)
            hh = -(-m // N)
            ch = cint[hh]
            v = shr(ch, e)
            if v > oldC: oldC = v
            two = 1 << (K - e)
            if two <= W:
                vj = v
            else:
                vj = shr(ch * W, K)
            if vj > oldJ: oldJ = vj
        if bt is not None:
            s0, g, h, mono = bt
            new = 0
            for Ns in range(1, min(pq, m - 2 * (k - 1)) + 1):
                s = min(p - 1, Ns)
                R = max(Ns, -(-m // k))
                e = max(Emin, rho1[Ns] + k - 2) + 1 - s
                v = shr(BT(s0, g, h, mono, R, Ns), e)
                if v > new: new = v
            res.append((min(oldC, new), min(oldJ, new), oldC, oldJ, new))
        else:
            res.append((oldC, oldJ, oldC, oldJ, None))
    return res

# ---------------------------------------------------------------- patterns
def Gof(ranks):   # ranks: dict p -> j
    return max(1 + (j - 1) * (p - 1) for p, j in ranks.items())

def three_patterns():
    out = []
    from itertools import combinations, product
    for size in range(3, len(PR) + 1):
        for S in combinations(PR, size):
            P = max(S)
            rng = []
            for p in S:
                js = [j for j in range(1, 40) if 1 + (j - 1) * (p - 1) + P - 1 <= 33]
                rng.append(js)
            if any(len(x) == 0 for x in rng): continue
            for js in product(*rng):
                ranks = dict(zip(S, js)); G = Gof(ranks)
                N = G + P - 1
                if N <= 33:
                    out.append((S, js, G, P, N, (G - 1) + sum(p - 2 for p in S)))
    return out

# ---------------------------------------------------------------- main
print("tables ...", flush=True)
PP = {}
for p in PR:
    if p > MMAX: continue
    X, A = pp_tables(p, MMAX)
    V, Po = direct_tables(X, A, MMAX)
    PP[p] = (V, Po)
    print("  prime", p, "tables done", round(time.time() - t0, 1), flush=True)
X5s, A5 = pp_tables(5, MMAX)
X5e, arg5 = x5_exact(MMAX)
ratio = max((Fr(X5s[R], X5e[R]), R) for R in range(10, MMAX + 1, 2) if X5e[R])
print("  X_5: sum of maxima over exact maximum, largest:", float(ratio[0]), "at R =", ratio[1], flush=True)
assert all(X5e[R] <= X5s[R] for R in range(0, MMAX + 1, 2))
V5e, Po5e = direct_tables(X5e, A5, MMAX)
print("  exact X_5 tables done", round(time.time() - t0, 1), flush=True)

TP = {}
bts = {}
for p in (5, 7):
    g, h, mono = make_BT(p - 1, MMAX)
    bts[p] = (p - 1, g, h, mono)
    print("  BT tables for s =", p - 1, "monotone in the sum:", mono, round(time.time() - t0, 1), flush=True)
pairs = [(p, q) for i, p in enumerate(PR) for q in PR[i + 1:] if q <= min(33, MMAX)]
for (p, q) in pairs:
    rho1 = rho1_table(p, q)
    kmax = (MMAX - q) // 2 + 1
    Rk = Rk_tables(rho1, p * q, kmax, MMAX)
    TP[(p, q)] = (rho1, Rk)
print("  two-prime tables done", round(time.time() - t0, 1), flush=True)
THREE = three_patterns()
print("  patterns with three primes or more, N <= 33:", len(THREE), flush=True)

results = {}
for m in range(MMIN, MMAX + 1, 2):
    lim = min(33, m)
    # two-prime terms per pair, suffix maxima over k
    suf = {}
    for (p, q) in pairs:
        if q > lim: continue
        rho1, Rk = TP[(p, q)]
        arr = two_prime_k(p, q, m, rho1, Rk, bts.get(p))
        kmax = len(arr) - 1
        sm = [None] * (kmax + 2)
        sm[kmax + 1] = (0, 0, 0, 0)
        for k in range(kmax, 0, -1):
            a = arr[k]; b = sm[k + 1]
            sm[k] = (max(a[0], b[0]), max(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))
        suf[(p, q)] = (sm, kmax)
    def T(p, q, G):
        sm, kmax = suf[(p, q)]
        if G > kmax: return (0, 0, 0, 0)
        return sm[G]
    groups = []
    tot = {"E": 0, "S": 0, "E_noA6": 0}
    for p in PR:
        j = 1
        while j * (p - 1) + 1 <= lim:
            Gp = 1 + (j - 1) * (p - 1)
            sC = sJ = sCo = sJo = 0; att = []
            for q in PR:
                if q <= p or q > lim: continue
                jq = 1
                while True:
                    G = max(Gp, 1 + (jq - 1) * (q - 1))
                    if G + q - 1 > lim: break
                    tC, tJ, tCo, tJo = T(p, q, G)
                    sC += tC; sJ += tJ; sCo += tCo; sJo += tJo
                    att.append([q, jq, G, str(tC), str(tJ), str(tCo), str(tJo)])
                    jq += 1
            V, Po = PP[p]
            dS, wS = direct(V, Po, Gp, m)
            dS <<= (K - m)
            if p == 5:
                dE, wE = direct(V5e, Po5e, Gp, m); dE <<= (K - m)
            else:
                dE, wE = dS, wS
            gE = max(sC, dE + sJ); gS = max(sC, dS + sJ); gEo = max(sCo, dE + sJo)
            tot["E"] += gE; tot["S"] += gS; tot["E_noA6"] += gEo
            groups.append({"p": p, "j": j, "G": Gp, "directE": str(dE), "whereE": wE, "directS": str(dS), "whereS": wS,
                           "sumTC": str(sC), "sumTJ": str(sJ), "sumTC_noA6": str(sCo), "sumTJ_noA6": str(sJo),
                           "branchE": "NS holds" if dE + sJ >= sC else "NS fails", "groupE": str(gE), "att": att})
            j += 1
    three = 0; n3 = 0
    for (S, js, G, P, N, EminG) in THREE:
        if N <= lim and G <= (m - P) // 2 + 1:
            three += 1 << (K - EminG - 1); n3 += 1
    tail = Fr(287, 10 ** 7) if m >= 36 else Fr(0)
    row = {"m": m, "groups": groups, "three": str(three), "n3": n3, "tail": str(tail)}
    for key in tot:
        U = Fr(tot[key] + three, 1 << K) + tail
        NP = 2 * ((U * 2 ** (m - 1)).numerator // (U * 2 ** (m - 1)).denominator)
        row["U_" + key] = str(U); row["NP_" + key] = NP
    results[m] = row
    print(m, "NP*(exact X_5) =", row["NP_E"], " NP*(sum of maxima for 5 too) =", row["NP_S"], " without A6 =", row["NP_E_noA6"],
          " t =", round(time.time() - t0, 1), flush=True)
json.dump({"K": K, "rows": results}, open(OUT, "w"))
print("done", round(time.time() - t0, 1))
