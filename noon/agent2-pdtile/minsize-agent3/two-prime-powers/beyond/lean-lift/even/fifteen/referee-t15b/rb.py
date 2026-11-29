# Referee's own library (role t15b). Written from the definitions of the text, not from the author's code.
# "Bad at d": sum_b eps_b z^b = 0 at a primitive d-th root z.  Since the sum has integer coefficients it
# vanishes at one primitive d-th root iff at all, iff  sum_z |f(z)|^2 = 0, and
#   sum_z |f(z)|^2 = sum_{b,b'} eps_b eps_b' c_d(b-b'),  c_d(k) = sum of z^k over the primitive d-th roots
# (the Ramanujan sum, an integer: mu(d/g) phi(d)/phi(d/g), g = gcd(d,k)).  Exact integer arithmetic
# (carried in float64, all values far below 2^53).
import numpy as np, math, random
from functools import lru_cache

@lru_cache(None)
def factor(n):
    f = []; p = 2; x = n
    while p * p <= x:
        if x % p == 0:
            a = 0
            while x % p == 0:
                x //= p; a += 1
            f.append((p, a))
        p += 1
    if x > 1:
        f.append((x, 1))
    return tuple(f)

@lru_cache(None)
def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return tuple(sorted(ds))

@lru_cache(None)
def phi(n):
    r = n
    for p, _ in factor(n):
        r = r // p * (p - 1)
    return r

@lru_cache(None)
def mu(n):
    f = factor(n)
    if any(a > 1 for _, a in f):
        return 0
    return -1 if len(f) % 2 else 1

@lru_cache(None)
def ram(d, k):
    k %= d
    g = math.gcd(d, k)
    q = d // g
    return mu(q) * (phi(d) // phi(q))

_SIG = {}
def SIG(m):
    if m not in _SIG:
        idx = np.arange(1 << m, dtype=np.int64)[:, None]
        bits = (idx >> np.arange(m)[None, :]) & 1
        _SIG[m] = (1 - 2 * bits).astype(np.float64)
    return _SIG[m]

def mask(B, d, S=None):
    m = len(B)
    G = np.array([[ram(d, (x - y) % d) for y in B] for x in B], dtype=np.float64)
    if S is None:
        S = SIG(m)
    q = np.einsum('ij,ij->i', S @ G, S)
    return q == 0

# ---- slow check straight from the definition: reduce X^b modulo the cyclotomic polynomial (Python integers)
@lru_cache(None)
def cyclo(d):
    num = [0] * (d + 1); num[0] = -1; num[d] = 1      # X^d - 1, coefficients low to high
    for e in divisors(d):
        if e < d:
            den = cyclo(e)
            q = [0] * (len(num) - len(den) + 1)
            r = list(num)
            for i in range(len(q) - 1, -1, -1):
                c = r[i + len(den) - 1] // den[-1]
                q[i] = c
                for j, dj in enumerate(den):
                    r[i + j] -= c * dj
            assert not any(r)
            num = q
    return tuple(num)

def mask_slow(B, d):
    P = cyclo(d); deg = len(P) - 1
    pw = [None] * d
    v = [0] * deg; v[0] = 1
    if deg == 0:
        raise ValueError
    for r in range(d):
        pw[r] = np.array(v, dtype=np.int64)
        top = v[-1]
        v = [0] + v[:-1]
        if top:
            for j in range(deg):
                v[j] -= top * P[j]
    Mx = np.array([pw[b % d] for b in B], dtype=np.int64)
    S = SIG(len(B)).astype(np.int64)
    return ~((S @ Mx) != 0).any(axis=1)

def crt(res, mods):
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        Mq = n // q
        x += r * Mq * pow(Mq, -1, q)
    return x % n

def vp(n, p):
    a = 0
    while n % p == 0:
        n //= p; a += 1
    return a

def first_split(B, idx, p, a):
    for i in range(1, a + 1):
        cl = {}
        for t in idx:
            cl.setdefault(B[t] % p ** i, []).append(t)
        if len(cl) > 1:
            return i, sorted(cl.values(), key=lambda c: (-len(c), c))
    return None

def struct0(B, idx, p, a, sizes):
    """(level, classes) if some level of p has structure (sizes; 0) for the elements idx: they lie in one
    class modulo p^(level-1) and meet p classes modulo p^level with these sizes."""
    sp = first_split(B, idx, p, a)
    if sp is None:
        return None
    i, cls = sp
    if len(cls) == p and [len(c) for c in cls] == list(sizes):
        return i, cls
    return None

def live(B, idx, p, i):
    g = {}
    for t in idx:
        g.setdefault(B[t] % p ** (i - 1), set()).add(B[t] % p ** i)
    return any(len(s) == p for s in g.values())

def all_live(B, idx, e):
    return all(live(B, idx, p, a) for p, a in factor(e))

def largest_prime(e):
    return factor(e)[-1][0]

class Fail(Exception):
    pass

def chk(cond, msg, B, n):
    if not cond:
        raise Fail("%s | B=%s n=%d" % (msg, list(B), n))

def bump(st, key, by=1):
    st[key] = st.get(key, 0) + by

def mx(st, key, val):
    if val > st.get(key, -1):
        st[key] = val

# ---------------- fourteen elements: Lemma C14 ----------------
_S14 = None
def analyse14(D, n, st):
    global _S14
    idx = range(14)
    if _S14 is None:
        _S14 = SIG(14).sum(axis=1)
    es = [e for e in divisors(n) if e % 3]
    M = {e: mask(D, e) for e in es}
    F0 = (_S14 == 0)
    chk(bool((M[1] == F0).all()), "engine: bad at 1 is not sum 0", D, n)
    Z = np.zeros(1 << 14, dtype=bool)
    N = Z.copy()
    for e in es:
        N |= M[e]
    Nq = {}
    for e in es:
        if e > 1 and all_live(D, idx, e):
            q = largest_prime(e)
            Nq[q] = Nq.get(q, Z) | M[e]
    U = F0.copy()
    for q in Nq:
        U |= Nq[q]
    chk(bool((N == U).all()), "step-down: N is not F0 with the N_q", D, n)
    Np = N & ~F0
    cover = Z.copy()
    for q in (5, 7, 11):
        if q in Nq:
            cover |= Nq[q]
    chk(not (Np & ~cover).any(), "C14: a signing of N' outside N_5, N_7, N_11", D, n)
    for q in Nq:
        if q >= 13:
            chk(not Nq[q].any(), "C14: N_%d not empty" % q, D, n)
    n5 = int((Nq[5] & ~F0).sum()) if 5 in Nq else 0
    n7 = int((Nq[7] & ~F0).sum()) if 7 in Nq else 0
    n11 = int(Nq[11].sum()) if 11 in Nq else 0
    chk(n5 <= 32, "C14: |N_5 minus F_0| = %d > 32" % n5, D, n)
    chk(n7 <= 20, "C14: |N_7 minus F_0| = %d > 20" % n7, D, n)
    chk(n11 <= 2, "C14: |N_11| = %d > 2" % n11, D, n)
    if n11:
        chk(struct0(D, idx, 11, vp(n, 11), [4] + [1] * 10) is not None,
            "C14: N_11 not empty without ((4,1^10);0)", D, n)
    lv = [i for i in range(1, vp(n, 5) + 1) if live(D, idx, 5, i) and (M[5 ** i] & ~F0).any()]
    chk(len(lv) <= 1, "C14: two live levels of 5 with signings outside F_0", D, n)
    bump(st, "14:multisets")
    if n5:
        bump(st, "14:N5-F0 nonempty")
        sp = first_split(D, idx, 5, vp(n, 5))
        bump(st, "14:|N5-F0|=%d first split of 5 %s" % (n5, [len(c) for c in sp[1]]) if n5 >= 30 else "14:|N5-F0|<30 nonempty")
    if n7:
        sp = first_split(D, idx, 7, vp(n, 7))
        bump(st, "14:|N7-F0|=%d first split of 7 %s" % (n7, [len(c) for c in sp[1]]) if n7 >= 18 else "14:|N7-F0|<18 nonempty")
    if n11:
        bump(st, "14:|N11|=%d" % n11)
    mx(st, "14:max |N'|", int(Np.sum()))
    mx(st, "14:max |N5-F0|", n5); mx(st, "14:max |N7-F0|", n7); mx(st, "14:max |N11|", n11)
    return dict(M=M, F0=F0, Nq=Nq, Np=Np, n5=n5, n7=n7, n11=n11)

# ---------------- fifteen elements ----------------
_C15 = {}
def consts15():
    if not _C15:
        S = SIG(15)
        s = np.arange(1 << 15, dtype=np.int64)
        b13 = (s >> 13) & 1; b14 = (s >> 14) & 1
        _C15["S"] = S
        _C15["sumC"] = S[:, :13].sum(axis=1)
        _C15["e13"] = S[:, 13]
        _C15["EQ"] = (b13 == b14)
        _C15["ETA"] = (s & 0x1FFF) | ((1 - b13) << 13)
        _C15["tot"] = S.sum(axis=1)
    return _C15

def analyse15(B, n, st, st14, fam=""):
    idx = range(15)
    K = consts15()
    a3 = vp(n, 3)
    sp = first_split(B, idx, 3, a3) if a3 else None
    main = sp is not None and [len(c) for c in sp[1]] == [13, 1, 1]
    if main:
        j0, cls = sp
        B = [B[t] for t in cls[0]] + [B[cls[1][0]], B[cls[2][0]]]
    ds = divisors(n)
    M = {d: mask(B, d) for d in ds}
    Z = np.zeros(1 << 15, dtype=bool)
    Bad = Z.copy()
    for d in ds:
        Bad |= M[d]
    cnt = int(Bad.sum())
    bump(st, "15:multisets"); bump(st, "15:multisets, family " + fam)
    mx(st, "15:max count", cnt)
    chk(cnt <= 4654, "REFUTATION: %d bad signings" % cnt, B, n)
    if not main:
        bump(st, "15:other 3-split"); mx(st, "15:max count, other 3-split", cnt)
        return cnt
    bump(st, "15:split (13,1,1)")
    u1, u2 = 13, 14
    X = M[3 ** j0]
    chk(bool((X == (K["EQ"] & (K["sumC"] == K["e13"]))).all()) and int(X.sum()) == 3432, "D3: X", B, n)
    for d in ds:
        j = vp(d, 3); e = d // 3 ** j
        if j > j0:
            chk(not M[d].any(), "D1: bad at d with 3^(j0+1) | d, d=%d" % d, B, n)
        elif 0 < j < j0:
            chk(not (M[d] & ~M[e]).any(), "D1: bad at 3^j e not bad at e, d=%d" % d, B, n)
    D = B[:14]
    r14 = analyse14(D, n, st14)
    MD = r14["M"]
    es = [e for e in ds if e % 3]
    diff = B[u1] - B[u2]
    N = Z.copy(); Y = Z.copy()
    for e in es:
        N |= M[e]
        d = 3 ** j0 * e
        expect = (K["EQ"] & MD[e][K["ETA"]]) if diff % e == 0 else Z
        chk(bool((M[d] == expect).all()), "D2 at e=%d" % e, B, n)
        if e > 1:
            Y |= M[d]
    Y &= ~X
    chk(bool((Bad == (X | N | Y)).all()), "D3: Bad is not X, N, Y", B, n)
    Nq = {}
    for e in es:
        if e > 1 and all_live(B, idx, e):
            q = largest_prime(e)
            Nq[q] = Nq.get(q, Z) | M[e]
    U = Z.copy()
    for q in Nq:
        U |= Nq[q]
    chk(bool((N == U).all()) and all(q in (5, 7, 11, 13) or not Nq[q].any() for q in Nq), "B15: N is not the union of N_5..N_13", B, n)
    Yq = {}
    for e in es:
        if e > 1 and diff % e == 0 and all_live(D, range(14), e):
            q = largest_prime(e)
            Yq[q] = Yq.get(q, Z) | (Y & K["EQ"] & MD[e][K["ETA"]])
    U = Z.copy()
    for q in (5, 7, 11):
        if q in Yq:
            U |= Yq[q]
    chk(bool((Y == U).all()), "D3: Y is not Y_5, Y_7, Y_11", B, n)
    nq = {q: int(Nq[q].sum()) if q in Nq else 0 for q in (5, 7, 11, 13)}
    yq = {q: int(Yq[q].sum()) if q in Yq else 0 for q in (5, 7, 11, 13)}
    chk(yq[13] == 0, "D3: Y_13 not empty", B, n)
    chk(yq[5] <= 32 and yq[7] <= 20 and yq[11] <= 2, "D3: bounds on Y_q %s" % yq, B, n)
    h5 = struct0(B, idx, 5, vp(n, 5), [11, 1, 1, 1, 1])
    h7 = struct0(B, idx, 7, vp(n, 7), [9] + [1] * 6)
    h11 = struct0(B, idx, 11, vp(n, 11), [5] + [1] * 10)
    h13 = struct0(B, idx, 13, vp(n, 13), [3] + [1] * 12)
    # statements of Lemma B15 that my part uses (the other referee's; asserted here as they are used)
    chk(nq[5] <= 924 and nq[7] <= 254 and nq[11] <= 20 and nq[13] <= 6, "B15 bounds %s" % nq, B, n)
    if h5:
        chk(nq[5] == 924 and nq[7] <= 252, "B15 heavy at 5: %s" % nq, B, n)
    else:
        chk(nq[5] <= 756, "B15 not heavy at 5: |N_5| = %d" % nq[5], B, n)
    if not h7:
        chk(nq[7] <= 210, "B15 not heavy at 7: |N_7| = %d" % nq[7], B, n)
    chk((nq[11] == 20) == (h11 is not None) and (nq[13] == 6) == (h13 is not None), "B15: 20 at 11 / 6 at 13 iff structure", B, n)
    # Lemma E15
    if h5:
        bump(st, "15:heavy at 5")
        chk(yq[5] == 0, "E5: heavy at 5 with |Y_5| = %d" % yq[5], B, n)
        chk(nq[11] + yq[11] <= 20, "E11: sum", B, n)
        if yq[11]:
            bump(st, "15:heavy at 5 with Y_11 nonempty")
            chk(nq[11] == 0, "E11: Y_11 and N_11 both nonempty", B, n)
            chk(struct0(B, idx, 11, vp(n, 11), [4, 2] + [1] * 9) is not None, "E11: not ((4,2,1^9);0)", B, n)
    else:
        if yq[5]:
            bump(st, "15:not heavy at 5, |Y_5|=%d" % yq[5])
        if yq[11]:
            bump(st, "15:not heavy at 5, Y_11 nonempty")
    if h7:
        bump(st, "15:heavy at 7")
        l, c7 = h7
        T7 = c7[0]; S7 = [c[0] for c in c7[1:]]
        if u1 in S7 or u2 in S7:
            bump(st, "15:heavy at 7, u1 or u2 single of 7")
            chk(yq[7] == 0, "E7: u in S_7 with |Y_7| = %d" % yq[7], B, n)
        else:
            cond = False
            for b0 in S7:                      # the statement is for any b0 in S_7: all six are tried
                A1 = [t for t in T7 if t != u2] + [b0]
                s5 = struct0(B, A1, 5, vp(n, 5), [5, 1, 1, 1, 1])
                c = False
                if s5:
                    k = s5[0]
                    c = len({B[t] % 5 ** k for t in S7}) == 1 and diff % 5 ** k == 0
                if b0 == S7[0]:
                    cond = c
                else:
                    chk(c == cond, "E7: the condition depends on b0", B, n)
            bump(st, "15:heavy at 7, u1,u2 in T_7, condition of (E7) %s" % cond)
            bump(st, "15:heavy at 7, u1,u2 in T_7, condition of (E7) %s, heavy at 5 %s" % (cond, bool(h5)))
            chk((yq[7] == 20) == cond, "E7: |Y_7| = %d, condition %s" % (yq[7], cond), B, n)
            if not cond:
                chk(yq[7] <= 18, "E7: otherwise at most 18", B, n)
                if yq[7]:
                    bump(st, "15:heavy at 7, condition false, Y_7 nonempty (|Y_7|=%d)" % yq[7])
    else:
        if yq[7] == 20:
            bump(st, "15:|Y_7|=20 not heavy at 7, first split of 7 %s%s" % ([len(c) for c in first_split(B, idx, 7, vp(n, 7))[1]], ", heavy at 5" if h5 else ""))
    # Theorem 1
    if not h5:
        chk(cnt <= 4522, "Theorem 1: not heavy at 5 with %d" % cnt, B, n)
        mx(st, "15:max count, (13,1,1), not heavy at 5", cnt)
        tot7 = nq[5] + yq[5] + nq[7] + yq[7] + nq[11] + yq[11] + nq[13]
        mx(st, "15:max of the seven numbers, not heavy at 5", tot7)
    # Theorem 2
    conds = False
    if h5 and h7 and h11 and h13:
        S5 = [c[0] for c in h5[1][1:]]
        S7 = [c[0] for c in h7[1][1:]]
        conds = len(set(S5) | set(S7) | {u1, u2}) == 12
        bump(st, "15:(i) to (v) hold, (vi) %s" % conds)
    chk((cnt == 4654) == conds, "Theorem 2: count %d, conditions %s" % (cnt, conds), B, n)
    if not conds:
        mx(st, "15:max count, (13,1,1), without (i) to (vi)", cnt)
        if cnt == 4652:
            bump(st, "15:exactly 4652")
    else:
        bump(st, "15:exactly 4654")
        i = h5[0]; l = h7[0]
        P5 = M[5 ** i]; P7 = M[7 ** l]; P11 = M[11 ** h11[0]]; P13 = M[13 ** h13[0]]
        tot = K["tot"]
        ok = (int(P5.sum()) == 924 and int(P7.sum()) == 252 and int(P11.sum()) == 20 and int(P13.sum()) == 6
              and set(np.abs(tot[X]).astype(int)) == {3} and set(np.abs(tot[P5]).astype(int)) == {5}
              and set(np.abs(tot[P7]).astype(int)) == {7} and set(np.abs(tot[P11]).astype(int)) == {11}
              and set(np.abs(tot[P13]).astype(int)) == {13})
        chk(ok, "Theorem 2: the five sets", B, n)
        five = X | P5 | P7 | P11 | P13
        rest = Bad & ~five
        chk(int(five.sum()) == 4634 and int(rest.sum()) == 20, "Theorem 2: 4634 and 20", B, n)
        chk(not (rest & ~M[3 ** j0 * 5 ** i * 7 ** l]).any(), "Theorem 2: the 20 not bad at 3^j0 5^i 7^l", B, n)
        vals = sorted(np.abs(tot[rest]).astype(int).tolist())
        chk(vals == [1] * 6 + [5] * 6 + [9] * 6 + [15] * 2, "Theorem 2: sums of the 20: %s" % vals, B, n)
        chk(bool((nq[5] == 924) and (nq[7] == 252) and (nq[11] == 20) and (nq[13] == 6) and yq[7] == 20 and yq[5] == 0 and yq[11] == 0), "Theorem 2: pieces", B, n)
    if yq[7] == 20:
        bump(st, "15:|Y_7|=20")
    if yq[5] >= 30:
        bump(st, "15:|Y_5|=%d" % yq[5])
    if yq[11]:
        bump(st, "15:|Y_11|=%d" % yq[11])
    if nq[7] == 254:
        bump(st, "15:|N_7|=254"); mx(st, "15:max count with |N_7|=254", cnt)
    if EXTRA2:
        # second look: the sums and exact values that Proposition 4 (c) and Corollary 5 state
        tot = K["tot"]
        if 11 in Nq and Nq[11].any():
            chk(set(np.abs(tot[Nq[11]]).astype(int)) == {11}, "X2: sums on N_11", B, n); bump(st, "X2:N_11 nonempty, sums checked")
        if 13 in Nq and Nq[13].any():
            chk(set(np.abs(tot[Nq[13]]).astype(int)) == {13}, "X2: sums on N_13", B, n); bump(st, "X2:N_13 nonempty, sums checked")
        if h5 and yq[11]:
            chk(set(np.abs(tot[Yq[11]]).astype(int)) == {3} and yq[11] == 2 and nq[11] == 0, "X2: Y_11 under heavy at 5", B, n); bump(st, "X2:Y_11 nonempty under heavy at 5, sums checked")
        a13 = vp(n, 13); want13 = 0
        if h13:
            want13 = 6
        else:
            for i in range(2, a13 + 1):
                g = {}
                for t in idx:
                    g.setdefault(B[t] % 13 ** (i - 1), []).append(t)
                for cls in g.values():
                    if len(cls) == 13 and len({B[t] % 13 ** i for t in cls}) == 13:
                        o = [t for t in idx if t not in cls]
                        if (B[o[0]] - B[o[1]]) % 13 ** i == 0:
                            want13 = 4
        chk(nq[13] == want13, "X2: |N_13| = %d, by structure %d" % (nq[13], want13), B, n)
        bump(st, "X2:|N_13| = %d as the structure says" % want13)
        s33 = struct0(B, idx, 11, vp(n, 11), [3, 3] + [1] * 9)
        chk((nq[11] == 20) == (h11 is not None) and (nq[11] == 18) == (s33 is not None) and (h11 is not None or s33 is not None or nq[11] <= 12), "X2: |N_11| = %d against structure" % nq[11], B, n)
        bump(st, "X2:|N_11| = %s" % (nq[11] if nq[11] in (20, 18) else "at most 12 (largest %s)" % ("12" if nq[11] == 12 else "below 12")))
        if h5 and h7:
            S5y = [c[0] for c in h5[1][1:]]; S7y = [c[0] for c in h7[1][1:]]
            vi2 = len(set(S5y) | set(S7y) | {u1, u2}) == 12
            want = vi2 and ((h13 is not None and s33 is not None) or (h11 is not None and want13 == 4))
            chk((cnt == 4652) == want, "X2: Corollary 5, count %d" % cnt, B, n)
            bump(st, "X2:Corollary 5 compared, heavy at 5 and 7")
            if cnt == 4652: bump(st, "X2:exactly 4652, kind %s" % ("(v) with (3,3,1^9)" if h13 else "(iv) with ((1^13);2)"))
        else:
            chk(cnt != 4652, "X2: Corollary 5, 4652 without (ii), (iii)", B, n)
    if EXTRA:
        # the referee's own consequences (part E of the report); not statements of the text
        S5x = [c[0] for c in h5[1][1:]] if h5 else []
        S7x = [c[0] for c in h7[1][1:]] if h7 else []
        vi = bool(h5 and h7 and len(set(S5x) | set(S7x) | {u1, u2}) == 12)
        if h5 and h7:
            chk(yq[7] == (20 if vi else 0), "EXTRA 1: heavy at 5 and 7, (vi) %s, |Y_7| = %d" % (vi, yq[7]), B, n)
            form = 4608 + nq[11] + nq[13] + yq[7] + yq[11]
            if cnt != form:
                bump(st, "E:OBSERVATION count differs from 4608+|N_11|+|N_13|+|Y_7|+|Y_11|")
                st.setdefault("E:examples of the difference", []).append([cnt, form, list(B), n])
            s11 = first_split(B, idx, 11, vp(n, 11)); s13 = first_split(B, idx, 13, vp(n, 13))
            bump(st, "E:heavy at 5 and 7: (vi) %s, |N_11| %d, |N_13| %d, |Y_11| %d, count %d" % (vi, nq[11], nq[13], yq[11], cnt))
            if cnt >= 4650:
                bump(st, "E:count %d: first split of 11 %s, of 13 %s" % (cnt, [len(c) for c in s11[1]] if s11 else None, [len(c) for c in s13[1]] if s13 else None))
        if h5 and not h7:
            chk(cnt <= 4612, "EXTRA 3: heavy at 5, not at 7: %d" % cnt, B, n)
            mx(st, "E:max count heavy at 5, not heavy at 7", cnt)
        if cnt > 4634:
            chk(vi, "EXTRA 4: more than 4634 without (ii), (iii), (vi)", B, n)
        if not h5:
            mx(st, "E:max count not heavy at 5", cnt)
            if cnt >= 4480:
                s5 = first_split(B, idx, 5, vp(n, 5))
                bump(st, "E:not heavy at 5, count %d, first split of 5 %s, |N_5| %d |Y_5| %d |N_7| %d |Y_7| %d |N_11| %d |Y_11| %d |N_13| %d" % (cnt, [len(c) for c in s5[1]] if s5 else None, nq[5], yq[5], nq[7], yq[7], nq[11], yq[11], nq[13]))
    return cnt

EXTRA = False

# ---------------- building multisets from classes by prime ----------------
def build(n, m, cls_by_prime, rng, lev_by_prime=None):
    mods = []; res = []
    for p, a in factor(n):
        cl = cls_by_prime[p]
        if cl is None:
            r = [rng.randrange(p ** a) for _ in range(m)]
        else:
            lev = rng.randint(1, a) if lev_by_prime is None else lev_by_prime.get(p, 1)
            digs = rng.sample(range(p), len(cl))
            common = [rng.randrange(p) for _ in range(lev - 1)]
            dd = [None] * m
            for c, dg in zip(cl, digs):
                for t in c:
                    dd[t] = common + [dg]
            for L in range(lev + 1, a + 1):
                mode = rng.random()
                for t in range(m):
                    if mode < 0.45:
                        dg = 0
                    elif mode < 0.8:
                        dg = 0 if rng.random() < 0.75 else rng.randrange(p)
                    else:
                        dg = rng.randrange(p)
                    dd[t].append(dg)
            r = [sum(dg * p ** k for k, dg in enumerate(x)) for x in dd]
        res.append(r); mods.append(p ** a)
    return [crt([res[j][t] for j in range(len(mods))], mods) for t in range(m)]

def cut(items, sizes):
    out = []; k = 0
    for s in sizes:
        out.append(list(items[k:k + s])); k += s
    return out

def rand_classes(m, sizes, rng):
    perm = rng.sample(range(m), m)
    return cut(perm, sizes)

def perturb(B, n, rng, times=1):
    B = list(B)
    f = factor(n)
    for _ in range(times):
        t = rng.randrange(len(B))
        p, a = rng.choice(f)
        q = p ** a
        r = rng.randrange(q)
        mods = [pp ** aa for pp, aa in f]
        B[t] = crt([r if pp == p else B[t] % (pp ** aa) for pp, aa in f], mods)
    return B
EXTRA2 = False
