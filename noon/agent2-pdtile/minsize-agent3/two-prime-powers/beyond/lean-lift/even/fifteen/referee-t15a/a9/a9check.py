"""a9check.py (referee, copy A9): exact counts FROM THE DEFINITION at powers of 5.

A signing eps of A (m elements of Z_n, n = 5^a) is bad at d = 5^k iff f(zeta) = 0 for the primitive d-th roots,
f(X) = sum eps_b X^(b mod d); as X^d - 1 = Phi_d(X) (X^(d/5) - 1) with coprime factors, this is
f(X) (1 - X^(d/5)) = 0 in Z[X]/(X^d - 1): the integer vector w, w_r = c(r) - c(r - d/5), is 0.
w is nonzero only at the at most 2m positions b, b + d/5; they are numbered per multiset and w is hashed
exactly in balanced base 21 (|w_r| <= m <= 10), 13 positions per int64, two hashes (26 >= 20 positions).
Nothing here is taken from the author's programs.

modes:  selftest | exh m a [all] | rand m a count seed
"""
import sys, time, itertools, random
from math import comb
from collections import Counter, defaultdict
import numpy as np

BASE = 21; NPOS = 13
PW1 = np.array([BASE ** t if t < NPOS else 0 for t in range(20)], dtype=np.int64)
PW2 = np.array([BASE ** (t - NPOS) if t >= NPOS else 0 for t in range(20)], dtype=np.int64)

def signs(m):
    """all signings with first sign +; column t of the expansion has sign - on element j >= 1 iff bit j-1 of t"""
    t = np.arange(1 << (m - 1), dtype=np.int64)
    S = np.ones((1 << (m - 1), m), dtype=np.int64)
    for j in range(1, m): S[:, j] = 1 - 2 * ((t >> (j - 1)) & 1)
    return S
SIGNS = {m: signs(m) for m in range(2, 11)}

def expand(h):
    M, m = h.shape
    out = np.empty((M, 1 << (m - 1)), dtype=np.int64)
    out[:, 0] = h[:, 0]
    for j in range(1, m):
        k = 1 << (j - 1)
        c = h[:, j:j + 1]
        np.subtract(out[:, :k], c, out=out[:, k:2 * k])
        out[:, :k] += c
    return out

def bad_at(B, d):
    """bool array M x 2^(m-1): signing (first sign +) bad at d = 5^k, from the definition (see the head)"""
    M, m = B.shape
    q = d // 5
    r = B % d
    r2 = (r + q) % d
    V = np.concatenate([r, r2], axis=1)
    order = np.argsort(V, axis=1, kind='stable')
    Vs = np.take_along_axis(V, order, axis=1)
    new = np.ones(V.shape, dtype=np.int64)
    new[:, 1:] = (Vs[:, 1:] != Vs[:, :-1])
    rank = np.cumsum(new, axis=1) - 1
    idx = np.empty_like(rank)
    np.put_along_axis(idx, order, rank, axis=1)
    i1 = idx[:, :m]; i2 = idx[:, m:]
    res = None
    for PW in (PW1, PW2):
        h = PW[i1] - PW[i2]
        if not h.any():
            continue
        z = (expand(h) == 0)
        res = z if res is None else (res & z)
    if res is None: res = np.ones((M, 1 << (m - 1)), dtype=bool)
    return res

def struct_keys(B, k):
    """level k of 5: groups = classes mod 5^(k-1), subclasses = classes mod 5^k.
    key = sum over c of (number of subclasses of size c in FULL groups) << 4(c-1); 0 if the level is not live"""
    d = 5 ** k; g = d // 5
    r = B % d; grp = B % g; dig = r // g
    bits = (1 << dig)
    eqg = grp[:, :, None] == grp[:, None, :]
    gm = np.bitwise_or.reduce(np.where(eqg, bits[:, None, :], 0), axis=2)
    full = gm == 31
    cnt = (r[:, :, None] == r[:, None, :]).sum(axis=2)
    key = np.zeros(B.shape[0], dtype=np.int64)
    m = B.shape[1]
    for c in range(1, m + 1):
        nc = (full & (cnt == c)).sum(axis=1) // c
        key += nc.astype(np.int64) << (4 * (c - 1))
    return key, full, cnt

def decode(key, m):
    sizes = []
    for c in range(1, m + 1):
        sizes += [c] * ((key >> (4 * (c - 1))) & 15)
    sizes.sort(reverse=True)
    R = m - sum(sizes)
    if not sizes: return (), R
    if len(sizes) == 5: return (tuple(sizes),), R
    if len(sizes) == 10 and set(sizes) == {1}: return ((1,) * 5, (1,) * 5), R
    raise SystemExit(('cannot decode', key, sizes))

def tool1(groups, R, nonzero, m):
    """the bound of the text's first tool for one level (written from its words)"""
    if not groups:                       # not live: every sum 0
        if nonzero or m % 2: return 0
        return comb(m, m // 2)
    if R % 2: return 0
    for g in groups:
        if len({x % 2 for x in g}) != 1: return 0
    tot = [0]
    def rec(j, ssum, w):
        if j == len(groups):
            if (not nonzero) or ssum != 0: tot[0] += w
            return
        g = groups[j]
        for s in range(-min(g), min(g) + 1):
            if (s - g[0]) % 2: continue
            ww = w
            for x in g: ww *= comb(x, (x + s) // 2)
            rec(j + 1, ssum + s, ww)
    rec(0, 0, 1)
    return tot[0] * comb(R, R // 2)

K51111 = 4 + (1 << 16)                 # four subclasses of size 1 and one of size 5, all in the full group (R = 0 for m = 9)

class Acc:
    def __init__(self, m, a):
        self.m = m; self.a = a; self.n = 0
        self.lev = Counter()            # (level, key, n_all, n_nz) -> multisets   (numbers of the half: first sign +)
        self.tot = Counter(); self.totnz = Counter(); self.nlev = Counter()
        self.viol = defaultdict(list); self.nviol = Counter()
        self.n51111 = 0; self.n51111_bylevel = Counter(); self.setcmp = 0
    def bad(self, kind, rows):
        self.nviol[kind] += len(rows)
        for row in rows[:10]:
            if len(self.viol[kind]) < 10: self.viol[kind].append([int(x) for x in row])

def analyse(B, a, acc):
    M, m = B.shape
    S = SIGNS[m]; ssum = S.sum(axis=1); nz = ssum != 0
    P = np.zeros((M, S.shape[0]), dtype=bool)
    nlev = np.zeros(M, dtype=np.int64)
    has = np.zeros(M, dtype=bool)
    acc.n += M
    for k in range(1, a + 1):
        bad = bad_at(B, 5 ** k)
        key, full, cnt = struct_keys(B, k)
        n_all = bad.sum(axis=1).astype(np.int64); n_nz = (bad & nz).sum(axis=1).astype(np.int64)
        code = (key << 22) | (n_all << 11) | n_nz
        u, c = np.unique(code, return_counts=True)
        for uu, cc in zip(u.tolist(), c.tolist()):
            acc.lev[(k, uu >> 22, (uu >> 11) & 2047, uu & 2047)] += cc
        P |= bad
        nlev += (n_nz > 0) if m % 2 == 0 else (n_all > 0)
        if m == 9:
            hk = key == K51111
            has |= hk
            if hk.any():
                rows = np.nonzero(hk)[0]
                acc.n51111_bylevel[k] += len(rows)
                sg = (full[rows] & (cnt[rows] == 1)).astype(np.int64)
                Ssg = sg @ S.T; Soth = (1 - sg) @ S.T
                ev = ((Ssg == 4) & (Soth == 1)) | ((Ssg == -4) & (Soth == -1))
                neq = (ev != bad[rows]).any(axis=1)
                acc.setcmp += len(rows)
                if neq.any(): acc.bad('A9: event named != bad at 5^k for ((5,1,1,1,1);0)', B[rows[neq]])
                # P5 = {bad at 5^k}: checked after the loop through P
                acc._ev = getattr(acc, '_ev', None)
                if not hasattr(acc, '_evrows'): acc._evrows = []
                acc._evrows.append((rows, ev))
    Pnz = P & nz
    tot = 2 * (P | ~nz).sum(axis=1) if m % 2 == 0 else 2 * P.sum(axis=1)     # P5 includes "bad at 1" = sum 0
    totnz = 2 * Pnz.sum(axis=1)
    for v, c in zip(*np.unique(tot, return_counts=True)): acc.tot[int(v)] += int(c)
    for v, c in zip(*np.unique(totnz, return_counts=True)): acc.totnz[int(v)] += int(c)
    for v, c in zip(*np.unique(nlev, return_counts=True)): acc.nlev[int(v)] += int(c)
    if m == 9:
        acc.n51111 += int(has.sum())
        for rows, ev in getattr(acc, '_evrows', []):
            neq = (ev != P[rows]).any(axis=1)
            if neq.any(): acc.bad('A9: P5 != the event named for ((5,1,1,1,1);0)', B[rows[neq]])
        acc._evrows = []
        x = tot > 20
        if x.any(): acc.bad('A9: |P5| > 20', B[x])
        x = (tot == 20) != has
        if x.any(): acc.bad('A9: |P5| = 20 not equivalent to ((5,1,1,1,1);0) at some level', B[x])
        x = (~has) & (tot > 18)
        if x.any(): acc.bad('A9: no ((5,1,1,1,1);0) and |P5| > 18', B[x])
        x = nlev > 1
        if x.any(): acc.bad('A9: two levels with a bad signing', B[x])
    elif m == 7:
        x = tot > 6
        if x.any(): acc.bad('A7: |P5| > 6', B[x])
        x = nlev > 1
        if x.any(): acc.bad('seven: two levels with a bad signing (not claimed by A7 as quoted; recorded)', B[x])
    elif m == 10:
        x = totnz > 2
        if x.any(): acc.bad('ten: more than 2 signings bad at a power of 5 outside sum 0', B[x])
    elif m in (2, 4, 6, 8):
        x = totnz > 0
        if x.any(): acc.bad('%d: a signing bad at a power of 5 with sum not 0' % m, B[x])
    elif m == 3:
        x = totnz > 0
        if x.any(): acc.bad('three: a signing bad at a power of 5', B[x])
    elif m == 5:
        x = (P & (ssum != 5)).any(axis=1)
        if x.any(): acc.bad('five: a signing bad at a power of 5 without five equal signs', B[x])

def report(acc, title, t0):
    m = acc.m
    print('==', title)
    print('multisets gone through:', acc.n, ' seconds:', round(time.time() - t0, 1))
    print('|P5| (signings of %d, "bad at 1" included) -> multisets:' % (1 << m), dict(sorted(acc.tot.items())))
    print('|P5 outside sum 0| -> multisets:', dict(sorted(acc.totnz.items())))
    print('number of levels with a bad signing (outside sum 0 for even m) -> multisets:', dict(sorted(acc.nlev.items())))
    if m == 9:
        print('multisets with ((5,1,1,1,1);0) at some level:', acc.n51111, ' by level:', dict(sorted(acc.n51111_bylevel.items())),
              ' sets compared with the event named:', acc.setcmp)
    # per structure, per level: the largest count met against the first tool
    best = {}
    for (k, key, n_all, n_nz), c in acc.lev.items():
        e = best.setdefault((k, key), [0, 0, 0, Counter()])
        e[0] += c; e[1] = max(e[1], 2 * n_all); e[2] = max(e[2], 2 * n_nz); e[3][2 * n_all] += c
    over = 0
    print('level, structure (full groups; R), multisets, largest |bad at 5^k| met, bound of the first tool, largest outside sum 0, its bound:')
    for (k, key) in sorted(best, key=lambda kk: (kk[0], -best[kk][1], kk[1])):
        e = best[(k, key)]
        groups, R = decode(key, m)
        b_all = tool1(groups, R, False, m); b_nz = tool1(groups, R, True, m)
        flag = ''
        if e[1] > b_all or e[2] > b_nz: flag = '   <-- ABOVE THE BOUND'; over += 1
        if e[1] > 0 or b_all > 0 or flag:
            print('  level', k, (groups, R) if groups else 'not live', e[0], e[1], b_all, e[2], b_nz, flag)
    nshown = sum(1 for kk in best)
    print('structures (level, structure) met:', nshown, ' above the bound of the first tool:', over)
    print('violations by kind:', dict(acc.nviol) if acc.nviol else 'none')
    for kind, rows in acc.viol.items():
        for row in rows: print('   VIOLATION', kind, row)
    sys.stdout.flush()

# ---------------------------------------------------------------- generators
def exh_chunks(m, n, M, with_zero):
    if with_zero:
        it = itertools.combinations_with_replacement(range(n), m - 1); w = m - 1
    else:
        it = itertools.combinations_with_replacement(range(n), m); w = m
    while True:
        flat = np.fromiter(itertools.chain.from_iterable(itertools.islice(it, M)), dtype=np.int64)
        if flat.size == 0: return
        Bm = flat.reshape(-1, w)
        if with_zero: Bm = np.concatenate([np.zeros((Bm.shape[0], 1), np.int64), Bm], axis=1)
        yield Bm

def rsplit(idxs, rng):
    k = len(idxs)
    u = rng.random()
    digs = list(range(5)); rng.shuffle(digs)
    if k == 1 or u < 0.25: return [(digs[0], idxs)]
    if u < 0.60:
        s = rng.randint(1, min(4, k - 1))
        return [(digs[0], idxs[s:])] + [(digs[1 + t], [idxs[t]]) for t in range(s)]
    out = {}
    if u < 0.80:
        for i in idxs: out.setdefault(rng.randrange(5), []).append(i)
    else:
        nd = rng.randint(2, 5)
        for t, i in enumerate(idxs):
            out.setdefault(digs[t] if t < nd else digs[rng.randrange(nd)], []).append(i)
    return list(out.items())

def place(idxs, sizes, rng):
    digs = list(range(5)); rng.shuffle(digs)
    out = []; p = 0
    for t, s in enumerate(sizes):
        out.append((digs[t], idxs[p:p + s])); p += s
    return out

def gen_one(m, a, rng):
    res = [0] * m
    def rec(idxs, level, prefix, plan):
        if level == a:
            for i in idxs: res[i] = prefix
            return
        if plan is not None and plan[0] is not None:
            parts = place(idxs, plan[0], rng); sub = plan[1]
        else:
            parts = rsplit(idxs, rng); sub = [None] * len(parts)
        for (dg, cl), pl in zip(parts, sub):
            rec(cl, level + 1, prefix + dg * 5 ** level, pl)
    u = rng.random()
    idxs = list(range(m)); rng.shuffle(idxs)
    if u < 0.2:
        return [rng.randrange(5 ** a) for _ in range(m)]
    t0 = rng.randint(0, max(0, a - 2))
    pref = rng.randrange(5 ** t0)
    plan = None
    if u < 0.6:
        L = None
        if m == 9:
            L = rng.choice([((5, 1, 1, 1, 1), [None] * 5), ((3, 3, 1, 1, 1), [None] * 5),
                            ((7, 2), [((3, 1, 1, 1, 1), [None] * 5), ((2,), [None])]),
                            ((5, 4), [((1, 1, 1, 1, 1), [None] * 5), ((4,), [None])]),
                            ((5, 4), [((1, 1, 1, 1, 1), [None] * 5), ((2, 2), [None, None])]),
                            ((5, 2, 2), [((1, 1, 1, 1, 1), [None] * 5), ((2,), [None]), ((2,), [None])]),
                            ((5, 1, 1, 1, 1), [((1, 1, 1, 1, 1), [None] * 5), None, None, None, None]),
                            ((3, 3, 3), [None, None, None]), ((5, 1, 1, 1, 1), [((3, 2), [None, None]), None, None, None, None])])
        elif m == 10:
            L = rng.choice([((2, 2, 2, 2, 2), [None] * 5), ((5, 5), [((1, 1, 1, 1, 1), [None] * 5), ((1, 1, 1, 1, 1), [None] * 5)]),
                            ((6, 1, 1, 1, 1), [None] * 5), ((4, 2, 2, 1, 1), [None] * 5), ((6, 4), [((2, 1, 1, 1, 1), [None] * 5), ((4,), [None])]),
                            ((2, 2, 2, 2, 2), [((2,), [None])] * 5), ((5, 5), [((1, 1, 1, 1, 1), [None] * 5), ((5,), [None])]),
                            ((8, 2), [((4, 1, 1, 1, 1), [None] * 5), ((2,), [None])])])
        elif m == 7:
            L = rng.choice([((3, 1, 1, 1, 1), [None] * 5), ((5, 2), [((1, 1, 1, 1, 1), [None] * 5), ((2,), [None])]),
                            ((3, 1, 1, 1, 1), [((1, 1, 1), [None] * 3), None, None, None, None])])
        elif m == 8:
            L = rng.choice([((4, 1, 1, 1, 1), [None] * 5), ((2, 2, 2, 1, 1), [None] * 5), ((5, 3), [((1, 1, 1, 1, 1), [None] * 5), ((3,), [None])]),
                            ((7, 1), [((3, 1, 1, 1, 1), [None] * 5), ((1,), [None])])])
        elif m == 6:
            L = rng.choice([((2, 1, 1, 1, 1), [None] * 5), ((5, 1), [((1, 1, 1, 1, 1), [None] * 5), ((1,), [None])])])
        elif m == 5:
            L = ((1, 1, 1, 1, 1), [None] * 5)
        if L is not None and len(L[1]) > 0 and t0 + 1 + (1 if any(x is not None for x in L[1]) else 0) <= a:
            plan = L
    rec(idxs, t0, pref, plan)
    return res

def rand_chunks(m, a, count, seed, M):
    rng = random.Random(seed)
    left = count
    while left > 0:
        k = min(M, left); left -= k
        yield np.array([gen_one(m, a, rng) for _ in range(k)], dtype=np.int64)

def selftest():
    t0 = time.time(); rng = random.Random(7); ncmp = 0; nbad = 0
    for m in range(2, 11):
        for a in (1, 2, 3, 4):
            B = np.array([gen_one(m, a, rng) for _ in range(300)], dtype=np.int64)
            S = SIGNS[m].astype(np.complex128)
            for k in range(1, a + 1):
                d = 5 ** k
                ex = bad_at(B, d)
                z = np.exp(2j * np.pi * (B % d) / d)
                fl = np.abs(z @ S.T) < 1e-9
                if not (ex == fl).all(): raise SystemExit(('SELFTEST FAILS', m, a, k))
                ncmp += ex.size; nbad += int(ex.sum())
    # two cases by hand: {0,1,2,3,4} on Z_5: bad at 5 exactly with five equal signs; nine = {0 x5, 1,2,3,4}: 10 of the half
    b = bad_at(np.array([[0, 1, 2, 3, 4]]), 5); assert b.sum() == 1 and b[0, 0]
    b = bad_at(np.array([[0, 0, 0, 0, 0, 1, 2, 3, 4]]), 5); assert b.sum() == 10
    print('selftest: exact test against floating evaluation at exp(2 pi i/d): signings compared', ncmp, ', bad among them', nbad,
          ', differences 0; two cases by hand as expected; seconds', round(time.time() - t0, 1))

if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'selftest':
        selftest()
    elif mode == 'exh':
        m = int(sys.argv[2]); a = int(sys.argv[3]); with_zero = not (len(sys.argv) > 4 and sys.argv[4] == 'all')
        acc = Acc(m, a); M = 20000 if m <= 9 else 8000
        for B in exh_chunks(m, 5 ** a, M, with_zero): analyse(B, a, acc)
        n = 5 ** a
        expect_n = comb(n + m - 2, m - 1) if with_zero else comb(n + m - 1, m)
        report(acc, 'ALL multisets of %d elements of Z_%d%s; by the formula there are %d' % (m, n, ' that contain 0' if with_zero else '', expect_n), t0)
        print('number gone through equals the formula:', acc.n == expect_n)
    elif mode == 'rand':
        m = int(sys.argv[2]); a = int(sys.argv[3]); count = int(sys.argv[4]); seed = int(sys.argv[5])
        acc = Acc(m, a); M = 20000 if m <= 9 else 8000
        for B in rand_chunks(m, a, count, seed, M): analyse(B, a, acc)
        report(acc, 'tree-shaped, laid out and uniformly random multisets of %d elements of Z_%d (seed %d)' % (m, 5 ** a, seed), t0)
