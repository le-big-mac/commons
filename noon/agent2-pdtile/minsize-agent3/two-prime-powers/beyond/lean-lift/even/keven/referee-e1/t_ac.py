# Referee's tests of Lemma 1, Lemma 2, Theorem A (a), (b), (c) [mode A] and of Proposition C and the reduction of
# shape (1c) [mode C], signing by signing.  usage: t_ac.py A|C seed seconds
import sys, time, random
import numpy as np
from fractions import Fraction as Fr
from ev import *

U1 = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)  # checked equal to my own sum (sums_ref.out)
def Pn(n, w):
    from math import comb
    if (n + w) % 2 or abs(w) > n: return Fr(0)
    return Fr(comb(n, (n + w)//2), 2**n)

def flat_at(S, idx, D, d):
    if not idx: return np.ones(S.shape[0], dtype=bool)
    T = powtable(d)[[D[i] % d for i in idx]]
    return ((S[:, idx] @ T) == 0).all(axis=1)

def sub_values(S, idx, D, L, div=1):
    Dp = [D[i] // div for i in idx]
    if not idx:
        z = (np.ones(S.shape[0], dtype=bool), np.zeros(S.shape[0], dtype=np.int64))
        return {d: z for d in divisors(L)}
    return {d: value_at(Dp, d, S[:, idx]) for d in divisors(L)}

def inner_pool(rng, L, kind):
    # residues that are 0 modulo 3
    if kind == 'uniform': return [3*rng.randrange(L//3) for _ in range(12)]
    if kind == 'few': return [3*rng.randrange(L//3) for _ in range(rng.choice([1, 2, 3]))]
    if kind == 'chain3':
        out = []; s = 3
        while L % (3*s) == 0: out += [s, 2*s]; s *= 3
        return out or [0]
    if kind == 'prime':
        ps = [p for p in primes_of(L) if p != 3]
        if not ps: return [3*rng.randrange(L//3) for _ in range(3)]
        q = rng.choice(ps); return [(3*(L//(3*q))*y) % L for y in range(1, q)] if (L//q) % 3 == 0 else [0]
    if kind == 'mix':
        return inner_pool(rng, L, 'chain3') + inner_pool(rng, L, 'prime')

def gen_layer(rng, L, t, n):
    how = rng.choice(['one', 'pairs', 'spread', 'triple', 'cosets'])
    if n == 0: return []
    x = (3*rng.randrange(L//3) + t) % L
    if how == 'one': return [x]*n
    if how == 'pairs':
        out = []
        while len(out) < n:
            x = (3*rng.randrange(L//3) + t) % L; out += [x, x]
        return out[:n]
    if how == 'spread': return [(3*rng.randrange(L//3) + t) % L for _ in range(n)]
    if how == 'triple' and L % 9 == 0:
        out = []
        while len(out) < n:
            x = (3*rng.randrange(L//3) + t) % L; out += [x, (x + L//3) % L, (x + 2*(L//3)) % L]
        return out[:n]
    # cosets of a prime other than 3, kept in the class t modulo 3
    ps = [p for p in primes_of(L) if p != 3]
    if not ps: return [x]*n
    q = rng.choice(ps); out = []
    while len(out) < n:
        x = (3*rng.randrange(L//3) + t) % L; out += [(x + (L//q)*3*y) % L for y in range(q)] if (L//q) % 1 == 0 else []
    return out[:n]

def gen_A(rng, small):
    L = rng.choice([9, 27, 45, 63, 81, 99, 135, 189, 225, 315, 405, 675, 15, 21, 105, 243, 567])
    if small: n1, n2 = rng.choice([2, 4]), rng.choice([2, 4])
    else: n1, n2 = rng.choice([0, 1, 2, 3, 4, 5, 6]), rng.choice([0, 1, 2, 3, 4, 5, 6])
    D1 = gen_layer(rng, L, 1, n1); D2 = gen_layer(rng, L, 2, n2)
    assert all(b % 3 == 1 for b in D1) and all(b % 3 == 2 for b in D2)
    pool = inner_pool(rng, L, rng.choice(['uniform', 'few', 'chain3', 'prime', 'mix']))
    r0 = rng.randrange(0, 14 - n1 - n2)
    if rng.random() < .6:
        D0 = [b for b in [rng.choice(pool) for _ in range(r0//2)] for _ in (0, 1)]
    else:
        D0 = [rng.choice(pool) for _ in range(r0)]
    return D0 + D1 + D2, L

def check_A(D, L, st):
    D0 = [b for b in D if b % 3 == 0]; D1 = [b for b in D if b % 3 == 1]; D2 = [b for b in D if b % 3 == 2]
    D = D0 + D1 + D2; r = len(D); n0, n1, n2 = len(D0), len(D1), len(D2)
    i0 = list(range(n0)); i1 = list(range(n0, n0+n1)); i2 = list(range(n0+n1, r))
    S = signs(r); vals = all_values(D, L); Lp = L // 3
    small = n1 in (2, 4) and n2 in (2, 4)
    kind = 'small' if small else 'triples possible' if (n1 in (3, 6) or n2 in (3, 6)) else 'other'
    st['dec', kind] = st.get(('dec', kind), 0) + 1
    valsP = sub_values(S, i0, D, Lp, 3)        # the inner decoration D', on the signings of D
    sig1 = S[:, i1].sum(axis=1) if i1 else np.zeros(1 << r, dtype=np.int64)
    sig2 = S[:, i2].sum(axis=1) if i2 else np.zeros(1 << r, dtype=np.int64)
    Wflat9 = np.zeros(1 << r, dtype=bool)
    for d in divisors(L):
        f1 = flat_at(S, i1, D, d); f2 = flat_at(S, i2, D, d)
        for (n, f, sg, nm) in ((n1, f1, sig1, 1), (n2, f2, sig2, 2)):
            if n in (2, 4):
                st['L2 pairs layer-divisor'] = st.get('L2 pairs layer-divisor', 0) + 1
                if f.any(): st['L2 with a flat signing'] = st.get('L2 with a flat signing', 0) + 1
                if (f & (sg != 0)).any(): st['FAIL Lemma 2'] = (D, L, d); return
            elif n >= 5 and (f & (sg != 0)).any(): st['flat with nonzero sum, n>=5 (layer-divisor)'] = st.get('flat with nonzero sum, n>=5 (layer-divisor)', 0) + 1
            elif n == 3 and (f & (abs(sg) != 3)).any(): st['FAIL three flat without equal signs'] = (D, L, d); return
        if d % 9 == 0:
            st['L1 pairs dec-divisor'] = st.get('L1 pairs dec-divisor', 0) + 1
            ex, v = vals[d]; exP, vP = valsP[d // 3]
            if ex.any(): st['L1 with a value'] = st.get('L1 with a value', 0) + 1
            if not (ex == (f1 & f2 & exP)).all() or not ((v == vP) | ~ex).all(): st['FAIL Lemma 1'] = (D, L, d); return
            Wflat9 |= (f1 & f2)
    lhs = count_same(vals, r)
    # general form of (a)
    ds_no9 = [d for d in divisors(L) if d % 9]
    first = count_same(vals, r, ds=ds_no9)
    innerR = count_same(valsP, n0, par=r)
    rhs = first + Wflat9 * (innerR - ((sig1 + sig2) == 0))
    if (lhs > rhs).any(): st['FAIL (a) general'] = (D, L); return
    if (Wflat9 & ((sig1 + sig2) != 0)).any(): st['general form: W flat at 9|d with nonzero sum, decorations'] = st.get('general form: W flat at 9|d with nonzero sum, decorations', 0) + 1
    if small:
        ex3, v3 = vals[3]; ex1, v1 = vals[1]
        t = (ex3 & (v3 != v1)).astype(np.int64)
        u = np.zeros(1 << r, dtype=np.int64); uA = Fr(0)
        for d in ds_no9:
            if d in (1, 3): continue
            nw = new_at(vals, d) & ((vals[d][1] - r) % 2 == 0)
            u += nw; uA += frac(nw)
        innerS = count_same(valsP, n0)
        z = (sig1 == 0) & (sig2 == 0)
        rhs2 = 1 + t + u + z * (innerS - 1)
        if (lhs > rhs2).any(): st['FAIL (a) small'] = (D, L); return
        Ks = Fr(int(lhs.sum()), 1 << r); KP = Fr(int(innerS.sum()), 1 << r)
        t1 = sum(Pn(n1, w)*Pn(n2, w) for w in range(-4, 5) if w)
        b = 1 + t1 + uA + Pn(n1, 0)*Pn(n2, 0)*(KP - 1)
        if Fr(int(rhs2.sum()), 1 << r) != b: st['FAIL (b) expectation of the right side'] = (D, L); return
        if frac(ex3 & (v3 != v1)) != t1: st['FAIL t_1'] = (D, L); return
        if Ks > b: st['FAIL (b)'] = (D, L); return
        if Ks == b: st['(b) with equality'] = st.get('(b) with equality', 0) + 1
        if uA >= U1: st['FAIL (c)'] = (D, L, str(uA)); return
        if uA > 0: st['u_A positive'] = st.get('u_A positive', 0) + 1
        if uA > st.get('max u_A', (Fr(0),))[0]: st['max u_A'] = (uA, D, L)
        if Ks > st.get('max K_same small', (Fr(0),))[0]: st['max K_same small'] = (Ks, D, L)

def live_shape(D, L):
    # first live level of 3 for B = D with 0; returns (i1, k3) or None
    B = list(D) + [0]; i = 1
    while L % 3**i == 0:
        cl = {}
        for b in B: cl.setdefault(b % 3**(i-1), set()).add(b % 3**i)
        if any(len(s) == 3 for s in cl.values()): return i, len(cl)
        i += 1
    return None

def gen_C(rng):
    L = rng.choice([9, 15, 21, 27, 45, 63, 81, 105, 135, 189, 225, 315, 405, 243])
    n = rng.choice([1, 2, 2, 3, 3, 4, 4, 5, 6]); t = rng.choice([1, 2])
    T = gen_layer(rng, L, t, n)
    assert all(b % 3 == t for b in T)
    pool = inner_pool(rng, L, rng.choice(['uniform', 'few', 'chain3', 'prime', 'mix']))
    r0 = rng.randrange(0, 14 - n)
    if rng.random() < .5: E0 = [b for b in [rng.choice(pool) for _ in range(r0//2)] for _ in (0, 1)]
    else: E0 = [rng.choice(pool) for _ in range(r0)]
    return E0 + T, L

def check_C(E, L, st):
    E0 = [b for b in E if b % 3 == 0]; T = [b for b in E if b % 3]
    assert len(set(b % 3 for b in T)) == 1
    E = E0 + T; r = len(E); n0 = len(E0); n = len(T)
    i0 = list(range(n0)); iT = list(range(n0, r)); S = signs(r)
    M = L
    while M % 3 == 0: M //= 3
    vals = all_values(E, L); vals0 = sub_values(S, i0, E, L)
    key = 'n=%d' % n
    st['dec', key] = st.get(('dec', key), 0) + 1
    Tflat9 = np.zeros(1 << r, dtype=bool)
    sig = S[:, iT].sum(axis=1)
    for d in divisors(L):
        if d % 3: continue
        ex, v = vals[d]
        if d % 9:
            m = d // 3; f = flat_at(S, iT, E, m); ex0, v0 = vals0[m]; exm, vm = vals[m]
            st['(i) dec-divisor'] = st.get('(i) dec-divisor', 0) + 1
            if ex.any(): st['(i) with a value'] = st.get('(i) with a value', 0) + 1
            if not (ex == (f & ex0)).all() or not ((v == v0) | ~ex).all() or not ((exm & (vm == v)) | ~ex).all(): st['FAIL C(i)'] = (E, L, d); return
        else:
            f = flat_at(S, iT, E, d); ex0, v0 = vals0[d]
            st['(ii) dec-divisor'] = st.get('(ii) dec-divisor', 0) + 1
            if ex.any(): st['(ii) with a value'] = st.get('(ii) with a value', 0) + 1
            if not (ex == (f & ex0)).all() or not ((v == v0) | ~ex).all(): st['FAIL C(ii)'] = (E, L, d); return
            Tflat9 |= f
            if n in (2, 4) and (f & (sig != 0)).any(): st['FAIL C flat nonzero'] = (E, L, d); return
            if n == 3 and (f & (abs(sig) != 3)).any(): st['FAIL C three'] = (E, L, d); return
    lhs = count_same(vals, r)
    dM = divisors(M)
    valsM = {d: vals[d] for d in dM}
    cM = count_same(valsM, r)
    # values of E mod M as a decoration on Z_M: the same thing computed from the reduced residues
    cM2 = count_same(all_values([b % M for b in E], M), r)
    if not (cM == cM2).all(): st['FAIL E mod M'] = (E, L); return
    # u in V(E_0), u = r mod 2, not a value of E at a divisor of M
    cols = []
    for d in divisors(L):
        ex0, v0 = vals0[d]
        ok = ex0 & ((v0 - r) % 2 == 0)
        for dd in dM:
            exm, vm = vals[dd]; ok &= ~(exm & (vm == v0))
        cols.append(np.where(ok, v0, BIG))
    A = np.sort(np.stack(cols, axis=1), axis=1)
    extra = (A[:, 0] != BIG).astype(np.int64) + ((A[:, 1:] != A[:, :-1]) & (A[:, 1:] != BIG)).sum(axis=1)
    if (lhs > cM + Tflat9 * extra).any(): st['FAIL C(iii)'] = (E, L); return
    K = Fr(int(lhs.sum()), 1 << r); KM = Fr(int(cM.sum()), 1 << r)
    K0 = Fr(int(count_same(vals0, n0).sum()), 1 << r); K0o = Fr(int(count_same(vals0, n0, par=n0+1).sum()), 1 << r)
    if Tflat9.any(): st['T flat at some 9|d', key] = st.get(('T flat at some 9|d', key), 0) + 1
    if n == 1 and K != KM: st['FAIL C n=1'] = (E, L); return
    if n in (2, 4):
        b = KM + Pn(n, 0)*(K0 - 1)
        if K > b: st['FAIL C n=2,4'] = (E, L); return
        if K == b: st['equality', key] = st.get(('equality', key), 0) + 1
    if n == 3:
        b = KM + Fr(1, 4)*K0o
        if K > b: st['FAIL C n=3'] = (E, L); return
        if K == b: st['equality', key] = st.get(('equality', key), 0) + 1
    if n >= 5 and (Tflat9 & (sig != 0)).any(): st['flat at 9|d with nonzero sum', key] = st.get(('flat at 9|d with nonzero sum', key), 0) + 1

def check_shape1c(rng, st):
    # reduction of shape (1c): D' with first live level of 3 having at least two cells is 3^j E, E with one class
    L = rng.choice([9, 27, 81, 45, 135, 243])
    r = rng.randrange(1, 9)
    D = [rng.choice([3, 1, 1])*rng.randrange(L) % L for _ in range(r)] if rng.random() < .5 else [rng.randrange(L) for _ in range(r)]
    sh = live_shape(D, L)
    if sh is None or sh[1] < 2: return
    st['shape (1c) decorations'] = st.get('shape (1c) decorations', 0) + 1
    j = 0
    while all(b % 3**(j+1) == 0 for b in D): j += 1
    E = [b // 3**j for b in D]
    cls = set(b % 3 for b in E) - {0}
    if len(cls) != 1: st['FAIL shape (1c) reduction'] = (D, L); return
    if j > 0:
        st['shape (1c) with j>0'] = st.get('shape (1c) with j>0', 0) + 1
        if r <= 8 and K_same(D, L) != K_same(E, L // 3**j): st['FAIL shape (1c) K'] = (D, L); return

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed)
    st = {}; t0 = time.time(); i = 0
    while time.time() - t0 < secs and not any(str(k).startswith('FAIL') for k in st):
        i += 1
        if mode == 'A':
            if i % 4 == 1:
                import t_l3
                g = rng.choice([lambda: t_l3.gen_overlay(rng, 5), lambda: t_l3.gen_overlay(rng, 7), lambda: t_l3.gen_planted(rng, 5, 14),
                                lambda: t_l3.gen_planted(rng, 25, 14), lambda: t_l3.gen_planted(rng, 35, 14), lambda: t_l3.gen_planted(rng, 7, 14)])
                D, L = g()
            else:
                D, L = gen_A(rng, small=(i % 3 != 0))
            if len(D) > 14: continue
            check_A(D, L, st)
        else:
            if i % 4 == 0:
                for _ in range(50): check_shape1c(rng, st)
            else:
                E, L = gen_C(rng)
                if len(E) > 14 or len(set(b % 3 for b in E if b % 3)) != 1: continue
                check_C(E, L, st)
    for k in sorted(st, key=str): print(k, st[k] if not isinstance(st[k], tuple) else tuple(str(x) for x in st[k]))
    print("failures:", [k for k in st if str(k).startswith('FAIL')])
