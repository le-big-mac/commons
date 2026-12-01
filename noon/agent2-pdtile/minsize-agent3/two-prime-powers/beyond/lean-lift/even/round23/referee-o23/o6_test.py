# Copy O6-COUNTS of the referee (second look): Proposition O6 of N22 as revised, held against exact counts of twenty-two
# elements, every multiset counted by BOTH counters of the first look (cb_lib.Count and ca_count.Counter), the sets of
# bad signings compared divisor by divisor.  Written from the STATEMENTS of Lemma A22, Proposition O6 and Lemma N22 (d)
# in n22/result.as-at-second-look.md; the N22 author's programs were not read.
#   usage: o6_test.py MODE SEED SECONDS      MODE a: moduli prime to 15 (the proposition itself)
#                                            MODE b: moduli with 5 (the consequences (iii): 7692 + |A(B)|, 8206, 8204, 8174)
import sys, random, time
from collections import Counter as Ctr
import numpy as np
from cb_lib import Count
import ca_count

MODE = sys.argv[1]; SEED = int(sys.argv[2]); SECS = float(sys.argv[3])
rnd = random.Random(SEED)
t0 = time.time()
M = 22
FIVE = {(4, 4, 4, 4, 2, 2, 2): 512, (6, 4, 4, 2, 2, 2, 2): 480, (6, 6, 2, 2, 2, 2, 2): 450, (8, 4, 2, 2, 2, 2, 2): 448,
        (10, 2, 2, 2, 2, 2, 2): 420}
FIVEL = list(FIVE)
HEAVY = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2),
         (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)]


def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def parts_exact(total, k):
    res = []

    def rec(rem, kk, mx, cur):
        if kk == 0:
            if rem == 0:
                res.append(tuple(cur))
            return
        for s in range(min(mx, rem - (kk - 1)), 0, -1):
            if s * kk < rem:
                break
            rec(rem - s, kk - 1, s, cur + [s])
    rec(total, k, total, [])
    return res


PARTS = {p: parts_exact(M, p) for p in (5, 7, 11, 13, 17, 19)}


# ---------- structure of a multiset, read from the multiset itself ----------
def groups(B, p, a):
    g = {}
    for j, b in enumerate(B):
        g.setdefault(b % p ** (a - 1), {}).setdefault(b % p ** a, []).append(j)
    return g


def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p; v += 1
    return v


def live(B, p, a):
    return any(len(s) == p for s in groups(B, p, a).values())


def first_live(B, n, p):
    for a in range(1, vp(n, p) + 1):
        if live(B, p, a):
            return a
    return None


def one_full_group(B, n, p):
    """(level, sizes, classes) if B lies in one class modulo p^(a-1) and has exactly p classes modulo p^a."""
    for a in range(1, vp(n, p) + 1):
        g = groups(B, p, a)
        if len(g) > 1:
            return None
        cl = list(list(g.values())[0].values())
        if len(cl) == 1:
            continue
        if len(cl) == p:
            cl.sort(key=len, reverse=True)
            return a, tuple(len(c) for c in cl), cl
        return None
    return None


def is_alpha(B, n):
    a = first_live(B, n, 11)
    if a is None:
        return False
    g = list(groups(B, 11, a).values())
    if len(g) == 1 and len(g[0]) == 11 and all(len(c) == 2 for c in g[0].values()):
        return True
    if len(g) == 2 and all(len(s) == 11 and all(len(c) == 1 for c in s.values()) for s in g):
        return True
    return False


def beta_sets(B, n):
    """None, or (the twelve, the ten) if the level of 13 is one full group (10,1^12) and B is one full group (12,1^10)
    at a level of 11 whose class of twelve is the set of the single elements of 13."""
    o13 = one_full_group(B, n, 13)
    o11 = one_full_group(B, n, 11)
    if o13 is None or o11 is None:
        return None
    if o13[1] != (10,) + (1,) * 12 or o11[1] != (12,) + (1,) * 10:
        return None
    singles13 = set(c[0] for c in o13[2] if len(c) == 1)
    twelve = set(o11[2][0])
    if singles13 != twelve:
        return None
    return twelve, set(range(M)) - twelve


# ---------- building a multiset from residue columns ----------
def build(n, cols):
    B = [0] * M
    for q, col in cols.items():
        e = (n // q) * pow(n // q, -1, q) % n
        for j in range(M):
            B[j] = (B[j] + e * (col[j] % q)) % n
    return B


def assign(parts, order):
    cls = [None] * M; pos = 0
    for ci, s in enumerate(parts):
        for _ in range(s):
            cls[order[pos]] = ci; pos += 1
    return cls


def column(p, v, cls, level=1, deep=None):
    k = max(cls) + 1
    res = rnd.sample(range(p), k)
    if v == 1:
        return [res[c] for c in cls]
    if level == 1:
        d1 = deep if deep is not None else [0] * M
        return [res[cls[j]] + p * d1[j] for j in range(M)]
    r0 = rnd.randrange(p)
    return [r0 + p * res[cls[j]] for j in range(M)]


def deep_digits(p, cls, kind, special=None):
    """second digits (level 2) for a column whose first digits are the classes cls."""
    d = [0] * M
    if kind == 'flat':
        return d
    if kind == 'rand':
        pool = [rnd.randrange(p) for _ in range(rnd.choice([2, 3, 4]))]
        return [rnd.choice(pool) for _ in range(M)]
    if kind == 'full':     # special = (indices, parts): these indices become one full group at level 2 with these sizes
        idx, parts = special
        idx = list(idx); rnd.shuffle(idx)
        digs = rnd.sample(range(p), p); pos = 0
        for ci, s in enumerate(parts):
            for _ in range(s):
                d[idx[pos]] = digs[ci]; pos += 1
        return d
    raise ValueError(kind)


def order_from(clsref, how):
    """an order of the 22 elements: by the classes of a reference column (largest class first), reversed, at random;
    'trans': one class K first, then the other elements as transversals of the other classes; 'krand': K first, the others
    at random."""
    if how == 'rand' or clsref is None:
        o = list(range(M)); rnd.shuffle(o); return o
    size = Ctr(clsref)
    if how in ('trans', 'krand'):
        cl = sorted(size, key=lambda c: (-size[c], rnd.random()))
        K = cl[0] if rnd.random() < 0.7 else rnd.choice(cl)
        first = [j for j in range(M) if clsref[j] == K]; rnd.shuffle(first)
        rest = [j for j in range(M) if clsref[j] != K]; rnd.shuffle(rest)
        if how == 'trans':
            rank = {}; seen = Ctr()
            for j in rest:
                rank[j] = seen[clsref[j]]; seen[clsref[j]] += 1
            rest.sort(key=lambda j: (rank[j], clsref[j]))
        return first + rest
    o = sorted(range(M), key=lambda j: (-size[clsref[j]], clsref[j], rnd.random()))
    if how == 'rev':
        o.reverse()
    if how == 'swap':
        for _ in range(rnd.choice([1, 1, 2, 3])):
            a, b = rnd.sample(range(M), 2)
            o[a], o[b] = o[b], o[a]
    return o


def gen_prime(q, v, clsref, tag):
    """a column for q in {11, 13, 17, 19}; returns (column, class list at level 1, label)."""
    how = rnd.choice(['by', 'by', 'rev', 'rand', 'swap', 'trans', 'trans', 'krand', 'krand'])
    order = order_from(clsref, how)
    r = rnd.random()
    if q == 11 and v == 2 and rnd.random() < 0.25:
        # level 1 of 11 not live; one class modulo 11 is a full group at level 2 with single elements, the others lie outside it
        g = rnd.randrange(11, M)
        rest = M - g
        sizes1 = [g] + ([rest] if rnd.random() < 0.6 or rest < 2 else [rest // 2, rest - rest // 2])
        cls = assign(sizes1, order)
        G = [j for j in order if cls[j] == 0]
        pp = list(rnd.choice(parts_exact(g, 11)))
        if rnd.random() < 0.7:
            pp.sort()
        d = [rnd.randrange(3) for _ in range(M)]
        digs = rnd.sample(range(11), 11); pos = 0
        for ci, sz in enumerate(pp):
            for _ in range(sz):
                d[G[pos]] = digs[ci]; pos += 1
        return column(q, v, cls, 1, d), cls, '11:a full group at level 2 with elements outside it,' + how
    if q == 11 and r < 0.22:
        cls = assign((2,) * 11, order)
        if v == 2 and rnd.random() < 0.5:
            return column(q, v, cls, level=2), cls, '11:(2^11) at level 2,' + how
        deep = deep_digits(q, cls, rnd.choice(['flat', 'rand'])) if v == 2 else None
        return column(q, v, cls, 1, deep), cls, '11:(2^11),' + how
    if q == 11 and v == 2 and r < 0.40:
        cls = assign((11, 11), order)
        d = [0] * M
        for c in (0, 1):
            idx = [j for j in range(M) if cls[j] == c]
            digs = rnd.sample(range(11), 11)
            if rnd.random() < 0.15:          # spoil one of the two groups: two elements in one subclass
                digs[1] = digs[0]
            for t, j in enumerate(idx):
                d[j] = digs[t]
        return column(q, v, cls, 1, d), cls, '11:two groups (1^11),' + how
    if r < 0.92:
        parts = rnd.choice(PARTS[q])
        if rnd.random() < 0.5:
            need = {11: 7, 13: 10}.get(q, 0)
            parts = rnd.choice([t for t in PARTS[q] if sum(1 for s in t if s == 1) >= need])
        parts = list(parts)
        if rnd.random() < 0.7:
            parts.sort()                      # single elements first in the order (inside the reference's largest class)
        cls = assign(parts, order)
        deep = None
        if v == 2:
            kind = rnd.choice(['flat', 'rand', 'full'])
            big = [j for j in range(M) if cls[j] == max(range(len(parts)), key=lambda c: parts[c])]
            if kind == 'full' and len(big) >= q:
                pp = rnd.choice(parts_exact(len(big), q))
                deep = deep_digits(q, cls, 'full', (big, pp))
            else:
                deep = deep_digits(q, cls, 'rand' if kind == 'rand' else 'flat')
        return column(q, v, cls, 1, deep), cls, '%d:full group with single elements,%s' % (q, how)
    k = rnd.randrange(2, q)
    cls = [rnd.randrange(k) for _ in range(M)]
    cls = [sorted(set(cls)).index(c) for c in cls]
    deep = deep_digits(q, cls, 'rand') if v == 2 else None
    return column(q, v, cls, 1, deep), cls, '%d:not full' % q


def gen_seven(v, clsref, pfive):
    if rnd.random() < pfive:
        L = rnd.choice(FIVEL)
        if MODE == 'f' and rnd.random() < 0.5:
            L = rnd.choice([(8, 4, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2)])
    else:
        L = rnd.choice(PARTS[7])
        if MODE == 'p' and rnd.random() < 0.6:
            L = rnd.choice([t for t in PARTS[7] if t[0] >= 10])
    order = order_from(clsref, rnd.choice(['rand', 'by', 'rev', 'swap', 'trans', 'krand']))
    parts = list(L)
    if rnd.random() < 0.5:
        rnd.shuffle(parts)
    cls = assign(parts, order)
    if v == 1:
        return column(7, 1, cls), cls
    r = rnd.random()
    if r < 0.3:
        return column(7, 2, cls, level=2), cls
    if r < 0.5:
        return column(7, 2, cls, 1, deep_digits(7, cls, 'flat')), cls
    if r < 0.7:
        return column(7, 2, cls, 1, deep_digits(7, cls, 'rand')), cls
    bigc = max(range(len(parts)), key=lambda c: parts[c])
    big = [j for j in range(M) if cls[j] == bigc]
    if len(big) >= 7:
        pp = rnd.choice(parts_exact(len(big), 7))
        return column(7, 2, cls, 1, deep_digits(7, cls, 'full', (big, pp))), cls
    return column(7, 2, cls, 1, deep_digits(7, cls, 'rand')), cls


MODS_A = [77, 77, 847, 539, 1001, 1001, 91, 119, 133, 1309, 1463, 7007, 11011, 17017, 323323, 2431 * 7]
MODS_F = [77] * 5 + [847] * 4 + [1001] * 3 + [91] * 2 + [539, 7007, 11011]
MODS_B = [35, 385, 385, 5005, 5005, 4235, 2695, 1925, 85085, 455, 245, 175]


def gen(mode):
    n = rnd.choice(MODS_F if mode in ('f', 'p') else (MODS_A if mode == 'a' else MODS_B))
    f = factor(n)
    cols = {}; labels = []
    ref = None
    if 5 in f:
        r = rnd.random()
        L = (6, 4, 4, 4, 4) if r < 0.8 else (rnd.choice(HEAVY) if r < 0.93 else rnd.choice(PARTS[5]))
        parts = list(L); rnd.shuffle(parts)
        order = list(range(M)); rnd.shuffle(order)
        cls5 = assign(parts, order)
        v = f[5]
        if v == 1:
            cols[5] = column(5, 1, cls5)
        elif rnd.random() < 0.4:
            cols[25] = column(5, 2, cls5, level=2)
        else:
            cols[25] = column(5, 2, cls5, 1, deep_digits(5, cls5, rnd.choice(['flat', 'rand', 'rand'])))
        ref = cls5 if rnd.random() < 0.5 else None
    col7, cls7 = gen_seven(f[7], ref, 1.0 if mode == 'f' else (0.0 if mode == 'p' else (0.88 if mode == 'a' else 0.8)))
    cols[7 ** f[7]] = col7
    ref7 = cls7
    cls11 = None
    special = rnd.random()
    if 11 in f and 13 in f and special < 0.3:
        # the design of (beta), and near it
        order = order_from(ref7, rnd.choice(['by', 'rev', 'rand', 'swap', 'trans', 'krand']))
        cls11 = assign([12] + [1] * 10, order)
        o13 = list(order)
        lab = 'design (beta)'
        r = rnd.random()
        p13 = [1] * 12 + [10]
        if r < 0.25:
            a, b = rnd.randrange(12), rnd.randrange(12, M)
            o13[a], o13[b] = o13[b], o13[a]; lab = 'design near (beta): one element exchanged'
        elif r < 0.4:
            p13 = sorted(rnd.choice([t for t in PARTS[13] if t != (10,) + (1,) * 12])); lab = 'design near (beta): another list at 13'
        elif r < 0.5:
            cls11 = assign(sorted(rnd.choice([t for t in PARTS[11] if t[0] >= 9]), reverse=True), order)
            lab = 'design near (beta): another list at 11'
        cls13 = assign(p13, o13)
        v11 = f[11]
        cols[11 ** v11] = column(11, v11, cls11, 1, deep_digits(11, cls11, rnd.choice(['flat', 'rand'])) if v11 == 2 else None)
        cols[13] = column(13, 1, cls13)
        labels.append(lab)
        done = {11, 13}
    else:
        done = set()
    for q in (11, 13, 17, 19):
        if q in f and q not in done:
            refq = ref7 if (q == 11 or cls11 is None or rnd.random() < 0.6) else cls11
            col, cls, lab = gen_prime(q, f[q], refq, '')
            cols[q ** f[q]] = col
            if q == 11:
                cls11 = cls
            labels.append(lab)
    return n, build(n, cols), labels


# ---------- the test ----------
stats = Ctr(); bylist = Ctr(); valsA = {}; valsN = Ctr(); eq_cases = Ctr(); maxother = 0
ncmp = 0; nm = 0
maxq = {q: 0 for q in (7, 11, 13, 17, 19)}
fails = []


def check(n, B, labels):
    global ncmp, nm, maxother
    C = Count(B, n); K = ca_count.Counter(B, n)
    size = C.size
    F0 = C.bad_items(C.all_items, 1)
    assert np.array_equal(F0, K.sums() == 0), 'the two counters differ on sum 0'
    n3 = n
    while n3 % 3 == 0:
        n3 //= 3
    N = np.zeros(size, dtype=bool); A = np.zeros(size, dtype=bool)
    Aq = {q: np.zeros(size, dtype=bool) for q in (7, 11, 13, 17, 19)}
    P5 = np.zeros(size, dtype=bool)
    for d in divisors(n3):
        if d == 1:
            continue
        b = C.bad(d)
        assert np.array_equal(np.flatnonzero(b), K.badidx(d)), ('the two counters differ', n, B, d)
        ncmp += 1
        N |= b
        fd = factor(d)
        if 5 in fd:
            if len(fd) == 1:
                P5 |= b
            continue
        A |= b
        if all(live(B, r, k) for r, k in fd.items()):
            Aq[max(fd)] |= b
    N &= ~F0; A &= ~F0; P5 &= ~F0
    for q in Aq:
        Aq[q] &= ~F0
    un = np.zeros(size, dtype=bool)
    for q in Aq:
        un |= Aq[q]
    assert np.array_equal(un, A), ('A(B) is not the union of the A_q(B)', n, B)
    cA = 2 * int(A.sum())
    assert cA <= 514, ('Lemma A22: more than 514', n, B, cA)
    o7 = one_full_group(B, n, 7)
    five = o7 is not None and o7[1] in FIVE
    al = is_alpha(B, n); be = beta_sets(B, n)
    assert not (al and be is not None), ('(alpha) and (beta) together', n, B)
    key = None
    if five:
        l, L, cl7 = o7
        assert first_live(B, n, 7) == l
        num = FIVE[L]
        A7 = C.bad(7 ** l) & ~F0
        assert 2 * int(A7.sum()) == num, ('A_7 is not the number of its list', n, B, L, 2 * int(A7.sum()))
        assert np.array_equal(A7, Aq[7]), ('A_7(B) is not the set bad at 7^l outside sum 0', n, B)
        assert not Aq[17].any(), ('A_17 not empty', n, B)
        assert not Aq[19].any(), ('A_19 not empty', n, B)
        i11 = np.flatnonzero(Aq[11])
        if al:
            assert i11.tolist() == [0], ('(alpha): A_11 is not the two signings with equal signs', n, B, i11[:5])
        else:
            assert i11.size == 0, ('A_11 not empty without the two structures of (alpha)', n, B, 2 * int(i11.size))
        i13 = np.flatnonzero(Aq[13])
        if be is not None:
            twelve, ten = be
            minus = ten if 0 in twelve else twelve
            idx = sum(1 << (j - 1) for j in minus)
            assert i13.tolist() == [idx], ('(beta): A_13 is not the two signings of (beta)', n, B)
        else:
            assert i13.size == 0, ('A_13 not empty without (beta)', n, B, 2 * int(i13.size))
        extra = 2 if (al or be is not None) else 0
        assert cA == num + extra, ('|A(B)| is not |A_7(B)| + 2 [(alpha) or (beta)]', n, B, cA, num, al, be is not None)
        key = (L, 'alpha' if al else ('beta' if be is not None else 'neither'))
        valsA.setdefault(key, Ctr())[cA] += 1
        bylist[L] += 1
        if extra:
            eq_cases[key] += 1
    else:
        assert cA <= 350, ('Lemma A22: more than 350 outside the five full groups', n, B, cA)
        maxother = max(maxother, cA)
        for q in Aq:
            maxq[q] = max(maxq[q], 2 * int(Aq[q].sum()))
        stats['7 not one of the five full groups'] += 1
    if n % 5 == 0:
        cN = 2 * int(N.sum())
        o5 = one_full_group(B, n, 5)
        top5 = o5 is not None and o5[1] == (6, 4, 4, 4, 4)
        if top5:
            i5 = o5[0]
            pure = C.bad(5 ** i5) & ~F0
            assert 2 * int(pure.sum()) == 7692
            assert cN == 7692 + cA, ("|N'(B)| is not 7692 + |A(B)|", n, B, cN, cA)
            assert np.array_equal(N, pure | A), ("N'(B) is not (Pure_i outside sum 0) with A(B)", n, B)
            if five:
                assert cN in (8206, 8204, 8174, 8172, 8144, 8142, 8140, 8114, 8112), (n, B, cN)
            else:
                assert cN <= 8042, (n, B, cN)
            valsN[('(6,4,4,4,4) at 5', key if five else 'another structure of 7', cN)] += 1
        else:
            assert cN <= 7998, ("more than 7998 without (6,4,4,4,4) at 5", n, B, cN)
            valsN[('another structure of 5', '', min(cN, 10 ** 9) // 1000 * 1000)] += 1
        is8206 = top5 and five and o7[1] == (4, 4, 4, 4, 2, 2, 2) and (al or be is not None)
        is8204 = top5 and five and o7[1] == (4, 4, 4, 4, 2, 2, 2) and not (al or be is not None)
        assert (cN == 8206) == is8206, ('8206 exactly if ...', n, B, cN)
        assert (cN == 8204) == is8204, ('8204 exactly if ...', n, B, cN)
        if not (is8206 or is8204):
            assert cN <= 8174, ('a value between 8174 and 8204', n, B, cN)
    nm += 1
    stats['modulus %d' % n] += 1
    for lab in labels:
        stats[lab.split(',')[0]] += 1


last = t0
while time.time() - t0 < SECS:
    n, B, labels = gen(MODE)
    try:
        check(n, B, labels)
    except AssertionError as e:
        fails.append(repr(e.args))
        print('FAILURE', e.args, flush=True)
        if len(fails) >= 5:
            break
    if time.time() - last > 40:
        last = time.time()
        print('  ... %d multisets at %.0f s' % (nm, time.time() - t0), flush=True)

print('Proposition O6 against exact counts, mode %s, seed %d, %.0f s: multisets of twenty-two elements %d; failures %d' % (
    MODE, SEED, time.time() - t0, nm, len(fails)))
print('pairs (multiset, divisor > 1) on which the two counters were compared as sets, all equal: %d' % ncmp)
print('by modulus and family:', dict(sorted(stats.items())))
print('one full group of 7 with one of the five lists, by list:', {str(k): v for k, v in sorted(bylist.items())})
print('|A(B)| met, by (list, case): ', {str(k): dict(v) for k, v in sorted(valsA.items())})
print('equality cases |A(B)| = |A_7(B)| + 2 met, by (list, case):', {str(k): v for k, v in sorted(eq_cases.items())})
print('the largest |A(B)| met outside the five full groups (Lemma A22: at most 350):', maxother)
print('the largest |A_q(B)| met outside the five full groups (Lemma A22: at most 256 or 512, 70, 22, 2, 0):', maxq)
if MODE == 'b':
    print("|N'(B)| met (structure at 5, (list at 7, case), value; for another structure of 5 the value is rounded down to thousands):",
          {str(k): v for k, v in sorted(valsN.items(), key=lambda kv: str(kv[0]))})
print('ASSERTED in every multiset: the two counters agree at every divisor > 1 prime to 3 and on sum 0; A(B) is the union of the A_q(B); '
      '|A(B)| <= 514; not (alpha) and (beta) together; for one full group of 7 with one of the five lists: |A_7(B)| = 512, 480, 450, 448, 420 '
      'and A_7(B) = the signings outside sum 0 bad at 7^l; A_17 and A_19 empty; A_11 empty unless (2^11) or two full groups (1^11) at the first '
      'live level of 11, and then the two signings with equal signs; A_13 empty unless (beta), and then the two signings of (beta); '
      '|A(B)| = |A_7(B)| + 2 exactly under (alpha) or (beta); outside the five full groups |A(B)| <= 350.'
      + (" With 5 in the modulus: for one full group (6,4,4,4,4) at 5: N'(B) = (Pure_i outside sum 0) with A(B), |N'(B)| = 7692 + |A(B)|, "
         "one of the nine values if 7 is one of the five full groups and at most 8042 if not; otherwise |N'(B)| <= 7998; 8206 and 8204 exactly "
         "for (4,4,4,4,2,2,2) at 7 with and without (alpha) or (beta); no value between 8174 and 8204." if MODE == 'b' else ''))
