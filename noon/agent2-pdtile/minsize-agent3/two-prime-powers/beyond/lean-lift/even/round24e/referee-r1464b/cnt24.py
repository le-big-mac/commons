# Referee's own exact counter (written from the definitions; no code of the author's).
# A signing eps of a multiset M in Z_n is bad at d | n iff sum_b eps_b zeta_d^b = 0.
# Exact test: zeta_d = prod over prime powers q || d of zeta_q; Z[zeta_q] has the basis
# zeta_q^(r0) * omega^t (r0 mod q/p, 0 <= t <= p-2), omega = zeta_q^(q/p), with omega^(p-1) = -sum_{t<p-1} omega^t.
# Each element is an integer vector in the tensor basis; a signing is bad iff the signed sum of vectors is 0.
# The test is made on a column basis (exact integer elimination) through mixed-radix integer keys (no modulus,
# no floating point), meeting two halves.
import sys, math, time, random
import numpy as np
from math import comb

def factor(n):
    f = []
    p = 3
    if n % 2 == 0:
        raise ValueError
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p; a += 1
            f.append((p, a))
        p += 2
    if n > 1:
        f.append((n, 1))
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [x * p ** k for x in ds for k in range(a + 1)]
    return sorted(ds)

def elem_vector(b, fac):
    vec = {(): 1}
    for (p, a) in fac:
        q = p ** a
        r = b % q
        r0 = r % (q // p)
        t = r // (q // p)
        if t < p - 1:
            comp = [((p, r0, t), 1)]
        else:
            comp = [((p, r0, s), -1) for s in range(p - 1)]
        new = {}
        for key, val in vec.items():
            for k2, v2 in comp:
                new[key + (k2,)] = val * v2
        vec = new
    return vec

def pivot_columns(cols, maxrank):
    basis = []
    piv = []
    for c in cols:
        v = list(c)
        for (w, pos) in basis:
            a = v[pos]
            if a != 0:
                bq = w[pos]
                v = [bq * x - a * y for x, y in zip(v, w)]
        g = 0
        for x in v:
            g = math.gcd(g, x)
        if g:
            v = [x // g for x in v]
            pos = next(i for i, x in enumerate(v) if x)
            basis.append((v, pos))
            piv.append(c)
            if len(piv) == maxrank:
                break
    return piv

def half_sums(h):
    L = np.zeros(1, dtype=np.int64)
    for x in h:
        L = np.concatenate([L + x, L - x])   # bit set = sign -1
    return L

def bad_idx(M, d):
    """sorted indices (bit b set = sign -1 on element b) of the signings of M that are bad at d"""
    m = len(M)
    fac = factor(d)
    res = sorted(set(b % d for b in M))
    rvec = {r: elem_vector(r, fac) for r in res}
    coords = set()
    for r in res:
        coords.update(rvec[r].keys())
    colset = {}
    for c in coords:
        col = tuple(rvec[r].get(c, 0) for r in res)
        if any(col):
            if next(x for x in col if x) < 0:
                col = tuple(-x for x in col)
            colset[col] = 1
    piv = pivot_columns(list(colset), len(res))
    # element rows of the pivot columns
    pos = {r: i for i, r in enumerate(res)}
    rows = [[c[pos[b % d]] for c in piv] for b in M]     # m x rank, entries small
    for row in rows:
        for x in row:
            assert abs(x) <= 1
    B = 2 * m + 1
    kd = int(63 * math.log(2) / math.log(B))
    assert B ** kd < 2 ** 63
    hl = m // 2
    cand = None
    nk = max(1, (len(piv) + kd - 1) // kd)
    for k in range(nk):
        h = [sum(row[k * kd + t] * B ** t for t in range(min(kd, len(piv) - k * kd))) for row in rows]
        L = half_sums(h[:hl]); U = half_sums(h[hl:])
        if cand is None:
            S = U[:, None] + L[None, :]
            cand = np.flatnonzero(S.ravel() == 0)
            del S
        else:
            cu = cand >> hl; cl = cand & ((1 << hl) - 1)
            cand = cand[(U[cu] + L[cl]) == 0]
    return cand

def sums_table(m):
    s = np.zeros(1, dtype=np.int16)
    for b in range(m):
        s = np.concatenate([s + 1, s - 1])
    return s

def bad_float(M, d):
    """second arithmetic for the self-test: complex evaluation"""
    z = np.exp(2j * np.pi * np.array([b % d for b in M]) / d)
    S = np.zeros(1, dtype=np.complex128)
    for x in z:
        S = np.concatenate([S + x, S - x])
    return np.flatnonzero(np.abs(S) < 1e-7)

def selftest(seconds=40, seed=1):
    rnd = random.Random(seed)
    t0 = time.time(); nm = 0; nd = 0; nbad = 0
    mods = [45, 75, 105, 135, 225, 315, 405, 525, 675, 945, 1155, 1575, 2025, 3465, 4725]
    while time.time() - t0 < seconds:
        n = rnd.choice(mods)
        m = rnd.choice([6, 8, 10, 11, 12, 13, 14])
        ds = divisors(n)
        pal = [rnd.randrange(n) for _ in range(rnd.choice([2, 3, 4, 6]))]
        M = []
        for _ in range(m):
            if rnd.random() < 0.6:
                d = rnd.choice(ds)
                M.append((rnd.choice(pal) + d * rnd.randrange(n // d)) % n)
            else:
                M.append(rnd.randrange(n))
        if rnd.random() < 0.5:
            M = M[: m // 2] * 2
            M = M[:m]
        for d in ds:
            a = bad_idx(M, d); b = bad_float(M, d)
            assert len(a) == len(b) and (a == b).all(), (M, n, d)
            nd += 1; nbad += len(a)
        nm += 1
    print("selftest: exact keys equal the complex evaluation at every divisor (asserted): %d multisets, %d pairs (multiset, divisor), %d bad signings in all, %d s" % (nm, nd, nbad, time.time() - t0))

FAIL = []
def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("   *** FAILED: " + msg)

def classes_at(M, q):
    c = {}
    for b in M:
        c[b % q] = c.get(b % q, 0) + 1
    return sorted(c.values(), reverse=True)

LISTS18 = {(4, 4, 4, 4, 2): (512, 8192, 32, 8864), (6, 4, 4, 2, 2): (480, 8352, 32, 9024), (6, 6, 2, 2, 2): (450, 7830, 32, 8502),
           (8, 4, 2, 2, 2): (448, 7840, 32, 8512), (10, 2, 2, 2, 2): (420, 7332, 64, 8676)}

def row(B, n, label="", verbose=True):
    """B: list of 24 residues; exact count and all checks of Statements 4 to 6 on it"""
    t0 = time.time()
    assert len(B) == 24
    f = dict(factor(n)); K = f.get(3, 0); n1 = n // 3 ** K
    # split level
    j0 = None
    for j in range(1, K + 1):
        cl = {}
        for b in B:
            cl.setdefault(b % 3 ** j, []).append(b)
        if len(cl) > 1:
            j0 = j; break
    assert j0 is not None, "no split level"
    sizes = sorted((len(v) for v in cl.values()), reverse=True)
    assert sizes == [14, 6, 4], sizes
    byz = sorted(cl.values(), key=len, reverse=True)
    X, Y, Z = byz
    Bo = X + Y + Z          # bits 0-13 X, 14-19 Y, 20-23 Z
    NS = 1 << 24
    sX = sums_table(14).astype(np.int8); sY = sums_table(6).astype(np.int8); sZ = sums_table(4).astype(np.int8)
    SX = np.broadcast_to(sX[None, None, :], (16, 64, 16384)).reshape(-1)
    SY = np.broadcast_to(sY[None, :, None], (16, 64, 16384)).reshape(-1)
    SZ = np.broadcast_to(sZ[:, None, None], (16, 64, 16384)).reshape(-1)
    F0 = (SX + SY + SZ) == 0
    check(int(F0.sum()) == 2704156, "sum 0 count")
    bad = np.zeros(NS, dtype=bool); N = np.zeros(NS, dtype=bool); II = np.zeros(NS, dtype=bool); III = np.zeros(NS, dtype=bool)
    es = divisors(n1)
    nlow = 0
    for e in es:
        ie = bad_idx(Bo, e)
        bad[ie] = True
        Ee = None
        if e > 1:
            N[ie] = True
        for v in range(1, K + 1):
            idx = bad_idx(Bo, 3 ** v * e)
            bad[idx] = True
            if v < j0:
                if Ee is None:
                    Ee = np.zeros(NS, dtype=bool); Ee[ie] = True
                nlow += len(idx)
                check(bool(Ee[idx].all()), "a signing bad at 3^v e, v < j0, is not bad at e")
            elif v == j0:
                II[idx] = True
            else:
                III[idx] = True
    nbad = int(bad.sum())
    check(bool(bad[F0].all()), "a signing of sum 0 not bad")
    Np = N & ~F0
    E = (SX == SY) & (SY == SZ) & (SX != 0)
    nE = int(E.sum())
    check(nE == 384384, "|E| = %d" % nE)
    check(bool(II[E].all()), "E not inside II")
    Sp = II & ~F0 & ~E
    IIIo = III & ~F0 & ~Np
    cover = E | Sp | IIIo | Np
    check(bool((cover == (bad & ~F0)).all()), "the cover is not an equality of sets")
    out = nbad - 2704156
    # disjoint pieces in the order E, S' outside N', IIIo outside the two, N'
    p_S = int((Sp & ~Np).sum()); p_III = int((IIIo & ~E & ~Sp).sum()); p_N = int(Np.sum())
    nS = int(Sp.sum()); nIIIo = int(IIIo.sum()); nIIIF = int((III & ~F0).sum())
    check(nE + p_S + p_III + int((Np & ~E).sum()) == out, "pieces do not add up")
    # ---- the pairs on the two classes alone
    BX = {}; BY = {}
    for d in divisors(n):
        a = np.zeros(16384, dtype=bool); a[bad_idx(X, d)] = True; BX[d] = a
        a = np.zeros(64, dtype=bool); a[bad_idx(Y, d)] = True; BY[d] = a
    Pm = np.zeros((64, 16384), dtype=bool)
    for e in es:
        G = np.zeros((64, 16384), dtype=bool)
        for e2 in divisors(e):
            G |= BY[e2][:, None] & BX[e2][None, :]
        for v in range(1, K + 1):
            d = 3 ** v * e
            Pm |= (BY[d][:, None] & BX[d][None, :]) & ~G
    Pm &= (sY[:, None].astype(np.int16) + sX[None, :]) != 0
    nP = int(Pm.sum())
    check(nP <= 11896, "|P| = %d > 11896" % nP)
    i3 = np.flatnonzero(IIIo)
    xi = i3 & 16383; yi = (i3 >> 14) & 63; zi = i3 >> 20
    check(bool(Pm[yi, xi].all()), "a signing of III° whose parts on X, Y are not a pair of P(X,Y)")
    check(bool((sZ[zi] == 0).all()), "a signing of III° with part on Z not of sum 0")
    occ = len(np.unique(yi.astype(np.int64) * 16384 + xi))
    check(nIIIo <= 6 * occ <= 6 * nP <= 71376, "|III°| <= 6 occ <= 6|P| <= 71376")
    # part on Z bad at every divisor of d: the bad signings of Z at each divisor
    zb = {d: set(bad_idx(Z, d).tolist()) for d in divisors(n)}
    zok = all(zb[d] <= zb[d2] for d in divisors(n) for d2 in divisors(d))
    check(zok, "(P3) for Z: bad at d but not at a divisor of d")
    check(all(sZ[i] == 0 for d in zb for i in zb[d]), "(P3) for Z: a bad signing of Z with sum not 0")
    # ---- Lemma S
    A = X + Z; A2 = X + Y; YZ = Y + Z
    def Nset(M):
        m = len(M); a = np.zeros(1 << m, dtype=bool)
        for e in es:
            a[bad_idx(M, e)] = True
        s = sums_table(m)
        return a, a & (s != 0), s
    NA, NAp, sA = Nset(A); NA2, NA2p, sA2 = Nset(A2); NYZ, NYZp, sYZ = Nset(YZ)
    check(int(NYZp.sum()) <= 2, "|N'(Y u Z)| > 2")
    check(int(NAp.sum()) <= 544, "|N'(A)| > 544"); check(int(NA2p.sum()) <= 2178, "|N'(A')| > 2178"); check(p_N <= 30928, "|N'(B)| > 30928")
    iA = np.flatnonzero(NAp)
    zpart = iA >> 14
    pc = np.array([bin(z).count("1") for z in range(16)])
    tau = -(4 - 2 * pc[zpart])
    wt = np.array([comb(6, (6 + t) // 2) for t in tau]) if len(iA) else np.zeros(0, dtype=int)
    Wp = int((wt + 1).sum()); Wsum = int(wt.sum())
    iS = np.flatnonzero(Sp)
    xs = iS & 16383; ys = (iS >> 14) & 63; zs = iS >> 20
    eta = xs | ((15 - zs) << 14); theta = xs | ((63 - ys) << 14); th1 = ys | ((15 - zs) << 6)
    check(bool(NA[eta].all()) and bool(NA2[theta].all()) and bool(NYZ[th1].all()), "(G): a signing of S' whose three unions are not all in N")
    eqYZ = sY[ys] == sZ[zs]
    ka = eqYZ
    check(bool(NAp[eta[ka]].all()), "kind (a): eta' not in N'(A)")
    check(bool((sY[ys[ka]] != sX[xs[ka]]).all()), "kind (a): three equal sums")
    rest = ~eqYZ
    check(bool(NYZp[th1[rest]].all()), "sigma(Y) != sigma(Z) but theta_1 not in N'(Y u Z)")
    kb1 = rest & NAp[eta]
    kb2 = rest & ~NAp[eta]
    check(bool((sX[xs[kb2]] == sZ[zs[kb2]]).all()), "kind (b2): sigma(X) != sigma(Z)")
    check(bool(NA2p[theta[kb2]].all()), "kind (b2): theta not in N'(A')")
    na, nb1, nb2 = int(ka.sum()), int(kb1.sum()), int(kb2.sum())
    check(len(np.unique(eta[kb1])) == nb1, "kind (b1): eta' does not give eps")
    check(len(np.unique(theta[kb2])) == nb2, "kind (b2): theta does not give eps")
    # kind (a): for each eta' at most w(tau(eta')) signings
    if na:
        u, cnt = np.unique(eta[ka], return_counts=True)
        zp = u >> 14
        wmax = np.array([comb(6, (6 - (4 - 2 * pc[z])) // 2) for z in zp])
        check(bool((cnt <= wmax).all()), "kind (a): an eta' serves more than w(tau) signings")
    check(nS <= Wp + int(NA2p.sum()), "|S'| > W+(A) + |N'(A')|")
    check(nb1 <= int(NAp.sum()) and nb2 <= int(NA2p.sum()), "kinds (b1), (b2) against |N'(A)|, |N'(A')|")
    check(Wp <= 9576, "W+(A) = %d > 9576" % Wp)
    if int(NYZp.sum()) == 0:      # the like of R1264's Remark B4 (not in the text): only kind (a), weights w alone
        check(nb1 == 0 and nb2 == 0 and nS <= Wsum, "N'(Y u Z) empty, but a kind (b) or |S'| > sum of w")
    check(nS <= 11754, "|S'| > 11754")
    check(out <= 498442, "outside F_0: %d > 498442" % out)
    # the structure of A at 5 (Lemma S (2))
    k5 = f.get(5, 0)
    P5 = np.zeros(1 << 18, dtype=bool); pure = {}
    for k in range(1, k5 + 1):
        a = np.zeros(1 << 18, dtype=bool); a[bad_idx(A, 5 ** k)] = True; a &= (sA != 0); pure[k] = a; P5 |= a
    nP5 = int(P5.sum()); nNA = int(NAp.sum())
    case = ""
    if nP5 <= 168:
        case = "|N_5(A) minus F_0| = %d <= 168" % nP5
        check(nNA <= 456, "N18 (c): |N'(A)| > 456"); check(Wp <= 9576, "S(2) first case")
    elif nP5 <= 256:
        case = "168 < |N_5(A) minus F_0| = %d <= 256" % nP5
        check(nNA <= 288, "N18 (d): |N'(A)| > 288"); check(Wp <= 6048, "S(2) second case: W+ = %d > 6048" % Wp)
    else:
        i = min(k for k in pure if pure[k].any())
        lst = tuple(classes_at(A, 5 ** i))
        check(lst in LISTS18, "more than 256 but the list of A at 5^i is %s" % (lst,))
        check(len(set(b % 5 ** (i - 1) for b in A)) == 1, "A not in one class modulo 5^(i-1)")
        if lst in LISTS18:
            c5, w5, oth, wb = LISTS18[lst]
            npure = int(pure[i].sum())
            notp = int((NAp & ~pure[i]).sum())
            wpure = int((wt + 1)[pure[i][iA]].sum())
            check(npure == c5, "signings bad at 5^i outside F_0: %d, not %d" % (npure, c5))
            check(notp <= oth, "signings of N'(A) not bad at 5^i: %d > %d" % (notp, oth))
            check(wpure <= w5, "weights of the signings bad at 5^i: %d > %d" % (wpure, w5))
            check(Wp <= wb, "W+(A) = %d > %d under %s" % (Wp, wb, lst))
            zin = sorted((sum(1 for z in Z if z % 5 ** i == r) for r in set(b % 5 ** i for b in A)), reverse=True)
            case = "A one full group %s at 5^%d, Z by classes %s: %d signings bad at 5^%d outside F_0 with weights %d (bound %d); %d others (bound %d); W+ bound %d" % (lst, i, zin, npure, i, wpure, w5, notp, oth, wb)
    if verbose:
        print("%s Z_%d %s" % (label, n, sorted(B)))
        print("   split level %d; classes modulo 5: %s%s; modulo 7: %s" % (j0, classes_at(B, 5), ("; 25: %s" % classes_at(B, 25)) if n % 25 == 0 else "", classes_at(B, 7) if n % 7 == 0 else "-"))
        print("   bad signings %d; outside F_0 %d = %d (E) + %d (S' outside N'(B); all of S': %d; kinds (a) %d, (b1) %d, (b2) %d) + %d (III° ; III minus F_0: %d) + %d (N'(B)); signings bad below the split level: %d" % (nbad, out, nE, p_S, nS, na, nb1, nb2, p_III, nIIIF, p_N, nlow))
        print("   |P(X,Y)| = %d, pairs that occur in III°: %d; W+(A) = %d (sum of w alone %d), |N'(A)| = %d, |N'(A')| = %d, |N'(Y u Z)| = %d; %s; %d s" % (nP, occ, Wp, Wsum, nNA, int(NA2p.sum()), int(NYZp.sum()), case, time.time() - t0))
        sys.stdout.flush()
    return dict(bad=nbad, out=out, E=nE, S=p_S, Sall=nS, IIIo=nIIIo, N=p_N, P=nP, Wp=Wp, NA=nNA, NA2=int(NA2p.sum()), a=na, b1=nb1, b2=nb2, case=case, P5=nP5)

def crt(rs, ms):
    x = 0; M = 1
    for r, m in zip(rs, ms):
        # solve x' = x mod M, x' = r mod m
        inv = pow(M, -1, m)
        x = x + M * (((r - x) * inv) % m)
        M *= m
    return x % M

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "selftest":
        selftest(int(sys.argv[2]) if len(sys.argv) > 2 else 40)
    elif mode == "count":
        n = int(sys.argv[2]); B = [int(x) for x in sys.argv[3].split(",")]
        t0 = time.time(); bad = np.zeros(1 << len(B), dtype=bool)
        for d in divisors(n):
            bad[bad_idx(B, d)] = True
        print("Z_%d %s: %d bad signings of %d; %d s" % (n, B, int(bad.sum()), 1 << len(B), time.time() - t0))
    elif mode == "named":
        V3 = [17502, 49575, 58574, 70229, 124176, 125389, 162351, 200009, 218944, 242028, 332478, 427200]
        V0 = [492, 492, 756, 756, 783, 783, 1950, 1950, 2189, 2189, 3888, 3888, 4394, 4394, 5106, 5106, 6319, 6319, 6319, 6319, 7050, 7050, 7544, 7544]
        v3 = sorted(V3 * 2)
        print("V3 modulo 8505 equals the coordinator's multiset as a multiset:", sorted(b % 8505 for b in v3) == sorted(V0))
        which = sys.argv[2] if len(sys.argv) > 2 else "all"
        if which in ("all", "a"):
            row(V0, 8505, "the best multiset known (text: 3196396 = 2704156 + 384384 + 8160 + 71136 + 28560)")
            row([b % 42525 for b in v3], 42525, "Remark L (1) reduced modulo 42525 (text: 3197260)")
            base = [0, 1, 84, 87, 136, 249, 261, 271, 327, 333]
            for four in (326, 245, 2, 83, 164):
                row(sorted(base * 2 + [four] * 4), 405, "Remark L (4), four equal elements at %d (class %d modulo 5)" % (four, four % 5))
        if which in ("all", "b"):
            row(v3, 467775, "Remark L (1), twelve pairs (text: 3197268 = 2704156 + 384384 + 8160 + 71136 + 29432)")
        print("FAILURES:", len(FAIL), FAIL)
