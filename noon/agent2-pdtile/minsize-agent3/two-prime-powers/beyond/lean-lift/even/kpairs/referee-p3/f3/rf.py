# Referee copy F3: evaluator from the definitions, and the checks of Lemma 1, Theorem 2 (a), (b),
# Propositions 4 and 5 of kpairs/p3/result.md.  Nothing imported from the author's folder.
import sys, time, random
import numpy as np
from fractions import Fraction
from math import gcd, comb
from collections import Counter

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def primes(n):
    out = []; p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    return out

_cyc = {}
def polydiv(a, b):
    a = a[:]; db = len(b) - 1; q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]; q[i - db] = c
        if c:
            for j in range(db + 1): a[i - db + j] -= c * b[j]
    assert all(x == 0 for x in a[:db]) and b[-1] == 1
    return q
def cyclo(n):
    if n in _cyc: return _cyc[n]
    num = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n: num = polydiv(num, cyclo(d))
    _cyc[n] = num; return num
_pow = {}
def powtab(d):
    if d in _pow: return _pow[d]
    phi = cyclo(d); m = len(phi) - 1
    rows = []; cur = [0] * m; cur[0] = 1
    for k in range(d):
        rows.append(cur[:])
        top = cur[-1]; cur = [0] + cur[:-1]
        if top:
            for j in range(m): cur[j] -= top * phi[j]
    _pow[d] = np.array(rows, dtype=np.float64); return _pow[d]

_ss = {}
def signspace(mults):
    if mults in _ss: return _ss[mults]
    n = len(mults); N = 1
    for m in mults: N *= (m + 1)
    S = np.empty((N, n)); w = np.ones(N, dtype=np.int64); rep = 1
    ar = np.arange(N)
    for i, m in enumerate(mults):
        vals = np.array([m - 2 * k for k in range(m + 1)], dtype=np.float64)
        ws = np.array([comb(m, k) for k in range(m + 1)], dtype=np.int64)
        idx = (ar // rep) % (m + 1)
        S[:, i] = vals[idx]; w = w * ws[idx]; rep *= (m + 1)
    if len(_ss) > 6: _ss.clear()
    _ss[mults] = (S, w); return S, w

def evalat(S, res, coef, Lm, only=None):
    """for every d | Lm: (exists, value) of v_d for the signed sum  sum coef_i * s_i * X^(res_i)."""
    out = {}
    c = np.array(coef, dtype=np.float64)
    for d in (only if only is not None else divisors(Lm)):
        P = powtab(d)
        M = P[[b % d for b in res]] * c[:, None]
        Y = S @ M
        if Y.shape[1] > 1: ex = ~np.any(Y[:, 1:] != 0, axis=1)
        else: ex = np.ones(len(S), dtype=bool)
        out[d] = (ex, -Y[:, 0])
    return out

def first_occ(cols):
    out = []
    for j, (mj, vj) in enumerate(cols):
        f = mj.copy()
        for k in range(j):
            mk, vk = cols[k]
            f &= ~(mk & (vk == vj))
        out.append(f)
    return out
def ndistinct(cols, N):
    t = np.zeros(N, dtype=np.int64)
    for f in first_occ(cols): t += f
    return t
def member(v, cols, N):
    t = np.zeros(N, dtype=bool)
    for mk, vk in cols: t |= (mk & (vk == v))
    return t
def par(v, rr): return np.mod(v - rr, 2) == 0

FAILS = []
C = Counter()
def chk(cond, msg, ctx):
    C['chk:' + msg] += 1
    if not cond:
        FAILS.append((msg, ctx)); print("FAIL", msg, ctx, flush=True)
    return cond
def cn(n): return Fraction(comb(n, n // 2), 2 ** n) if n % 2 == 0 else Fraction(0)

def analyze(L, atoms, kind='', quiet=True):
    res = [a[0] % L for a in atoms]; mult = tuple(a[1] for a in atoms)
    r = sum(mult); n = len(atoms)
    assert L % 3 == 0 and L % 2 == 1
    M0 = L
    while M0 % 3 == 0: M0 //= 3
    S, w = signspace(mult); N = len(S); tot = 1 << r
    ctx = (L, tuple(zip(res, mult)), kind)
    def E(X): return Fraction(int(np.dot(w, np.asarray(X).astype(np.int64))), tot)
    cls = [b % 3 for b in res]
    i0 = [i for i in range(n) if cls[i] == 0]; i1 = [i for i in range(n) if cls[i] == 1]; i2 = [i for i in range(n) if cls[i] == 2]
    n1 = sum(mult[i] for i in i1); n2 = sum(mult[i] for i in i2)
    def ind(idx):
        s = set(idx); return [1 if i in s else 0 for i in range(n)]
    one = [1] * n
    divs = divisors(L); D0s = divisors(M0)
    C0 = [d for d in divs if d % 3]; C1 = [d for d in divs if d % 3 == 0 and d % 9]; C2 = [d for d in divs if d % 9 == 0]
    ev = evalat(S, res, one, L)
    evb = evalat(S, [b % M0 for b in res], one, M0)          # D-bar from the definition
    for d in D0s:
        chk(np.array_equal(ev[d][0], evb[d][0]) and np.array_equal(ev[d][1][ev[d][0]], evb[d][1][evb[d][0]]), 'v_d(D)=v_d(Dbar)', ctx)
    val = {d: ev[d][1] for d in divs}; ex = {d: ev[d][0] for d in divs}
    sp = {d: ex[d] & par(val[d], r) for d in divs}
    Acols = [(evb[d][0] & par(evb[d][1], r), evb[d][1]) for d in C0]
    nA = ndistinct(Acols, N)
    inA = {d: member(val[d], Acols, N) for d in C1 + C2}
    Tcols = [(sp[d] & ~inA[d], val[d]) for d in C1]
    Tfirst = first_occ(Tcols); nT = sum([f.astype(np.int64) for f in Tfirst]) if Tfirst else np.zeros(N, dtype=np.int64)
    C01all = [(ex[d], val[d]) for d in C0 + C1]
    Rcols = [(sp[d] & ~member(val[d], C01all, N), val[d]) for d in C2]
    Rfirst = first_occ(Rcols)
    nR = np.zeros(N, dtype=np.int64)
    for f in Rfirst: nR += f
    nV = ndistinct([(sp[d], val[d]) for d in divs], N)
    chk(np.array_equal(nV, nA + nT + nR), 'L1(i) #V=#A+#T+#R', ctx)
    s1 = S[:, i1].sum(axis=1) if i1 else np.zeros(N); s2 = S[:, i2].sum(axis=1) if i2 else np.zeros(N)
    v1 = val[1]
    chk(bool(np.all(ex[1])), 'v_1 exists', ctx)
    chk(np.array_equal(ex[3], s1 == s2) and bool(np.all(val[3][ex[3]] == (v1 + 3 * s1)[ex[3]])), 'v_3 iff s1=s2, v_3=v_1+3s1', ctx)
    def new(d):
        m = ex[d].copy()
        for p in primes(d): m &= ~(ex[d // p] & (val[d // p] == val[d]))
        return m
    N3 = np.zeros(N, dtype=np.int64); N3o = np.zeros(N, dtype=np.int64); nwA = 0
    for d in C1:
        if d > 3:
            nw = new(d) & sp[d]
            N3 += nw; N3o += (nw & ~inA[d]); nwA += int(np.count_nonzero(nw & inA[d]))
    t1ev = (s1 == s2) & (s1 != 0)
    b3 = t1ev & ~inA[3]
    v3A = int(np.count_nonzero(t1ev & sp[3] & inA[3]))
    chk(bool(np.all(nT <= b3.astype(np.int64) + N3o)), 'L1(ii)', ctx)
    C['L1(ii) strict at some signing'] += int(np.any(nT < b3.astype(np.int64) + N3o))
    if v3A:
        C['dec with v_3 in A (clause used)'] += 1
        if r <= 16: print('V3-IN-A', ctx, 'rows', v3A, flush=True)
    if nwA:
        C['dec with new value at 3m in A (clause used)'] += 1
        if r <= 16: print('NEW-AT-3m-IN-A', ctx, 'rows', nwA, flush=True)
    # inner decoration and flatness
    evp = evalat(S, [res[i] // 3 if cls[i] == 0 else 0 for i in range(n)], ind(i0), L // 3)
    need = C2 if not (n1 == 2 and n2 == 2 and len(i1) == 2 and len(i2) == 2) else divs
    e1 = evalat(S, res, ind(i1), L, only=need); e2 = evalat(S, res, ind(i2), L, only=need)
    fl1 = {d: e1[d][0] & (e1[d][1] == 0) for d in need}; fl2 = {d: e2[d][0] & (e2[d][1] == 0) for d in need}
    Fev = np.zeros(N, dtype=bool)
    for d in C2:
        fl = fl1[d] & fl2[d]; Fev |= fl
        exs = fl & evp[d // 3][0]
        chk(np.array_equal(ex[d], exs) and bool(np.all(val[d][exs] == evp[d // 3][1][exs])), 'stripping at 9|d', ctx)
    rp = r - n1 - n2
    dp = divisors(L // 3)
    pcols = [(evp[d][0] & par(evp[d][1], rp), evp[d][1]) for d in dp]
    nVp = ndistinct(pcols, N)
    for (m, d) in zip(Rfirst, C2):   # first sentence of (iii): a value in R is v_(d/3)(D') with both classes flat at d, and not in A
        chk(bool(np.all((fl1[d] & fl2[d] & evp[d // 3][0] & (evp[d // 3][1] == val[d]) & ~inA[d])[m])), 'L1(iii) first sentence', ctx)
    K = E(nV); Kb = E(nA); ET = E(nT); ER = E(nR); Kp = E(nVp)
    out = dict(K=K, Kb=Kb, ET=ET, ER=ER, Kp=Kp, r=r, n1=n1, n2=n2)
    C['dec'] += 1; C['signings(rows)'] += N; C['signings(2^r)'] += tot
    C['L=%d' % L] += 1; C['(n1,n2)=(%d,%d)' % (n1, n2)] += 1; C['kind:' + kind] += 1; C['r=%d' % r] += 1
    if ER > 0: C['dec with R nonempty'] += 1
    if ET > E(t1ev & sp[3]): C['dec with T beyond v_3'] += 1
    if (n1 + n2) % 2 == 0:
        z = (s1 + s2 == 0).astype(np.int64)
        chk(bool(np.all(nR <= Fev * (nVp - z))), 'L1(iii) #R<=[F](#V(D\')-[s1+s2=0])', ctx)
        C['L1(iii) tested (n1+n2 even)'] += 1
    if n1 % 2 == 0 and n2 % 2 == 0:
        t1 = E(t1ev); u3 = E(N3); u3o = E(N3o); t1o = E(b3)
        PF = E(Fev); PZp = E(Fev & (s1 + s2 == 0)); PZ = E(Fev & (s1 == 0) & (s2 == 0))
        chk(E(Fev * nVp) == PF * Kp, 'E[F]#V\'=P(F)K(D\')', ctx)
        rb_o = Kb + t1o + u3o + PF * Kp - PZp; rb = Kb + t1 + u3 + PF * Kp - PZp; rbZ = Kb + t1 + u3 + PF * Kp - PZ
        chk(K <= rb_o, 'T2(b) refined', ctx); chk(rb_o <= rb, 'T2(b) refined<=plain', ctx); chk(K <= rb, 'T2(b)', ctx); chk(K <= rbZ, 'T2(b) with Z', ctx)
        C['T2(b) tested'] += 1; C['T2(b) equality'] += (K == rb); C['T2(b) refined equality'] += (K == rb_o)
        if PF > PZ: C['dec with P(G)>0'] += 1
        if u3 > 0: C['dec with u_3>0'] += 1
        out.update(t1=t1, u3=u3)
        if n1 in (2, 4) and n2 in (2, 4):
            cc = cn(n1) * cn(n2)
            ra = Kb + t1 + u3 + cc * (Kp - 1); rao = Kb + t1o + u3o + cc * (Kp - 1)
            chk(K <= rao, 'T2(a) refined', ctx); chk(K <= ra, 'T2(a)', ctx)
            C['T2(a) tested'] += 1; C['T2(a) equality'] += (K == ra)
            # side fact (NOT claimed): K_3(D) <= t_1 + u_3 + c c K_3(D')
            Kpb = E(ndistinct([(evp[d][0] & par(evp[d][1], rp), evp[d][1]) for d in D0s], N))
            K3p = Kp - Kpb if (L // 3) % 3 == 0 else Fraction(0)
            C['side form tested'] += 1
            if K - Kb > t1 + u3 + cc * K3p:
                C['side form VIOLATED'] += 1
                if C['side form VIOLATED'] <= 5: print('SIDE-VIOLATION (unclaimed form with D\')', ctx, 'K3(D)=', K - Kb, 'rhs=', t1 + u3 + cc * K3p, flush=True)
            out.update(K3p=K3p)
    if n1 == 2 and n2 == 2 and len(i1) == 2 and len(i2) == 2:
        a, a2 = res[i1[0]], res[i1[1]]; b, b2 = res[i2[0]], res[i2[1]]
        ea, ea2, eb, eb2 = S[:, i1[0]], S[:, i1[1]], S[:, i2[0]], S[:, i2[1]]
        # ---------------- Proposition 5
        f = gcd(gcd(L, a2 - a), b2 - b); f0 = f
        while f0 % 3 == 0: f0 //= 3
        Z0 = (ea == -ea2) & (eb == -eb2)
        C['P5 tested'] += 1
        if f % 9:
            chk(bool(np.all(nR == 0)), 'P5: 9 not| f => R empty', ctx); C['P5: 9 not| f'] += 1
            K3pp = Fraction(0)
        else:
            C['P5: 9 | f'] += 1
            if f != L: C['P5: 9 | f, f != L'] += 1
            for m in divisors(f): chk(bool(np.all((fl1[m] & fl2[m])[Z0])), 'P5: under Z0 pairs flat at every m | f', ctx)
            for m in divisors(f0):
                chk(np.array_equal(evp[m][0][Z0], ex[m][Z0]) and bool(np.all(evp[m][1][Z0 & ex[m]] == val[m][Z0 & ex[m]])), 'P5: v_m(D\')=v_m(D), m | f0, under Z0', ctx)
            Lf = f // 3; ii = ind(i0)
            r2 = [(res[i] // 3) % Lf if cls[i] == 0 else 0 for i in range(n)]
            evpp = evalat(S, r2, ii, Lf); evpp0 = evalat(S, [x % f0 for x in r2], ii, f0)
            rpp = r - 4
            cols2 = [(evpp[d][0] & par(evpp[d][1], rpp), evpp[d][1]) for d in divisors(Lf)]
            cols20 = [(evpp0[d][0] & par(evpp0[d][1], rpp), evpp0[d][1]) for d in divisors(f0)]
            nV2 = ndistinct(cols2, N); nV20 = ndistinct(cols20, N)
            for (mk, vk) in cols20: chk(bool(np.all(member(vk, cols2, N)[mk])), 'P5: V(D\'\' mod f0) subset of V(D\'\')', ctx)
            chk(bool(np.all(nR <= Z0 * (nV2 - nV20))), 'P5: #R<=[Z0](#V(D\'\')-#V(D\'\' mod f0))', ctx)
            for (m, d) in zip(Rfirst, C2):
                v = val[d]
                chk(bool(np.all(Z0[m])) and bool(np.all(member(v, cols2, N)[m])) and not bool(np.any(member(v, cols20, N)[m])), 'P5: R in V(D\'\') minus V(D\'\' mod f0)', ctx)
            K3pp = E(nV2) - E(nV20)
            chk(ER <= K3pp / 4, 'P5: E#R<=K3(D\'\')/4', ctx)
            chk(K - Kb <= ET + K3pp / 4, 'P5: K3(D)<=E#T+K3(D\'\')/4', ctx)
            chk(K - Kb == ET + ER, 'K3=E#T+E#R', ctx)
            C['P5 equality (E#R = K3(D\'\')/4)'] += (ER == K3pp / 4)
            if K3pp > 0: C['P5: K3(D\'\')>0'] += 1
            if K3pp < Kp - 1: C['P5: K3(D\'\')/4 < (K(D\')-1)/4 (smaller than T2(a) term)'] += 1
            if E(nV20) > 1: C['P5: D\'\' has value != v_1 at divisor of f0'] += 1
            # does D'' have its own T and R ?
            if Lf % 3 == 0:
                c0 = [d for d in divisors(Lf) if d % 3]; c1 = [d for d in divisors(Lf) if d % 3 == 0 and d % 9]; c2 = [d for d in divisors(Lf) if d % 9 == 0]
                A2 = [(evpp[d][0] & par(evpp[d][1], rpp), evpp[d][1]) for d in c0]
                nT2 = ndistinct([(evpp[d][0] & par(evpp[d][1], rpp) & ~member(evpp[d][1], A2, N), evpp[d][1]) for d in c1], N)
                eT2 = E(nT2); eR2 = K3pp - eT2
                if eT2 > 0: C['P5: D\'\' has own T'] += 1
                if eR2 > 0: C['P5: D\'\' has own R'] += 1
                if eT2 > 0 and eR2 > 0 and E(nV20) > 1: C['P5: D\'\' has T, R and value prime to 3 other than v_1'] += 1
        out.update(K3pp=K3pp, f=f)
        # ---------------- Proposition 4
        g1 = gcd(gcd(M0, b - a), b2 - a2); g2 = gcd(gcd(M0, b - a2), b2 - a); g = gcd(g1, g2)
        chk(g == gcd(gcd(gcd(M0, a2 - a), b - a), b2 - a), 'P4: g formula', ctx)
        chk((g1 == g) == ((a2 - a) % g1 == 0) and (g2 == g) == ((a2 - a) % g2 == 0), 'P4: g_i=g iff g_i | a\'-a', ctx)
        crossed = (g1 != g and g2 != g)
        C['P4 tested'] += 1; C['P4 crossed' if crossed else 'P4 uncrossed'] += 1
        if not crossed and g1 != g2: C['P4 uncrossed with g1 != g2'] += 1
        if crossed:
            def wit(u, v, x, y):   # prime powers p^i | M0 with u = x, v = y, x != y modulo p^i
                ps = set()
                for p in primes(M0):
                    q = p
                    while M0 % q == 0:
                        if (u - x) % q == 0 and (v - y) % q == 0 and (x - y) % q != 0: ps.add(p)
                        q *= p
                return ps
            P1 = wit(b, b2, a, a2); P2 = wit(b, b2, a2, a)
            chk(any(p != q and p >= 5 and q >= 5 for p in P1 for q in P2), 'P4: crossed parenthesis (two primes)', ctx)
        cF = [1 if cls[i] == 0 else (-1 if cls[i] == 1 else 0) for i in range(n)]
        rM = [x % M0 for x in res]
        evF = evalat(S, rM, cF, M0)
        cFp = [1 if cls[i] in (0, 1) else 0 for i in range(n)]
        evFp = evalat(S, rM, cFp, M0)
        rF = r - 2
        spF = {m: evF[m][0] & par(evF[m][1], rF) for m in D0s}; vF = {m: evF[m][1] for m in D0s}
        def KF(G): return E(ndistinct([(evFp[m][0] & par(evFp[m][1], rF), evFp[m][1]) for m in divisors(G)], N))
        pat1 = (ea == ea2) & (eb == ea) & (eb2 == ea)
        pat2 = (ea == -ea2) & (eb == ea) & (eb2 == ea2)
        pat3 = (ea == -ea2) & (eb == ea2) & (eb2 == ea)
        d1 = divisors(g1); d2 = divisors(g2)
        set1 = [(evF[m][0], vF[m]) for m in sorted(set(d1) | set(d2))]
        set2 = [(evF[m][0], vF[m]) for m in d1 if (a2 - a) % m]
        set3 = [(evF[m][0], vF[m]) for m in d2 if (a2 - a) % m]
        for (msk, d) in zip(Tfirst, C1):
            v = val[d]
            ok = (pat1 & member(v, set1, N)) | (pat2 & member(v, set2, N) & (v != v1)) | (pat3 & member(v, set3, N) & (v != v1))
            chk(bool(np.all(ok[msk])), 'P4(i)', ctx)
        C['P4(i): rows with T nonempty'] += int(np.count_nonzero(nT))
        if np.any(pat2 & (nT > 0)): C['P4: pattern 2 contributes'] += 1
        if np.any(pat3 & (nT > 0)): C['P4: pattern 3 contributes'] += 1
        if np.any(pat2 & (nT > 0)) and np.any(pat3 & (nT > 0)): C['P4: patterns 2 and 3 both contribute'] += 1
        V1 = [(spF[m], vF[m]) for m in d1]; V2 = [(spF[m], vF[m]) for m in d2]
        nU = ndistinct(V1 + V2, N)
        n1x = ndistinct([(spF[m] & (vF[m] != vF[1]), vF[m]) for m in d1 if (a2 - a) % m], N)
        n2x = ndistinct([(spF[m] & (vF[m] != vF[1]), vF[m]) for m in d2 if (a2 - a) % m], N)
        eq = (ea == ea2)
        J = E(eq * nU) / 4 + E((~eq) * (n1x + n2x)) / 4
        chk(ET <= J, 'P4 (J)', ctx); C['P4 (J) equality'] += (ET == J)
        KF1 = KF(g1); KF2 = KF(g2)
        chk(E(ndistinct(V1, N)) == KF1 and E(ndistinct(V2, N)) == KF2, 'P4: E#V_i = K(F mod g_i)', ctx)
        b2nd = Fraction(1, 8) + (KF1 - 1) / 4 + (KF2 - 1) / 4
        chk(ET <= b2nd, 'P4(ii)', ctx); C['P4(ii) equality'] += (ET == b2nd)
        if not crossed:
            bu = Fraction(1, 8) + (KF(max(g1, g2)) - 1) / 4
            chk(ET <= bu, 'P4(ii) uncrossed', ctx); C['P4(ii) uncrossed equality'] += (ET == bu)
        Gl = g1 * g2 // g
        Vg = [(evF[m][0], vF[m]) for m in divisors(g)]
        V2raw = [(evF[m][0], vF[m]) for m in d2]
        ncoin = ndistinct([(spF[m] & member(vF[m], V2raw, N) & ~member(vF[m], Vg, N), vF[m]) for m in d1], N)
        gam = E((~eq) * ncoin)
        b3rd = Fraction(1, 8) + (KF(Gl) - 1) / 4 + gam / 4
        chk(ET <= b3rd, 'P4(iii)', ctx); C['P4(iii) equality'] += (ET == b3rd)
        if gam > 0: C['P4: gamma > 0'] += 1
        if crossed:
            C['P4(iii) on crossed'] += 1
            if ET == Fraction(1, 8) + (KF(Gl) - 1) / 4: C['P4 crossed: E#T = 1/8+(K(F mod G)-1)/4'] += 1
            if ET > Fraction(1, 8) + (KF(Gl) - 1) / 4: C['P4 crossed: E#T > 1/8+(K(F mod G)-1)/4 (gamma needed)'] += 1
        if ET > Fraction(1, 8): C['P4: E#T > 1/8'] += 1
        out.update(g1=g1, g2=g2, crossed=crossed, gam=gam, KF1=KF1, KF2=KF2, KFG=KF(Gl), J=J)
    return out

def expand(atoms):
    o = []
    for (x, m) in atoms: o += [(x, 1)] * m
    return o
