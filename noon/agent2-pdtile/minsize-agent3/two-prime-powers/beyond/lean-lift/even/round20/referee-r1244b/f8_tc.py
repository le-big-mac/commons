# Referee's test of part 8 (first split (8,8,4)) of the text on (12,4,4).  Written from the definitions, not from the
# author's code.  Exact: a signing is bad at d iff  sum_b eps_b x^(b mod d) = 0  in  Z[zeta_d], and Z[zeta_d] is the
# tensor product of the Z[x]/Phi_(p^k)(x) over the prime powers p^k || d; the coordinates of x^r in the basis
# 1, x, ..., x^(phi-1) of Z[x]/Phi_(p^k) are a unit vector (r < phi) or -1 on s + j p^(k-1), j < p-1 (r = phi + s).
# So every element has an integer coordinate vector (entries -1, 0, 1), and a signing is bad at d iff the signed
# sum of the vectors is the zero vector.  The zero test is exact: the elements are split in two halves, the partial
# sums (entries between -h and h) are written in base 2h+1 into 64-bit keys (14 digits a key), and the two halves
# are compared key by key.  No floating point, no hashing with collisions.
import sys, time, random
import numpy as np

def factor(d):
    f = []
    p = 3
    while d > 1:
        k = 0
        while d % p == 0:
            d //= p; k += 1
        if k: f.append((p, k))
        p += 2
    return f

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def v_p(d, p):
    k = 0
    while d % p == 0:
        d //= p; k += 1
    return k

def axis_vec(r, p, k):
    q = p ** (k - 1); phi = (p - 1) * q
    v = np.zeros(phi, dtype=np.int64)
    r %= p ** k
    if r < phi:
        v[r] = 1
    else:
        s = r - phi
        for j in range(p - 1):
            v[s + j * q] = -1
    return v

def coords(elems, d):
    if d == 1:
        return np.ones((len(elems), 1), dtype=np.int64)
    fs = factor(d)
    cache = {}
    rows = []
    for b in elems:
        r = b % d
        if r not in cache:
            v = np.ones(1, dtype=np.int64)
            for p, k in fs:
                v = np.kron(v, axis_vec(r, p, k))
            cache[r] = v
        rows.append(cache[r])
    V = np.array(rows)
    V = V[:, V.any(axis=0)]
    if V.shape[1] > 1:
        V = np.unique(V, axis=1)
    return V

_signs = {}
def signs(h):
    if h not in _signs:
        idx = np.arange(1 << h)
        _signs[h] = (1 - 2 * ((idx[:, None] >> np.arange(h)) & 1)).astype(np.int64)   # bit set = sign -1
    return _signs[h]

def bad_at(elems, d, h1):
    """bool array [i, j]: i the signs of the first h1 elements, j of the others (bit t set = sign -1)"""
    m = len(elems); h2 = m - h1
    V = coords(elems, d)
    if V.shape[1] == 0:
        return np.ones((1 << h1, 1 << h2), dtype=bool)
    P1 = signs(h1) @ V[:h1]
    P2 = signs(h2) @ V[h1:]
    H = max(h1, h2); base = 2 * H + 1
    res = None
    for c0 in range(0, V.shape[1], 14):
        w = np.array([base ** t for t in range(min(14, V.shape[1] - c0))], dtype=np.int64)
        K1 = (P1[:, c0:c0 + 14] + H) @ w
        K2 = (H - P2[:, c0:c0 + 14]) @ w
        eq = K1[:, None] == K2[None, :]
        res = eq if res is None else (res & eq)
        if not res.any():
            break
    return res

def nprime(elems, n, h1):
    """N(M) minus F_0(M) for a sub-multiset: bad at some e | n prime to 3, sum not 0; and F_0"""
    f0 = bad_at(elems, 1, h1)
    acc = np.zeros_like(f0)
    for e in divisors(n):
        if e > 1 and e % 3:
            acc |= bad_at(elems, e, h1)
    return acc & ~f0, f0

def live5(elems, n):
    """first live level of 5: (i_1, sorted sizes of the full groups, number of elements in groups that are not full)"""
    a = v_p(n, 5)
    for i in range(1, a + 1):
        groups = {}
        for b in elems:
            groups.setdefault(b % 5 ** (i - 1), []).append(b % 5 ** i)
        fulls = []; rest = 0
        for g in groups.values():
            cl = {}
            for r in g: cl[r] = cl.get(r, 0) + 1
            if len(cl) == 5: fulls.append(tuple(sorted(cl.values(), reverse=True)))
            else: rest += len(g)
        if fulls:
            return i, tuple(sorted(fulls, reverse=True)), rest
    return None, (), len(elems)

def one_group5(elems, n):
    """a level i of 5 at which all elements lie in one class modulo 5^(i-1) and meet five classes modulo 5^i:
       (i, dict residue -> size) or None"""
    a = v_p(n, 5)
    for i in range(1, a + 1):
        if len({b % 5 ** (i - 1) for b in elems}) > 1:
            return None
        cl = {}
        for b in elems:
            cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) == 5:
            return i, cl
    return None

HEAVY = {(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2)}

def split3(B, n):
    a = v_p(n, 3)
    for j in range(1, a + 1):
        cl = {}
        for b in B: cl.setdefault(b % 3 ** j, []).append(b)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
    return None, [list(B)]

S10 = signs(10)
SX = S10[:, :8].sum(1)                     # sigma(X) by i
SXP1 = S10[:, 8:].sum(1)                   # the two first elements of X' by i
SXP2 = S10[:, :6].sum(1)                   # the six last elements of X' by j
SZ = S10[:, 6:].sum(1)                     # sigma(Z) by j
SIGX = SX[:, None] + 0 * SZ[None, :]
SIGXP = SXP1[:, None] + SXP2[None, :]
SIGZ = 0 * SX[:, None] + SZ[None, :]
TOT = SIGX + SIGXP + SIGZ

def analyse(B, n):
    """all pieces of a multiset with first split (8,8,4); returns a dict and a list of violated assertions"""
    j0, cls = split3(B, n)
    if j0 is None or [len(c) for c in cls] != [8, 8, 4]:
        return None, []
    X, XP, Z = cls
    el = X + XP + Z
    F0 = TOT == 0
    N = F0.copy(); II = np.zeros_like(F0); III = np.zeros_like(F0); LOW = np.zeros_like(F0)
    for d in divisors(n):
        if d == 1: continue
        b = bad_at(el, d, 10)
        v = v_p(d, 3)
        if v == 0: N |= b
        elif v < j0: LOW |= b
        elif v == j0: II |= b
        else: III |= b
    bad = N | II | III | LOW
    viol = []
    def chk(cond, name):
        if not cond: viol.append(name)
    chk(not (LOW & ~N).any(), "R0: bad at d with 0 < v_3(d) < j_0 but not at a divisor prime to 3")
    NP = N & ~F0
    eq3 = (SIGX == SIGXP) & (SIGX == SIGZ)
    E = eq3 & ~F0
    chk(int(E.sum()) == 26656, "|E| = 26656")
    chk(not (E & ~II).any(), "E inside II")
    SP = II & ~F0 & ~eq3
    c1 = SP & (SIGX == SIGXP)
    c2 = SP & (SIGX != SIGXP) & (SIGX != SIGZ)
    c3 = SP & (SIGX != SIGXP) & (SIGX == SIGZ)
    chk(int(c1.sum() + c2.sum() + c3.sum()) == int(SP.sum()), "three cases cover S'")
    A = X + XP; U = X + Z; UP = XP + Z
    NA, _ = nprime(A, n, 8)          # [x, x']
    NU, _ = nprime(U, n, 8)          # [x, z]
    NUP, _ = nprime(UP, n, 8)        # [x', z]
    ii, jj = np.nonzero(SP)
    xb = ii & 255; xpb = (ii >> 8) | ((jj & 63) << 2); zb = jj >> 6
    inA = NA[xb, (~xpb) & 255]; inU = NU[xb, (~zb) & 15]; inUP = NUP[xpb, (~zb) & 15]
    k1 = c1[ii, jj]; k2 = c2[ii, jj]; k3 = c3[ii, jj]
    chk(bool((inU & inUP)[k1].all()), "case 1: theta in N'(U) and theta' in N'(U')")
    chk(bool((inA & inU)[k2].all()), "case 2: eta in N'(A) and theta in N'(U)")
    chk(bool((inA & inUP)[k3].all()), "case 3: eta in N'(A) and theta' in N'(U')")
    n1, n2, n3 = int(k1.sum()), int(k2.sum()), int(k3.sum())
    rowA = NA.sum(1); colA = NA.sum(0); rowU = NU.sum(1); rowUP = NUP.sum(1)
    TX = int((rowA * rowU).sum())
    TXP = int(sum(int(rowUP[y]) * int(colA[(~y) & 255]) for y in range(256) if rowUP[y]))
    KX = int(rowA.max()); KXP = int(colA.max())
    nA, nU, nUP = int(NA.sum()), int(NU.sum()), int(NUP.sum())
    chk(n1 <= 32, "case 1 <= 32"); chk(n2 <= TX, "case 2 <= T_X"); chk(n3 <= TXP, "case 3 <= T_X'")
    chk(TX <= min(4 * nA, 8 * KX), "T_X <= min(4|N'(A)|, 8 K_X)"); chk(TXP <= min(4 * nA, 8 * KXP), "T_X' <= min(4|N'(A)|, 8 K_X')")
    chk(TX <= (nU // 2) * nA and TXP <= (nUP // 2) * nA, "T <= (|N'(U)|/2) |N'(A)| (Remark R884' (1))")
    chk(nU <= 8 and nUP <= 8, "|N'(U)|, |N'(U')| <= 8")
    i1, fulls, rest = live5(A, n)
    if i1 is None:
        N5A = np.zeros_like(NA)
    else:
        N5A = bad_at(A, 5 ** i1, 8) & ~bad_at(A, 1, 8)
    n5 = int(N5A.sum())
    chk(not (N5A & ~NA).any(), "N_5(A) inside N'(A)")
    S = int(SP.sum())
    struct = "N5 empty"
    if n5:
        struct = "other"
        if rest == 0 and len(fulls) == 1 and fulls[0] in ((4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2)):
            struct = str(fulls[0])
        K5X = int(N5A.sum(1).max()); K5XP = int(N5A.sum(0).max())
        chk(nA <= n5 + 8, "|N'(A)| <= |N_5(A)| + 8"); chk(KX <= K5X + 8 and KXP <= K5XP + 8, "K <= K5 + 8")
        chk(S <= 656, "|S'| <= 656 if N_5(A) not empty")
        if struct == "(4, 4, 4, 2, 2)": chk(S <= 320 and K5X + K5XP <= 20 and n5 == 128, "(4,4,4,2,2): 320, 20, 128")
        elif struct == "(6, 4, 2, 2, 2)": chk(S <= 416 and K5X + K5XP <= 32 and n5 == 120, "(6,4,2,2,2): 416, 32, 120")
        elif struct == "(8, 2, 2, 2, 2)": chk(S <= 616 and K5X + K5XP <= 57 and n5 == 112, "(8,2,2,2,2): 616, 57, 112")
        else: chk(n5 <= 70 and nA <= 78, "other structures: |N_5| <= 70, |N'(A)| <= 78")
    else:
        chk(nA <= 96, "|N'(A)| <= 96 if N_5(A) empty"); chk(S <= 800, "|S'| <= 800 if N_5(A) empty")
    g = one_group5(el, n)
    kind5 = "not one group"
    if g is not None:
        sizes = tuple(sorted(g[1].values(), reverse=True))
        kind5 = "(4,4,4,4,4)" if sizes == (4,4,4,4,4) else ("heavy with a class of two" if sizes in HEAVY else
                 ("both parities" if len({s % 2 for s in sizes}) == 2 else "one group, other"))
        if sizes == (4,4,4,4,4):
            kz = tuple(sorted([sum(1 for z in Z if z % 5 ** g[0] == r) for r in g[1]], reverse=True))
            chk(S <= 320, "(4,4,4,4,4): |S'| <= 320")
            if kz != (2, 2, 0, 0, 0): chk(S <= 112, "(4,4,4,4,4), Z not two and two: |S'| <= 112")
    nN = int(NP.sum()); nIII = int((III & ~F0).sum()); out = int((bad & ~F0).sum()); tot = int(bad.sum())
    chk(nIII <= 4896, "|III minus F_0| <= 4896")
    chk(nN <= 2178, "|N'(B)| <= 2178")
    if kind5 != "(4,4,4,4,4)": chk(nN <= 2076, "|N'(B)| <= 2076 unless (4,4,4,4,4)")
    chk(S + nN <= 2876, "|S'| + |N'(B)| <= 2876"); chk(out <= 34428, "out <= 34428"); chk(tot <= 219190, "bad <= 219190")
    if nU <= 6 or nUP <= 6: chk(S <= 704, "Remark R884' (1): |S'| <= 704")
    both8 = (nU == 8 and nUP == 8 and n5 == 0)
    if both8: chk(kind5 in ("(4,4,4,4,4)", "heavy with a class of two", "both parities"), "Remark R884' (2): the three kinds")
    if both8:   # the referee's sharper list (report, section 5)
        chk(g is not None and (sizes in ((4,4,4,4,4), (6,4,4,4,2), (8,4,4,2,2), (6,6,4,2,2)) or sum(s % 2 for s in sizes) == 2),
            "referee's list under Remark R884' (2): (4,4,4,4,4), (6,4,4,4,2), (8,4,4,2,2), (6,6,4,2,2) or exactly two odd sizes")
        print("BOTH8", sizes if g is not None else None, flush=False)
    rec = dict(n=n, B=sorted(B), j0=j0, bad=tot, out=out, E=int(E.sum()), S=S, c1=n1, c2=n2, c3=n3, TX=TX, TXP=TXP, KX=KX, KXP=KXP,
               nA=nA, n5=n5, nU=nU, nUP=nUP, struct=struct, III=nIII, N=nN, kind5=kind5, both8=both8,
               SnotN=int((SP & ~NP).sum()), IIInotN=int((III & ~F0 & ~NP).sum()))
    return rec, viol

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

# ---------- families ----------
def tree3(rng, size, a, first):
    """residues modulo 3^a of a class of `size` elements, all = first modulo 3, in pairs, with a random 3-tree"""
    if a == 1: return [first] * size
    npairs = size // 2
    style = rng.randrange(6)
    out = []
    if style == 0:
        out = [first] * size
    elif style == 1:      # split at level 2 by pairs: (4,2,2), (6,2), (4,4), (2,2,2,2) ...
        for _ in range(npairs):
            r = first + 3 * rng.randrange(3)
            if a > 2: r += 9 * rng.choice([0, 0, 1, 2])
            out += [r, r]
    elif style == 2:      # (4,2,2) at level 2, then deeper splits of the four
        opts = [0, 0, 1, 2]; rng.shuffle(opts)
        for t in range(npairs):
            r = first + 3 * opts[t % 4]
            if a > 2: r += 9 * rng.randrange(3)
            out += [r, r]
    elif style == 3:      # single elements at random
        for _ in range(size):
            out.append(first + 3 * rng.randrange(3 ** (a - 1)))
    elif style == 4:      # (5,3) or (6,1,1) like, odd parts
        k = rng.choice([3, 5, 1, 7])
        out = [first] * k + [first + 3] * (size - k)
        if rng.random() < 0.5 and size - k >= 2: out[-1] = first + 6
    else:                 # (4,2,2) twice over
        for t, s in enumerate([0, 0, 1, 2][:npairs]):
            r = first + 3 * s
            if a > 2: r += 9 * [0, 1, 2, 0][t]
            out += [r, r]
    return (out + [first] * size)[:size]

LISTS5 = [(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2),
          (5,5,4,4,2), (7,5,4,2,2), (9,5,2,2,2), (13,3,2,1,1), (16,1,1,1,1), (12,3,3,1,1), (20,0,0,0,0), (10,10,0,0,0), (8,8,4,0,0)]
LISTS7 = [(4,4,4,2,2,2,2), (8,2,2,2,2,2,2), (6,4,2,2,2,2,2), (14,1,1,1,1,1,1), (10,4,2,1,1,1,1), (12,2,2,1,1,1,1), (20,0,0,0,0,0,0),
          (8,8,4,0,0,0,0), (10,10,0,0,0,0,0), (6,6,4,1,1,1,1), (4,4,2,2,2,2,4), (10,1,1,1,1,1,5)]

def residues_by_list(rng, L, p, pairs):
    order = list(range(p)); rng.shuffle(order)
    res = []
    for t, r in enumerate(L):
        res += [order[t % p]] * r
    res = res[:20]
    if pairs:      # shuffle in pairs where possible: positions (0,1), (2,3), ...
        prs = []
        res.sort()
        i = 0; singles = []
        while i < len(res):
            if i + 1 < len(res) and res[i] == res[i + 1]: prs.append((res[i], res[i + 1])); i += 2
            else: singles.append(res[i]); i += 1
        rng.shuffle(prs); rng.shuffle(singles)
        flat = [x for pr in prs for x in pr] + singles
        return flat
    rng.shuffle(res)
    return res

def built(rng):
    a = rng.choice([1, 1, 2, 3]); b5 = rng.choice([1, 1, 1, 2]); c7 = rng.choice([0, 1, 1, 1])
    q = rng.choice([1, 1, 1, 1, 11, 13]) if a == 1 else 1
    mods = [3 ** a, 5 ** b5] + ([7 ** c7] if c7 else []) + ([q] if q > 1 else [])
    pairs = rng.random() < 0.6
    r3 = tree3(rng, 8, a, 0) + tree3(rng, 8, a, 1) + tree3(rng, 4, a, 2)
    # positions: pairs (0,1),(2,3).. inside the classes; a permutation of the pairs decides who gets which residue of 5
    r5 = residues_by_list(rng, rng.choice(LISTS5), 5, pairs)
    if b5 == 2:
        up = rng.choice([0, 0, 1])
        r5 = [x + 5 * (rng.randrange(5) if up else 0) for x in r5] if up else [5 * x for x in r5] if rng.random() < 0.5 else r5
    cols = [r3, r5]
    if c7:
        cols.append(residues_by_list(rng, rng.choice(LISTS7), 7, pairs))
    if q > 1:
        k = rng.choice([q - 1, q - 1, 2])
        rq = [0] * (20 - k) + list(range(1, k + 1)); rng.shuffle(rq)
        cols.append(rq)
    n = 1
    for m in mods: n *= m
    B = [crt([c[t] for c in cols], mods) for t in range(20)]
    return n, B

def u8(rng):
    """U = X + Z and U' = X' + Z both (4,2,2,2,2) at level 1 of 5 (so that N'(U), N'(U') can have 8 signings)"""
    a = rng.choice([1, 1, 2]); c7 = rng.choice([0, 1, 1])
    mods = [3 ** a, 5] + ([7] if c7 else [])
    zv = rng.choice([(4,0,0,0,0), (2,2,0,0,0), (2,1,1,0,0), (1,1,1,1,0), (2,0,0,0,0) + (), (3,1,0,0,0)])
    zres = []
    for t, r in enumerate(zv): zres += [t] * r
    zres = (zres + [0, 1, 2, 3])[:4] if len(zres) < 4 else zres[:4]
    def fill(zres):
        # eight elements so that with Z the sizes are a permutation of (4,2,2,2,2)
        cnt = [zres.count(t) for t in range(5)]
        cands = []
        for big in range(5):
            tgt = [2] * 5; tgt[big] = 4
            if all(tgt[t] >= cnt[t] for t in range(5)): cands.append(tgt)
        if not cands: return None
        tgt = rng.choice(cands)
        out = []
        for t in range(5): out += [t] * (tgt[t] - cnt[t])
        return out
    fx, fxp = fill(zres), fill(zres)
    if fx is None or fxp is None: return None
    perm = list(range(5)); rng.shuffle(perm)
    r5 = [perm[t] for t in fx + fxp + zres]
    r3 = tree3(rng, 8, a, 0) + tree3(rng, 8, a, 1) + tree3(rng, 4, a, 2)
    cols = [r3, r5]
    if c7:
        cols.append(residues_by_list(rng, rng.choice(LISTS7), 7, rng.random() < 0.5))
    n = 1
    for m in mods: n *= m
    return n, [crt([c[t] for c in cols], mods) for t in range(20)]

def x10(rng):
    """built to have N_5(A) empty and signings in cases 2, 3: A = X + X' is one full group (10,1^6) at 7 and
       (12,1,1,1,1) at 5 (the six single elements of 7 and six of the ten in one class of 5), Z near the single elements"""
    a = rng.choice([1, 1, 2])
    mods = [3 ** a, 5, 7]
    # A: six singles of 7 (residues 1..6 mod 7, class c = 0 mod 5); core: six elements (0 mod 7, 0 mod 5); four (0 mod 7; 1..4 mod 5)
    singles = [(0, r) for r in range(1, 7)]; core = [(0, 0)] * 6; fives = [(s, 0) for s in range(1, 5)]
    A = singles + core + fives
    rng.shuffle(A) if rng.random() < 0.7 else None
    if rng.random() < 0.5:
        A = fives + singles[:4] + singles[4:] + core          # X = the four of 5 and four singles of 7
    zc = rng.choice([[(0, 5), (0, 6), (0, 0), (0, 0)], [(0, 5), (0, 6), (1, 3), (1, 3)], [(0, 1), (0, 2), (0, 3), (0, 4)],
                     [(0, 0)] * 4, [(1, 0), (2, 0), (3, 0), (4, 0)], [(rng.randrange(5), rng.randrange(7)) for _ in range(4)]])
    r5 = [t[0] for t in A + zc]; r7 = [t[1] for t in A + zc]
    r3 = tree3(rng, 8, a, 0) + tree3(rng, 8, a, 1) + tree3(rng, 4, a, 2)
    n = 3 ** a * 35
    return n, [crt([r3[t], r5[t], r7[t]], mods) for t in range(20)]

NAMED = [(2835, [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307], "best known of the row (text: out 33418 = 26656 + 72 + 4512 + 2178)"),
         (945, [55, 55, 250, 250, 380, 380, 567, 567, 625, 625, 654, 654, 756, 756, 785, 785, 813, 813, 865, 865], "the text's largest |S'| (448)"),
         (105, [35, 35, 36, 36, 42, 42, 50, 50, 70, 70, 78, 78, 84, 84, 85, 85, 85, 85, 91, 91], "the text's |S'| = 240"),
         (105, [21, 21, 24, 24, 25, 25, 35, 35, 57, 57, 65, 65, 76, 76, 78, 78, 82, 82, 100, 100], "the text's |S'| = 128"),
         (2835, [82, 82, 219, 219, 354, 354, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1946, 1946, 2131, 2131, 2307, 2307], "the text's largest N' outside (4,4,4,4,4) (2048)")]

def mutate(rng, n, B):
    """change the residue of one element (or of a pair of equal elements) modulo one prime power other than 3"""
    ms = [p ** k for p, k in factor(n) if p != 3]
    if not ms: return n, B
    m = rng.choice(ms)
    B = list(B)
    t = rng.randrange(20)
    old = B[t]
    step = (n // m) * pow(n // m, -1, m) * rng.randrange(1, m)
    new = (old + step) % n
    same = [s for s in range(20) if B[s] == old]
    if len(same) > 1 and rng.random() < 0.8:
        for s in same[:2]: B[s] = new
    else:
        B[t] = new
    return n, B

def main():
    seed = int(sys.argv[1]); limit = float(sys.argv[2]); kinds = sys.argv[3].split(",")
    rng = random.Random(seed)
    t0 = time.time()
    counts = {}; nviol = 0
    best = {}
    def note(key, val, rec):
        if key not in best or val > best[key][0]: best[key] = (val, rec)
    def handle(rec, viol, fam):
        nonlocal nviol
        counts[fam] = counts.get(fam, 0) + 1
        if viol:
            nviol += 1
            print("VIOLATION", viol, rec, flush=True)
        if rec["bad"] > 219190: print("MORE THAN 219190:", rec, flush=True)
        note("out", rec["out"], rec); note("S", rec["S"], rec); note("III", rec["III"], rec)
        note("S, struct " + rec["struct"], rec["S"], rec)
        note("case 1", rec["c1"], rec); note("case 2", rec["c2"], rec); note("case 3", rec["c3"], rec)
        note("S+N", rec["S"] + rec["N"], rec)
        note("S, B " + rec["kind5"], rec["S"], rec); note("S+N, B " + rec["kind5"], rec["S"] + rec["N"], rec)
        note("K_X + K_X'", rec["KX"] + rec["KXP"], rec)
        if rec["n5"] == 0: note("K_X + K_X' with N_5(A) empty", rec["KX"] + rec["KXP"], rec)
        if rec["kind5"] != "(4,4,4,4,4)": note("N, B not (4,4,4,4,4)", rec["N"], rec)
        if rec["n5"] == 0: note("|N'(A)| with N_5(A) empty", rec["nA"], rec)
        if rec["both8"]: note("S, both 8 and N_5(A) empty, B " + rec["kind5"], rec["S"], rec); counts["both8 " + rec["kind5"]] = counts.get("both8 " + rec["kind5"], 0) + 1
        if rec["nU"] <= 6 or rec["nUP"] <= 6: note("S, one of N'(U), N'(U') at most 6", rec["S"], rec)
    if "named" in kinds:
        for n, B, label in NAMED:
            rec, viol = analyse(B, n)
            print("named:", label, "->", rec, "violations:", viol, flush=True)
            if rec: handle(rec, viol, "named")
    gens = {"built": built, "u8": u8, "x10": x10}
    use = [k for k in kinds if k in gens]
    climb = "climb" in kinds
    pool = []
    while time.time() - t0 < limit:
        if climb and pool and rng.random() < 0.5:
            # hill climbing on one of three objectives from a multiset of the pool
            obj, (n, B, val) = rng.choice(pool)
            n2, B2 = mutate(rng, n, B)
            rec, viol = analyse(B2, n2)
            if rec is None: continue
            handle(rec, viol, "climb")
            v2 = objective(obj, rec)
            if v2 >= val:
                pool.append((obj, (n2, B2, v2)))
                if len(pool) > 60:
                    pool.sort(key=lambda t: t[1][2]); pool = pool[-40:]
            continue
        fam = rng.choice(use)
        g = gens[fam](rng)
        if g is None: continue
        n, B = g
        rec, viol = analyse(B, n)
        if rec is None:
            counts["skipped (other split)"] = counts.get("skipped (other split)", 0) + 1
            continue
        handle(rec, viol, fam)
        if climb:
            for obj in ("S0", "S", "out"):
                v = objective(obj, rec)
                if v > 0: pool.append((obj, (n, B, v)))
    print("seed", seed, "kinds", kinds, "seconds", round(time.time() - t0), "multisets by family:", counts, "; multisets with a violated assertion:", nviol)
    for key in sorted(best):
        val, rec = best[key]
        print("   largest", key, ":", val, "on Z_%d" % rec["n"], rec["B"], {k: rec[k] for k in rec if k not in ("n", "B")})

def objective(obj, rec):
    if obj == "S0": return rec["S"] if rec["n5"] == 0 else -1
    if obj == "S": return rec["S"]
    return rec["out"]

if __name__ == "__main__":
    main()
