# Referee's tests of Lemmas D17, E17, Theorems 1 and 2, Proposition 4, Corollary 5 of the text on seventeen elements.
# Every set is formed from "bad at d" (rcount.bad_sets, from the definition) and from the trees, as part 1 of the text defines it.
import sys, random, time
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
from rcount import bad_sets, signs, factor, divisors

_fc = {}
def fac(e):
    if e not in _fc:
        _fc[e] = factor(e)
    return _fc[e]

def full_groups(vals, idxs, p, i):
    g = {}
    for k in idxs:
        g.setdefault(vals[k] % p ** (i - 1), {}).setdefault(vals[k] % p ** i, []).append(k)
    out = []
    for sub in g.values():
        if len(sub) == p:
            parts = sorted(sub.values(), key=len, reverse=True)
            out.append((tuple(len(s) for s in parts), len(idxs) - sum(len(s) for s in parts), parts))
    return out

def live(vals, idxs, p, i):
    return bool(full_groups(vals, idxs, p, i))

def find_struct(vals, idxs, p, amax, sizes):
    for i in range(1, amax + 1):
        for sz, R, parts in full_groups(vals, idxs, p, i):
            if sz == tuple(sizes) and R == 0:
                return i, parts
    return None

def split3(vals, a3):
    for j in range(1, a3 + 1):
        cl = {}
        for k in range(len(vals)):
            cl.setdefault(vals[k] % 3 ** j, []).append(k)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)
    return 0, [list(range(len(vals)))]

def analyse(B, n):
    fails = []
    def chk(c, msg):
        if not c:
            fails.append(msg)
    E = signs(17); sums = E.sum(axis=1)
    f = fac(n); a3 = f.get(3, 0); mm = n // 3 ** a3
    bs = bad_sets(B, n)
    zero = np.zeros(E.shape[0], dtype=bool)
    allbad = zero.copy()
    for d in bs:
        allbad |= bs[d]
    count = 2 * int(allbad.sum())
    info = {'count': count}
    chk(count <= 17394, 'MORE THAN 17394')
    idx = list(range(17))
    es = divisors(mm)
    def alllive(e, idxs):
        return all(live(B, idxs, p, i) for p, i in fac(e).items())
    N = zero.copy()
    for e in es:
        N |= bs[e]
    Nq = {q: zero.copy() for q in (5, 7, 11, 13, 17)}
    for e in es:
        if e > 1 and alllive(e, idx):
            Nq[max(fac(e))] |= bs[e]
    un = zero.copy()
    for q in Nq:
        un |= Nq[q]
    chk((un == N).all(), 'N is not the union of the N_q')
    nq = {q: 2 * int(Nq[q].sum()) for q in Nq}
    info['nq'] = nq
    j0, cls = split3(B, a3)
    split = tuple(len(c) for c in cls)
    info['split'] = split
    def fs(p, sizes):
        return find_struct(B, idx, p, f.get(p, 0), sizes)
    h5 = fs(5, (13, 1, 1, 1, 1)); h7 = fs(7, (11,) + (1,) * 6); s11 = fs(11, (7,) + (1,) * 10)
    s13 = fs(13, (5,) + (1,) * 12); s13b = fs(13, (3, 3) + (1,) * 11)
    l17 = any(live(B, idx, 17, i) for i in range(1, f.get(17, 0) + 1))
    info['struct'] = (bool(h5), bool(h7), bool(s11), bool(s13), bool(s13b), l17)
    if split != (15, 1, 1):
        chk(count <= 15344, 'other split above 15344')
        info['kind'] = 'other split'
        return info, fails
    C = cls[0]; u1 = cls[1][0]; u2 = cls[2][0]
    t0 = 3 ** j0
    X = bs[t0]
    chk(2 * int(X.sum()) == 12870, 'X is not 12870')
    chk(bool((np.abs(sums[X]) == 3).all()), 'X sums not 3')
    for d in bs:
        if d % (3 * t0) == 0:
            chk(not bs[d].any(), '(D1) bad at a higher power of 3')
    for j in range(1, j0):
        for e in es:
            chk(not (bs[3 ** j * e] & ~bs[e]).any(), '(D1) step down')
    Y = zero.copy()
    for e in es:
        if e > 1:
            w = bs[t0 * e]
            if w.any():
                chk((B[u1] - B[u2]) % e == 0, '(D2) e does not divide u1 - u2')
                chk(bool((E[w][:, u1] == E[w][:, u2]).all()), '(D2) signs of u1, u2 differ')
            Y |= w
    Y &= ~X
    chk((allbad == (X | N | Y)).all(), '(D3) Bad is not X u N u Y')
    Didx = [k for k in idx if k != u2]
    Yq = {q: zero.copy() for q in (5, 7, 11, 13, 17)}
    for e in es:
        if e > 1 and alllive(e, Didx):
            Yq[max(fac(e))] |= bs[t0 * e] & ~X
    uy = zero.copy()
    for q in Yq:
        uy |= Yq[q]
    chk((uy == Y).all(), 'Y is not the union of the Y_q')
    yq = {q: 2 * int(Yq[q].sum()) for q in Yq}
    info['yq'] = yq
    chk(yq[5] <= 128 and yq[7] <= 70 and yq[11] <= 8 and yq[13] <= 2 and yq[17] == 0, 'bound on a Y_q: %r' % yq)
    # (E5), (E13)
    if h5:
        chk(yq[5] == 0, '(E5)')
        chk(not (yq[13] > 0 and nq[13] > 0), '(E13) first form')
        chk(nq[13] + yq[13] <= 20, '(E13) second form')
    a5 = f.get(5, 0)
    def cond5(A, S, sizes):
        for k in range(1, a5 + 1):
            ok = any(sz == sizes and R == 0 for sz, R, parts in full_groups(B, A, 5, k))
            if ok and len({B[x] % 5 ** k for x in S}) == 1 and (B[u1] - B[u2]) % 5 ** k == 0:
                return True
        return False
    if h7:
        T7 = h7[1][0]; S7 = [p[0] for p in h7[1][1:]]
        if not (u1 in T7 and u2 in T7):
            chk(yq[7] == 0, '(E7) Y_7 not empty with a single element of 3 outside T_7')
        else:
            Ap = [k for k in T7 if k != u2] + [S7[0]]
            c = cond5(Ap, S7, (7, 1, 1, 1, 1))
            chk((yq[7] == 70) == c, '(E7) iff: y7 %d cond %r' % (yq[7], c))
            if not c:
                chk(yq[7] <= 60, '(E7) otherwise at most 60')
        chk(nq[11] + yq[11] <= 76, '(E11) 76')
        if nq[11] + yq[11] == 76:
            chk(nq[11] == 70 and yq[11] == 6, '(E11) equality')
    if s11:
        T11 = s11[1][0]; S11 = [p[0] for p in s11[1][1:]]
        if not (u1 in T11 and u2 in T11):
            chk(yq[11] == 0, '(E11) Y_11 not empty with a single element of 3 outside T_11')
        elif h7:
            App = [k for k in T11 if k != u2] + [S11[0]]
            c = cond5(App, S11, (3, 1, 1, 1, 1))
            chk((yq[11] == 6) == c, '(E11) iff: y11 %d cond %r' % (yq[11], c))
            if not c:
                chk(yq[11] <= 4, '(E11) otherwise at most 4')
    # Theorem 1
    if not h5:
        chk(count <= 16874, 'Theorem 1, not heavy at 5')
        info['kind'] = 'not heavy at 5'
    elif not h7:
        chk(count <= 17234, 'Theorem 1, heavy at 5 and not at 7')
        info['kind'] = 'heavy at 5, not at 7'
    else:
        info['kind'] = 'heavy at 5 and at 7'
    # Theorem 2, Proposition 4, Corollary 5
    us = {u1, u2}
    S5 = set(p[0] for p in h5[1][1:]) if h5 else None
    S7s = set(p[0] for p in h7[1][1:]) if h7 else None
    S11s = set(p[0] for p in s11[1][1:]) if s11 else None
    vii = bool(h5 and h7 and not (us & S5) and not (us & S7s) and not (S5 & S7s))
    viii = bool(h5 and s11 and not (us & S5) and not (us & S11s) and not (S5 & S11s))
    ix = bool(s13 and not (u1 in s13[1][0] and u2 in s13[1][0]))
    six = bool(h5 and h7 and s11 and s13 and l17)
    all9 = six and vii and viii and ix
    info['conds'] = (vii, viii, ix)
    chk((count == 17394) == all9, 'Theorem 2 iff: count %d, nine conditions %r' % (count, all9))
    if h5 and h7:
        chk(yq[7] == 70 * vii, 'Proposition 4 (a): y7 %d (vii) %r' % (yq[7], vii))
        if s11:
            chk(yq[11] == 6 * viii, 'Proposition 4 (b): y11 %d (viii) %r' % (yq[11], viii))
    if six:
        pred = 17318 + 70 * vii + 6 * viii - 2 * (viii and not ix)
        chk(count == pred, 'Proposition 4 (c): count %d predicted %d' % (count, pred))
    base = bool(h5 and h7 and s11 and vii and viii)
    alpha = bool(s13 and l17 and not ix)
    beta = bool(s13 and ix and not l17)
    gamma = False; one_each = False
    if s13b:
        c1, c2 = s13b[1][0], s13b[1][1]
        one_each = (u1 in c1 and u2 in c2) or (u1 in c2 and u2 in c1)
        gamma = bool(l17 and not one_each)
    cor5 = base and (alpha or beta or gamma)
    chk((count == 17392) == cor5, 'Corollary 5 iff: count %d, conditions %r' % (count, cor5))
    if base and s13:
        pred = 17394 - 2 * (not ix) - 2 * (not l17)
        chk(count == pred, 'Corollary 5 first formula: count %d predicted %d' % (count, pred))
    if base and s13b:
        pred = 17392 - 2 * one_each - 2 * (not l17)
        chk(count == pred, 'Corollary 5 second formula: count %d predicted %d' % (count, pred))
    if not all9 and not cor5:
        chk(count <= 17390, 'neither Theorem 2 nor Corollary 5, above 17390')
    if all9:
        i5 = h5[0]; l7 = h7[0]; a11 = s11[0]
        w7 = bs[t0 * 5 ** i5 * 7 ** l7] & ~X; w11 = bs[t0 * 5 ** i5 * 11 ** a11] & ~X
        chk(2 * int(w7.sum()) == 70 and set(np.abs(sums[w7]).tolist()) == {15, 1, 5, 9}, 'Theorem 2: the 70')
        chk(2 * int(w11.sum()) == 6 and set(np.abs(sums[w11]).tolist()) == {3, 9, 13}, 'Theorem 2: the 6')
    info['cor5'] = (base, alpha, beta, gamma, one_each)
    return info, fails

# ---------------- building multisets ----------------
def crt(res, mods):
    n = 1
    for q in mods:
        n *= q
    B = []
    for k in range(17):
        x = 0
        for q, r in zip(mods, res):
            M = n // q
            x += r[k] * M * pow(M, -1, q)
        B.append(x % n)
    return B, n

def lay(rng, p, parts, deep=0, sub=None):
    """residues modulo p^(1+deep) (+1 level if sub): all in one class modulo p^deep; the parts are the classes at level deep+1;
    sub = (part number, list of sub-parts) splits one class again one level further down."""
    a = 1 + deep
    r0 = rng.randrange(p ** deep) if deep else 0
    digs = rng.sample(range(p), len(parts))
    res = [None] * 17
    for part, dg in zip(parts, digs):
        for k in part:
            res[k] = r0 + p ** deep * dg
    q = p ** a
    if sub is not None:
        which, subparts = sub
        d2 = rng.sample(range(p), len(subparts))
        for sp, dg in zip(subparts, d2):
            for k in sp:
                res[k] += q * dg
        q *= p
    return q, res

def cut(order, sizes):
    parts = []; pos = 0
    for s in sizes:
        parts.append(order[pos:pos + s]); pos += s
    return parts

def perturb(rng, order, k):
    o = order[:]
    for _ in range(k):
        i, j = rng.randrange(17), rng.randrange(17)
        o[i], o[j] = o[j], o[i]
    return o

def gen_thm2(rng, mode):
    """(i) to (vi); mode 'fam': the sets drawn so that (vii), (viii), (ix) hold or fail; 'cor5': (vii), (viii) forced, 13 and 17 varied."""
    pos = list(range(17)); rng.shuffle(pos)
    u = pos[:2]; rest = pos[2:]
    def pick(k, avoid, force):
        free = [x for x in range(17) if x not in avoid]
        if (force or rng.random() < 0.6) and len(free) >= k:
            return rng.sample(free, k)
        return rng.sample(range(17), k)
    force = (mode == 'cor5')
    S5 = pick(4, set(u), force)
    S7 = pick(6, set(u) | set(S5), force)
    S11 = pick(10, set(u) | set(S5), force)
    r = rng.random()
    if r < 0.4:
        T13 = u + rng.sample(rest, 3)
    elif r < 0.7:
        T13 = [rng.choice(u)] + rng.sample(rest, 4)
    else:
        T13 = rng.sample(rest, 5)
    def heavyparts(S):
        T = [x for x in range(17) if x not in S]
        return [T] + [[x] for x in S]
    deep = [1 if rng.random() < 0.12 else 0 for _ in range(6)]
    mods = []; res = []
    C = [x for x in range(17) if x not in u]
    q, r3 = lay(rng, 3, [C, [u[0]], [u[1]]], deep[0]); mods.append(q); res.append(r3)
    sub5 = None
    if rng.random() < 0.1:
        T5 = [x for x in range(17) if x not in S5]; rng.shuffle(T5)
        sub5 = (0, cut(T5, rng.choice([(9, 1, 1, 1, 1), (5, 2, 2, 2, 2), (3, 3, 3, 2, 2), (5, 5, 1, 1, 1)])))
    q, r5 = lay(rng, 5, heavyparts(S5), deep[1], sub5); mods.append(q); res.append(r5)
    q, r7 = lay(rng, 7, heavyparts(S7), deep[2]); mods.append(q); res.append(r7)
    q, r11 = lay(rng, 11, heavyparts(S11), deep[3]); mods.append(q); res.append(r11)
    kind13 = 'five'
    if mode == 'cor5':
        r = rng.random()
        if r < 0.45:
            parts13 = [T13] + [[x] for x in range(17) if x not in T13]
        elif r < 0.85:
            kind13 = 'threes'
            rr = rng.random()
            if rr < 0.35:
                c1 = [u[0]] + rng.sample(rest, 2); c2 = [u[1]] + rng.sample([x for x in rest if x not in c1], 2)
            elif rr < 0.6:
                c1 = u + rng.sample(rest, 1); c2 = rng.sample([x for x in rest if x not in c1], 3)
            elif rr < 0.8:
                c1 = [u[0]] + rng.sample(rest, 2); c2 = rng.sample([x for x in rest if x not in c1], 3)
            else:
                c1 = rng.sample(rest, 3); c2 = rng.sample([x for x in rest if x not in c1], 3)
            parts13 = [c1, c2] + [[x] for x in range(17) if x not in c1 + c2]
        else:
            kind13 = 'other'
            o = list(range(17)); rng.shuffle(o)
            if rng.random() < 0.5:
                o = u + [x for x in o if x not in u]
            parts13 = cut(o, rng.choice([(4, 2) + (1,) * 11, (3, 2, 2) + (1,) * 10, (2, 2, 2, 2) + (1,) * 9, (2, 4) + (1,) * 11, (2, 3, 2) + (1,) * 10]))
    else:
        parts13 = [T13] + [[x] for x in range(17) if x not in T13]
    q, r13 = lay(rng, 13, parts13, deep[4]); mods.append(q); res.append(r13)
    if mode == 'cor5' and rng.random() < 0.45:
        o = list(range(17)); rng.shuffle(o)
        if rng.random() < 0.4:
            o = u + [x for x in o if x not in u]
        parts17 = cut(o, (2,) + (1,) * 15)
    else:
        parts17 = [[x] for x in range(17)]
    q, r17 = lay(rng, 17, parts17, deep[5]); mods.append(q); res.append(r17)
    B, n = crt(res, mods)
    return B, n, kind13

L5 = [(13, 1, 1, 1, 1), (13, 1, 1, 1, 1), (12, 2, 1, 1, 1), (11, 3, 1, 1, 1), (11, 2, 2, 1, 1), (9, 5, 1, 1, 1), (10, 4, 1, 1, 1), (10, 3, 2, 1, 1), (7, 7, 1, 1, 1), (14, 1, 1, 1)]
L7 = [(11,) + (1,) * 6, (11,) + (1,) * 6, (10, 2) + (1,) * 5, (9, 3) + (1,) * 5, (8, 4) + (1,) * 5, (7, 5) + (1,) * 5, (9, 2, 2) + (1,) * 4, (12,) + (1,) * 5, (5, 2, 2, 2, 2, 2, 2), (3, 3, 3, 2, 2, 2, 2), (4, 3, 2, 2, 2, 2, 2)]
L11 = [(7,) + (1,) * 10, (7,) + (1,) * 10, (6, 2) + (1,) * 9, (5, 3) + (1,) * 9, (4, 4) + (1,) * 9, (3, 3, 3) + (1,) * 8, (8,) + (1,) * 9]
L13 = [(5,) + (1,) * 12, (5,) + (1,) * 12, (4, 2) + (1,) * 11, (3, 3) + (1,) * 11, (3, 2, 2) + (1,) * 10, (6,) + (1,) * 11]
L17 = [(1,) * 17, (1,) * 17, (2,) + (1,) * 15]
L3 = [(15, 1, 1)] * 8 + [(14, 2, 1), (13, 3, 1), (16, 1), (15, 2)]

def gen_near(rng):
    """structures near the extremal ones at every prime, laid along one order (with a few exchanges), big class first or last."""
    base = list(range(17)); rng.shuffle(base)
    mods = []; res = []
    for p, L in ((3, L3), (5, L5), (7, L7), (11, L11), (13, L13), (17, L17)):
        sizes = list(rng.choice(L))
        r = rng.random()
        if r < 0.35:
            sizes = sizes[::-1]          # single elements first along the order
        elif r < 0.5:
            rng.shuffle(sizes)
        elif r < 0.6:
            sizes = sizes[1:] + sizes[:1]
        order = perturb(rng, base, rng.choice((0, 0, 1, 2, 5)))
        if p == 3 and rng.random() < 0.8:
            order = base[:]
            sizes = sorted(sizes)       # u_1, u_2 first along the base order
        q, rr = lay(rng, p, cut(order, sizes), 1 if rng.random() < 0.08 else 0)
        mods.append(q); res.append(rr)
    B, n = crt(res, mods)
    return B, n, 'near'

def gen_target(rng):
    """built to make Y_13 or the second kind of Y_11 nonempty, or Y_7 with other structures of the eleven elements."""
    pos = list(range(17)); rng.shuffle(pos)
    u = pos[:2]; S5 = pos[2:6]; rest = pos[6:]
    C = [x for x in range(17) if x not in u]
    T5 = [x for x in range(17) if x not in S5]
    mods = []; res = []
    q, r = lay(rng, 3, [C, [u[0]], [u[1]]]); mods.append(q); res.append(r)
    kind = rng.choice(['y13', 'y13b', 'y11seven', 'y7other', 'y13n5'])
    p5 = [T5] + [[x] for x in S5]
    if kind == 'y13n5':   # not heavy at 5: sixteen elements with (4,1^12) at 13 on a five-element set with another structure of 5
        o = S5 + rest + u
        p5 = cut(o, rng.choice([(1, 1, 1, 1, 13), (1, 1, 1, 2, 12), (1, 1, 1, 1, 13)]))
    q, r = lay(rng, 5, p5); mods.append(q); res.append(r)
    if kind == 'y11seven':
        T11 = u + S5 + rest[:1]; S11 = [x for x in range(17) if x not in T11]
        p7 = [S11, u] + [[x] for x in S5 + rest[:1]]
    elif kind == 'y7other':
        T7 = u + S5 + rest[:5]; S7 = [x for x in range(17) if x not in T7]
        p7 = [T7] + [[x] for x in S7]
        # another structure of 5 on the eleven elements: move some of S5's residues
        alt = rng.choice([(5, 3, 1, 1, 1), (3, 3, 3, 1, 1), (7, 1, 1, 1, 1)])
        A = [u[0]] + rest[:5] + [S7[0]] + S5
        rng.shuffle(A)
        parts = cut(A, alt)
        digs = rng.sample(range(5), 5)
        r5 = res[-1]
        for part, dg in zip(parts, digs):
            for k in part:
                r5[k] = dg
        b0 = S7[0]
        for k in S7:
            r5[k] = r5[b0]
        r5[u[1]] = r5[u[0]]
        T11 = u + S5 + rest[:1]; S11 = [x for x in range(17) if x not in T11]
    else:
        o = list(range(17)); rng.shuffle(o)
        p7 = cut(o, rng.choice(L7))
        T11 = u + S5 + rest[:1]; S11 = [x for x in range(17) if x not in T11]
    q, r = lay(rng, 7, p7); mods.append(q); res.append(r)
    q, r = lay(rng, 11, [T11] + [[x] for x in S11]); mods.append(q); res.append(r)
    if kind in ('y13', 'y13n5'):
        p13 = [S5, u] + [[x] for x in rest]
    elif kind == 'y13b':
        p13 = [S5[:3] + rest[:1], u] + [[x] for x in S5[3:] + rest[1:]]
    else:
        o = list(range(17)); rng.shuffle(o)
        p13 = cut(o, rng.choice(L13))
    q, r = lay(rng, 13, p13); mods.append(q); res.append(r)
    q, r = lay(rng, 17, [[x] for x in range(17)]); mods.append(q); res.append(r)
    B, n = crt(res, mods)
    return B, n, kind

def main():
    fam = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
    rng = random.Random(seed)
    t = time.time(); ncase = 0; nfail = 0
    tally = Counter(); best = Counter(); ymax = Counter()
    while time.time() - t < budget:
        if fam == 'fam':
            B, n, kind = gen_thm2(rng, 'fam')
        elif fam == 'cor5':
            B, n, kind = gen_thm2(rng, 'cor5')
        elif fam == 'near':
            B, n, kind = gen_near(rng)
        else:
            B, n, kind = gen_target(rng)
        info, fails = analyse(B, n)
        ncase += 1
        key = (kind, info['split'], info.get('kind'), info.get('conds'), info['struct'], info['count'])
        tally[key] += 1
        best[(info['split'] == (15, 1, 1), info.get('kind'))] = max(best[(info['split'] == (15, 1, 1), info.get('kind'))], info['count'])
        if 'yq' in info:
            for q in info['yq']:
                ymax['Y_%d' % q] = max(ymax['Y_%d' % q], info['yq'][q])
            hh = info['struct']
            if hh[0]:
                ymax['heavy at 5: N_13 + Y_13'] = max(ymax['heavy at 5: N_13 + Y_13'], info['nq'][13] + info['yq'][13])
                ymax['heavy at 5: Y_13'] = max(ymax['heavy at 5: Y_13'], info['yq'][13])
            if hh[1]:
                ymax['heavy at 7: N_11 + Y_11'] = max(ymax['heavy at 7: N_11 + Y_11'], info['nq'][11] + info['yq'][11])
            else:
                ymax['not heavy at 7: N_11 + Y_11'] = max(ymax['not heavy at 7: N_11 + Y_11'], info['nq'][11] + info['yq'][11])
        if fails:
            nfail += 1
            print('FAILURE', fails, 'B =', B, 'n =', n, info, flush=True)
    print('%s seed %d: %d multisets of seventeen elements, %d with a failed assertion, %.0f seconds' % (fam, seed, ncase, nfail, time.time() - t))
    print('largest counts by case:', sorted(best.items(), key=str))
    print('largest values:', sorted(ymax.items()))
    agg = Counter()
    for (kind, split, k2, conds, struct, count), c in tally.items():
        agg[(kind, split == (15, 1, 1), k2, conds, struct, count)] += c
    for key, c in sorted(agg.items(), key=str):
        print('  ', key, c)

if __name__ == '__main__':
    main()
