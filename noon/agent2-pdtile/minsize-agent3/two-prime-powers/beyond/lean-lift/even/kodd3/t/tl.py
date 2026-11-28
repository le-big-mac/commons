# tl.py: library for role T.  Everything from the definitions; nothing imported from other folders.
#  - cyclotomic polynomials and the table  x^y mod Phi_d  (exact integers)
#  - places on Z_g (g squarefree) as coordinate tuples (CRT)
#  - exact rank and relation space of a set of g-th roots of unity (Gram matrix, Fractions)
#  - A(O), the recogniser "O is a tree of lines minus multiple points"
#  - exact count of the signings with a new value at g, by parity (two halves of the signs matched,
#    every match verified exactly)
#  - exact tree formula (Fractions) for the same probability when O* is a tree minus multiple points
import numpy as np, random, itertools
from fractions import Fraction
from math import comb


def factor(n):
    out, p = [], 2
    while p * p <= n:
        while n % p == 0:
            out.append(p); n //= p
        p += 1
    if n > 1: out.append(n)
    return out

def divisors(n):
    return [e for e in range(1, n + 1) if n % e == 0]

def mobius(n):
    f = factor(n)
    return 0 if len(set(f)) < len(f) else (-1) ** len(f)

_cyc = {}
def cyclo(d):
    if d in _cyc: return _cyc[d]
    num = [e for e in divisors(d) if mobius(d // e) == 1]
    den = [e for e in divisors(d) if mobius(d // e) == -1]
    deg = sum(num)
    poly = np.zeros(deg + 1, dtype=np.int64); poly[0] = 1
    for e in num:                      # multiply by x^e - 1
        new = -poly.copy(); new[e:] += poly[:-e]; poly = new
    for e in den:                      # divide by x^e - 1 exactly
        q = np.zeros_like(poly)
        for i in range(len(poly) - e):
            q[i] = (q[i - e] if i >= e else 0) - poly[i]
        chk = -q.copy(); chk[e:] += q[:-e]
        assert (chk == poly).all()
        poly = q
    phi = 1
    for p in set(factor(d)): phi *= (p - 1)
    for p in factor(d): pass
    k = d
    phi = sum(1 for t in range(1, d + 1) if np.gcd(t, d) == 1) if d < 20000 else None
    assert poly[phi] == 1 and (poly[phi + 1:] == 0).all()
    _cyc[d] = poly[:phi + 1].copy()
    return _cyc[d]

_tab = {}
def redtable(d):
    """R[y] = coefficients of x^y mod Phi_d, y = 0..d-1 (int16)."""
    if d in _tab: return _tab[d]
    Phi = cyclo(d); phi = len(Phi) - 1
    R = np.zeros((d, phi), dtype=np.int16)
    r = np.zeros(phi, dtype=np.int64); r[0] = 1
    for y in range(d):
        R[y] = r
        top = r[-1]
        r = np.roll(r, 1); r[0] = 0
        r = r - top * Phi[:-1]
    assert np.abs(R).max() < 30000
    _tab[d] = R
    return R

# ---------- places ----------
def crt_weights(S):
    g = 1
    for p in S: g *= p
    w = []
    for p in S:
        m = g // p
        w.append(m * pow(m, -1, p) % g)
    return g, w

def to_res(pt, S, g, w):
    return sum(c * wi for c, wi in zip(pt, w)) % g

def to_pt(y, S):
    return tuple(y % p for p in S)

# ---------- exact linear algebra (small) ----------
def nullspace_frac(G):
    """left = right nullspace of a symmetric integer matrix G (list of lists); returns (rank, basis of nullspace)."""
    n = len(G)
    M = [[Fraction(x) for x in row] for row in G]
    piv = []; row = 0
    for col in range(n):
        pr = None
        for i in range(row, n):
            if M[i][col] != 0: pr = i; break
        if pr is None: continue
        M[row], M[pr] = M[pr], M[row]
        inv = 1 / M[row][col]
        M[row] = [x * inv for x in M[row]]
        for i in range(n):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[row])]
        piv.append(col); row += 1
        if row == n: break
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fcol in free:
        v = [Fraction(0)] * n; v[fcol] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fcol]
        basis.append(v)
    return len(piv), basis

def rank_and_relations(O, g):
    """O: list of residues mod g.  Returns (rk_g(O), basis of K_g ∩ Q^O as lists of Fractions indexed like O)."""
    R = redtable(g)
    M = R[np.array(O)].astype(np.int64)
    G = (M @ M.T).tolist()
    rk, basis = nullspace_frac(G)
    # each basis vector b has b·G = 0, hence |b·M|^2 = 0, hence b·M = 0: a relation.  Checked:
    for b in basis:
        den = 1
        for x in b: den = den * x.denominator // np.gcd(den, x.denominator)
        bi = np.array([int(x * den) for x in b], dtype=object)
        assert all(int(c) == 0 for c in (bi @ M.astype(object)))
    return rk, basis

def A_of(O, basis, S, g):
    """the set of primes p of S such that some relation on O has a p-common value other than 0."""
    A = set()
    for p in S:
        gp = g // p; Rp = redtable(gp)
        idx = [i for i, y in enumerate(O) if y % p == 0]
        for b in basis:
            acc = [Fraction(0)] * Rp.shape[1]
            for i in idx:
                row = Rp[O[i] % gp]
                for k in np.nonzero(row)[0]:
                    acc[k] += b[i] * int(row[k])
            if any(x != 0 for x in acc):
                A.add(p); break
    return A

def is_tree_minus(O, basis, S, g, rng):
    """True iff there are lines l_p (p in S), connected union T, O ⊆ T, T∖O ⊆ multiple points, and the relation
    space on O is { sum u_p 1_(l_p) vanishing on T∖O }.  Returns (bool, info)."""
    n = len(S)
    if not basis: return False, 'no relation'
    # a generic relation
    co = [rng.randint(1, 10 ** 6) for _ in basis]
    a = {}
    for i, y in enumerate(O):
        val = sum(c * b[i] for c, b in zip(co, basis))
        if val != 0: a[y] = val
    lines = {}; us = {}
    for p in S:
        gp = g // p; Rp = redtable(gp).astype(np.int64)
        acc = [Fraction(0)] * Rp.shape[1]
        for y, val in a.items():
            if y % p == 0:
                row = Rp[y % gp]
                for k in np.nonzero(row)[0]:
                    acc[k] += val * int(row[k])
        nz = [k for k, x in enumerate(acc) if x != 0]
        if not nz: return False, 'w_p = 0'
        found = None
        for t in range(gp):
            row = Rp[t]
            k0 = nz[0]
            if row[k0] == 0: continue
            u = acc[k0] / int(row[k0])
            if all(acc[k] == u * int(row[k]) for k in range(len(acc))):
                found = (t, u); break
        if found is None: return False, 'w_p not a monomial'
        t, u = found
        lines[p] = set(y for y in range(g) if y % gp == t); us[p] = u
    T = set().union(*lines.values())
    if len(T) != 1 + sum(p - 1 for p in S): return False, 'not connected'
    for y in T:
        val = sum(us[p] for p in S if y in lines[p])
        if a.get(y, 0) != val: return False, 'not the line combination'
    if any(y not in T for y in a): return False, 'support outside T'
    if not set(O) <= T: return False, 'O not in T'
    N = T - set(O)
    for y in N:
        if sum(1 for p in S if y in lines[p]) < 2: return False, 'missing simple point'
    if len(basis) != n - len(N): return False, 'dimension'
    return True, (lines, N)

# ---------- trees of lines ----------
def random_tree(S, rng, shape='rand'):
    """lines: dict p -> list of points (tuples); built so that each new line passes through a point of the union."""
    order = list(S); rng.shuffle(order)
    idx = {p: i for i, p in enumerate(S)}
    c = tuple(rng.randrange(p) for p in S)
    lines = {}
    def line(p, z):
        return [tuple(t if i == idx[p] else z[i] for i in range(len(S))) for t in range(p)]
    first = order[0]
    lines[first] = line(first, c)
    pts = list(lines[first])
    for p in order[1:]:
        if shape == 'cross': z = c
        elif shape == 'crowd':
            # attach to distinct points of the first line when possible
            used = [z for z in lines[first] if sum(1 for q in lines if z in lines[q]) >= 2]
            cand = [z for z in lines[first] if z not in used]
            z = rng.choice(cand) if cand else rng.choice(pts)
        elif shape == 'path': z = rng.choice(lines[prev]) if len(lines) > 1 else rng.choice(pts)
        else: z = rng.choice(pts)
        lines[p] = line(p, z)
        pts = list(set(pts) | set(lines[p]))
        prev = p
    return lines

def P(n, t):
    if abs(t) > n or (n + t) % 2: return Fraction(0)
    return Fraction(comb(n, (n + t) // 2), 2 ** n)

def tree_prob(lines, mult, zero, S):
    """Exact probability (Fractions), for the decoration with mult[pt] elements at the point pt of the tree
    (mult 0 at a multiple point other than `zero` means: the point is in N), `zero` = the place 0,
    that s = sum u_l 1_l on O∖{0} for some u with every u_l ≠ 0 (vanishing on N).
    Returns (mass with sum of u even, mass with sum of u odd)."""
    through = {}
    for p, L in lines.items():
        for z in L: through.setdefault(z, []).append(p)
    def bound(p, parent):
        best = None
        for z in lines[p]:
            if z == parent or z == zero: continue
            ch = [q for q in through[z] if q != p]
            b = mult.get(z, 0) + sum(bound(q, z) for q in ch)
            best = b if best is None else min(best, b)
        return best
    def conv(d1, d2):
        out = {}
        for w1, (e1, o1) in d1.items():
            for w2, (e2, o2) in d2.items():
                e, o = out.get(w1 + w2, (Fraction(0), Fraction(0)))
                out[w1 + w2] = (e + e1 * e2 + o1 * o2, o + e1 * o2 + o1 * e2)
        return out
    def dist(p, parent):
        B = bound(p, parent)
        res = {}
        pre = []
        for z in lines[p]:
            if z == parent: continue
            ch = [q for q in through[z] if q != p]
            if ch:
                cv = None
                for q in ch:
                    d = dist(q, z)
                    cv = d if cv is None else conv(cv, d)
                pre.append((z, cv))
            else:
                pre.append((z, None))
        for t in range(-B, B + 1):
            if t == 0: continue
            e, o = Fraction(1), Fraction(0)
            dead = False
            for z, cv in pre:
                if cv is None:
                    if z == zero: continue
                    f = P(mult.get(z, 0), t)
                    e, o = e * f, o * f
                else:
                    if z == zero:
                        ge = sum(v[0] for v in cv.values()); go = sum(v[1] for v in cv.values())
                    elif mult.get(z, 0) == 0:
                        ge, go = cv.get(-t, (Fraction(0), Fraction(0)))
                    else:
                        ge = sum(P(mult[z], t + w) * v[0] for w, v in cv.items())
                        go = sum(P(mult[z], t + w) * v[1] for w, v in cv.items())
                    e, o = e * ge + o * go, e * go + o * ge
                if e == 0 and o == 0: dead = True; break
            if dead: continue
            if t % 2: e, o = o, e
            res[t] = (e, o)
        return res
    root = list(lines)[0]
    d = dist(root, None)
    return sum(v[0] for v in d.values()), sum(v[1] for v in d.values())

# ---------- signings ----------
_sg = {}
def signs(m):
    if m not in _sg:
        _sg[m] = (((np.arange(2 ** m, dtype=np.int64)[:, None] >> np.arange(m)) & 1) * 2 - 1).astype(np.int8)
    return _sg[m]

def count_new(D, g, rng, cap=200000):
    """D: list of residues mod g (g squarefree).  Exact numbers of signings with v_g new at g:
    returns (r, n_new_same, n_new_other, n_exist) (parity of v_g against r), or None if more than `cap` candidates."""
    S = sorted(set(factor(g)))
    D = np.array(D, dtype=np.int64); r = len(D)
    R = redtable(g)
    rows = R[D % g].astype(np.int64)
    W = np.array([rng.randrange(1, 2 ** 28) for _ in range(rows.shape[1] - 1)], dtype=np.int64)
    key = rows[:, 1:] @ W
    A = r // 2
    EA, EB = signs(A), signs(r - A)
    KA = EA.astype(np.int64) @ key[:A]; KB = EB.astype(np.int64) @ key[A:]
    order = np.argsort(KB, kind='stable'); KBs = KB[order]
    lo = np.searchsorted(KBs, -KA, 'left'); hi = np.searchsorted(KBs, -KA, 'right')
    cnt = hi - lo; total = int(cnt.sum())
    if total > cap: return None
    if total == 0: return (r, 0, 0, 0)
    ia = np.repeat(np.arange(len(KA)), cnt)
    start = np.cumsum(cnt) - cnt
    jb = order[np.arange(total) - np.repeat(start, cnt) + np.repeat(lo, cnt)]
    full = np.hstack([EA[ia], EB[jb]]).astype(np.int32)
    ok = np.ones(total, dtype=bool); v = np.zeros(total, dtype=np.int64)
    rows32 = rows.astype(np.int32)
    for s in range(0, total, 2000):
        Q = full[s:s + 2000] @ rows32
        ok[s:s + 2000] = (Q[:, 1:] == 0).all(axis=1); v[s:s + 2000] = -Q[:, 0]
    full = full[ok]; v = v[ok]
    new = np.ones(len(v), dtype=bool)
    for p in S:
        d = g // p
        Rd = redtable(d)[D % d].astype(np.int32)
        Qd = full @ Rd
        ex = (Qd[:, 1:] == 0).all(axis=1) if Qd.shape[1] > 1 else np.ones(len(v), dtype=bool)
        new &= ~(ex & (-Qd[:, 0] == v))
    other = ((v - r) % 2 == 1)
    return (r, int((new & ~other).sum()), int((new & other).sum()), int(len(v)))

def brute_new(D, g):
    """the same by listing all signings (for checking count_new on small cases)."""
    S = sorted(set(factor(g)))
    D = np.array(D, dtype=np.int64); r = len(D)
    E = signs(r).astype(np.int32)
    Q = E @ redtable(g)[D % g].astype(np.int32)
    ok = (Q[:, 1:] == 0).all(axis=1); v = -Q[ok, 0]; E = E[ok]
    new = np.ones(len(v), dtype=bool)
    for p in S:
        d = g // p
        Qd = E @ redtable(d)[D % d].astype(np.int32)
        ex = (Qd[:, 1:] == 0).all(axis=1) if Qd.shape[1] > 1 else np.ones(len(v), dtype=bool)
        new &= ~(ex & (-Qd[:, 0] == v))
    other = ((v - r) % 2 == 1)
    return (r, int((new & ~other).sum()), int((new & other).sum()), int(len(v)))


if __name__ == '__main__':
    # self-check: Phi_15, Phi_105; the known shares
    assert cyclo(15).tolist() == [1, -1, 0, 1, -1, 1, 0, -1, 1]
    assert cyclo(105)[7] == -2 and len(cyclo(105)) == 49
    rng = random.Random(1)
    # {1,2,3,7,9,11} on Z_15: K_other = 1/32 comes from one new value of the other parity at 15 (Lemma Y's equality)
    print('Z_15 [1,2,3,7,9,11]:', brute_new([1, 2, 3, 7, 9, 11], 15), count_new([1, 2, 3, 7, 9, 11], 15, rng))
    # Road B's equality of Lemma Y+ on Z_35: 1/2048 of 2^13 = 4 signings, other parity
    D = [0, 3, 5, 7, 8, 12, 13, 14, 18, 19, 21, 23, 26]
    print('Z_35 Road B equality:', brute_new(D, 35), count_new(D, 35, rng))
    # the family on Z_35: 5 | 7 singles: new at 35 with probability f_5 f_7 = 1/256, parity of r (n = 2 even)
    D = [7, 14, 21, 28, 5, 10, 15, 20, 25, 30]
    print('Z_35 family:', brute_new(D, 35), count_new(D, 35, rng), '2^10/256 =', 2 ** 10 // 256)
    ok = True
    for trial in range(300):
        g = rng.choice([15, 21, 35, 105])
        r = rng.randrange(2, 13)
        D = [rng.randrange(g) if rng.random() < .6 else rng.choice([0, g // 3 if g % 3 == 0 else 5, 7 % g, 1]) for _ in range(r)]
        a, b = brute_new(D, g), count_new(D, g, rng, cap=10 ** 7)
        if a != b: ok = False; print('MISMATCH', g, D, a, b)
    print('count_new agrees with the plain listing on 300 random decorations:', ok)
