# cb_n22c.py SEED SECONDS [FAMILIES] -- Lemma N22c of O23 on multisets D of twenty-two elements by themselves.
# Moduli prime to 3.  Every clause is taken from the text's statement and proof of Lemma N22c.
import sys, os, random, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from cb_lib import *

SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
FAMS = sys.argv[3].split(',') if len(sys.argv) > 3 else None
rng = random.Random(SEED)
M = 22
big = defaultdict(int)       # largest values met
bigwho = {}
kinds = defaultdict(int)
tight = {}                   # (structure) -> (met, bound) with the largest quotient


def note(key, val, who=None):
    if val > big[key]:
        big[key] = val
        bigwho[key] = who


def test_D(D, n, fam):
    f = factorint(n)
    assert n % 3 and len(D) == M
    C = Count(D, n)
    B = C.B
    divs = divisors(n)
    F0 = C.bad(1)
    N = C.zeros.copy()
    for d in divs:
        if d > 1:
            N |= C.bad(d)
    Np = N & ~F0
    live = {p: [a for a in range(1, k + 1) if is_live(B, p, a)] for p, k in f.items()}
    # N_q
    Nq = {}
    for d in divs:
        if d == 1:
            continue
        fd = factorint(d)
        if all(a in live[p] for p, a in fd.items()):
            q = max(fd)
            Nq[q] = Nq.get(q, C.zeros) | C.bad(d)
    U = C.zeros.copy()
    for q, arr in Nq.items():
        U |= arr
    assert not (Np & ~U).any(), ("N' not in the union of the N_q", D, n)
    assert all(q <= 19 for q in Nq if (Nq[q] & ~F0).any()), (D, n)
    nprime = cnt(Np)
    assert nprime <= 23504, ("LEMMA N22c FAILS", nprime, D, n)
    note('Nprime', nprime, (n, D))
    kinds['multisets'] += 1
    kinds['fam ' + fam] += 1
    kinds['modulus %d' % n] += 1
    # ---- (5)
    if 5 in f:
        k5 = f[5]
        N5out = (Nq.get(5, C.zeros)) & ~F0
        n5out = cnt(N5out)
        assert n5out <= 9932, ("(5) fails", n5out, D, n)
        note('N5 outside sum 0', n5out, (n, D))
        outs = {}
        for k in range(1, k5 + 1):
            gs = sizes_of(level_groups(B, 5, k))
            tot, out = pure_exact(gs, 5)
            pk = C.bad(5 ** k)
            assert cnt(pk) == tot and cnt(pk & ~F0) == out, ("Tool 1's formula", D, n, k)
            outs[k] = pk & ~F0
        lows = [k for k in live[5] if outs[k].any()]
        if len(live[5]) >= 2:
            kinds['two or more live levels of 5'] += 1
        if lows:
            i = lows[0]
            ni = cnt(outs[i])
            assert ni <= 7692, ("(5) level i", ni, D, n)
            note('5: lowest level with signings outside sum 0', ni, (n, D))
            higher = C.zeros.copy()
            for k in range(i + 1, k5 + 1):
                higher |= outs[k]
            # T(D, i)
            classes = defaultdict(list)
            for j, b in enumerate(B):
                classes[b % 5 ** i].append(j)
            T = ~F0
            for c in classes.values():
                items = tuple((j, 1) for j in c)
                Pc = C.zeros.copy()
                for k in range(0, k5 + 1):
                    Pc |= C.bad_items(items, 5 ** k)
                T = T & Pc
            sz = sorted((len(c) for c in classes.values()), reverse=True)
            assert not (higher & ~T).any(), ("higher levels of 5 not inside T(D,i)", D, n)
            tbv = tb(sz)
            nT = cnt(T)
            nh = cnt(higher)
            if min(sz) == 1:
                assert nT == 0
            assert nT <= tbv <= 2240, ("T(D,i) against tb", nT, tbv, sz, D, n)
            assert len(sz) >= 5
            if nh:
                kinds['5: signings outside sum 0 at a level above the lowest such level'] += 1
            if nT:
                kinds['5: T(D,i) not empty'] += 1
            note('5: higher levels outside sum 0', nh, (n, D, tuple(sz)))
            note('5: |T(D,i)|', nT, (n, D, tuple(sz)))
            if tbv and nT:
                q = nT / tbv
                if q > tight.get('T', (0,))[0]:
                    tight['T'] = (round(q, 3), nT, tbv, tuple(sz), n, D)
    # ---- (7)
    if 7 in f:
        k7 = f[7]
        assert len(live[7]) <= 3
        note('7: live levels', len(live[7]))
        if len(live[7]) >= 2:
            kinds['two or more live levels of 7'] += 1
        nlev_out = 0
        for a in live[7]:
            X = C.zeros.copy()
            for d in divs:
                if d % 7 ** a == 0 and (d // 7 ** a) % 7 != 0 and all(p in (5, 7) for p in factorint(d)):
                    X |= C.bad(d)
            gs = sizes_of(level_groups(B, 7, a))
            anyb = tool7_anysum(gs)
            nall_ = cnt(X)
            assert nall_ <= anyb, ("Tool 2''' any sum", nall_, anyb, gs, D, n)
            Xo = X & ~F0
            nx = cnt(Xo)
            bound, kind = rule7_out22(gs)
            assert nx <= bound, ("(7) the rule of the level", nx, bound, gs, D, n)
            assert nx <= 4380, ("(7) 4380", nx, gs, D, n)
            assert bound <= 4380 or kind == 'single' and bound <= 3466 * 10, (bound, gs)
            kinds['7: live level, ' + kind] += 1
            if nx:
                kinds['7: live level with signings outside sum 0, ' + kind] += 1
                nlev_out += 1
            note('7: one level outside sum 0, ' + kind, nx, (n, D, gs))
            note('7: one level, any sum', nall_, (n, D, gs))
            if kind != 'single' and bound:
                key = '7 ' + kind
                q = nx / bound
                if q > tight.get(key, (0,))[0]:
                    tight[key] = (round(q, 3), nx, bound, gs, n, D)
            # the pure power alone
            tot, out = pure_exact(gs, 7)
            pk = C.bad(7 ** a)
            assert cnt(pk) == tot and cnt(pk & ~F0) == out, ("pure 7 formula", D, n, a)
            note('7: pure level outside sum 0', out, (n, D, gs))
            mixed = cnt(Xo & ~pk)
            note('7: one level outside sum 0, not at the pure power', mixed, (n, D, gs))
        if nlev_out >= 2:
            kinds['7: two or more levels with signings outside sum 0'] += 1
        n7 = cnt(Nq.get(7, C.zeros) & ~F0)
        assert n7 <= 13140
        note('N7 outside sum 0', n7, (n, D))
    for q, bd in ((11, 330), (13, 92), (17, 8), (19, 2)):
        if q in f:
            v = cnt(Nq.get(q, C.zeros) & ~F0) if q == 11 else cnt(Nq.get(q, C.zeros))
            assert v <= bd, ("(%d)" % q, v, D, n)
            note('N%d' % q, v, (n, D))
    return nprime


# ---------------- generators ----------------
def parts_exact(total, k, mn):
    """partitions of total into exactly k parts >= mn, non-increasing."""
    def rec(t, k, mx):
        if k == 0:
            if t == 0:
                yield ()
            return
        for x in range(min(mx, t - mn * (k - 1)), mn - 1, -1):
            if x * k < t:
                break
            for r in rec(t - x, k - 1, x):
                yield (x,) + r
    return list(rec(total, k, total))


def rand_shape(nel, p):
    """sizes of the occupied subclasses of a set of nel elements at one level of p."""
    st = rng.random()
    if nel >= 2 * p and st < 0.35:
        ps = parts_exact(nel, p, 2)
        ev = [x for x in ps if all(y % 2 == 0 for y in x)]
        return list(rng.choice(ev if ev and rng.random() < 0.6 else ps))
    if nel >= p and st < 0.6:
        s = [1] * p
        rest = nel - p
        kk = rng.choice([1, 1, 2, 3])
        for _ in range(rest):
            s[rng.randrange(kk)] += 1
        return s
    if nel >= p and st < 0.7:
        return list(rng.choice(parts_exact(nel, p, 1)))
    if st < 0.85 or nel < 2:
        return [nel]
    k = rng.randrange(2, min(p - 1, max(2, nel // 2)) + 1)
    if nel >= 2 * k:
        ps = parts_exact(nel, k, 2)
        ev = [x for x in ps if all(y % 2 == 0 for y in x)]
        return list(rng.choice(ev if ev and rng.random() < 0.7 else ps))
    return [nel]


def tree_digits(idxs, p, k, first=None):
    """residues modulo p^k for the elements idxs: dict index -> residue; `first` = sizes at level 1."""
    res = {j: 0 for j in idxs}
    def rec(ix, lev, shape):
        ix = list(ix)
        rng.shuffle(ix)
        digs = rng.sample(range(p), len(shape))
        pos = 0
        for dg, sz in zip(digs, shape):
            sub = ix[pos:pos + sz]
            pos += sz
            for j in sub:
                res[j] += dg * p ** (lev - 1)
            if lev < k:
                rec(sub, lev + 1, rand_shape(len(sub), p))
    rec(idxs, 1, first if first is not None else rand_shape(len(idxs), p))
    return res


NS7 = parts_exact(22, 7, 2)                       # one full group of 7 without a single element, all of D
NS7EVEN = [x for x in NS7 if all(y % 2 == 0 for y in x)]
P5SAME = [x for x in parts_exact(22, 5, 2) if all(y % 2 == 0 for y in x)]
P5ALL = parts_exact(22, 5, 2)


def coupled5(classes7, n5pow=5):
    """residues modulo 5 chosen class by class of 7: 'same', 'pairs', 'spread', 'random'."""
    r5 = {}
    for c in classes7:
        c = list(c)
        mode = rng.choice(['same', 'pairs', 'pairs', 'spread', 'random', 'pairs5'])
        if mode == 'same':
            v = rng.randrange(5)
            for j in c:
                r5[j] = v
        elif mode == 'pairs':
            for t in range(0, len(c), 2):
                v = rng.randrange(5)
                for j in c[t:t + 2]:
                    r5[j] = v
        elif mode == 'pairs5':
            off = rng.randrange(5)
            for t in range(0, len(c), 2):
                v = (off + t // 2) % 5
                for j in c[t:t + 2]:
                    r5[j] = v
        elif mode == 'spread':
            off = rng.randrange(5)
            for t, j in enumerate(c):
                r5[j] = (off + t) % 5
        else:
            for j in c:
                r5[j] = rng.randrange(5)
    return r5


def classes_from(res):
    d = defaultdict(list)
    for j, v in res.items():
        d[v].append(j)
    return list(d.values())


def build(n, resd):
    return [crt_build(n, {pk: resd[pk][j] for pk in resd}) for j in range(M)]


def gen(fam):
    idx = list(range(M))
    if fam == 'even7':            # Z_35: 7 one full group without single element, all sizes even; 5 coupled
        n = 35
        r7 = tree_digits(idx, 7, 1, list(rng.choice(NS7EVEN)))
        r5 = coupled5(classes_from(r7))
        return n, build(n, {7: r7, 5: r5})
    if fam == 'ns7':              # Z_35 or Z_175: any full group without a single element; 5 coupled (25: a second digit)
        n = rng.choice([35, 175])
        r7 = tree_digits(idx, 7, 1, list(rng.choice(NS7)))
        r5 = coupled5(classes_from(r7))
        if n == 175:
            r5 = {j: r5[j] + 5 * rng.choice([0, 0, 1, 2]) for j in idx}
        return n, build(n, {7: r7, n // 7: r5})
    if fam == 'margins':          # Z_35: given lists at 5 (one parity) and at 7 (no single element)
        n = 35
        s5 = list(rng.choice(P5SAME if rng.random() < 0.7 else P5ALL))
        s7 = list(rng.choice(NS7EVEN if rng.random() < 0.7 else NS7))
        r5 = tree_digits(idx, 5, 1, s5)
        r7 = tree_digits(idx, 7, 1, s7)
        return n, build(n, {5: r5, 7: r7})
    if fam == 'top':              # (6,4,4,4,4) at 5 with (4,4,4,4,2,2,2) at 7, Z_35 or Z_385 with (2^11)
        n = rng.choice([35, 385, 385])
        r5 = tree_digits(idx, 5, 1, [6, 4, 4, 4, 4])
        r7 = tree_digits(idx, 7, 1, [4, 4, 4, 4, 2, 2, 2])
        d = {5: r5, 7: r7}
        if n == 385:
            d[11] = tree_digits(idx, 11, 1, [2] * 11 if rng.random() < 0.7 else None)
        return n, build(n, d)
    if fam == 'd436':             # (4,3^6) at 7, with the author's design at 5 and variants
        n = rng.choice([35, 35, 175])
        r7 = tree_digits(idx, 7, 1, [4, 3, 3, 3, 3, 3, 3])
        cl = sorted(classes_from(r7), key=len, reverse=True)
        r5 = {}
        r0 = rng.randrange(5)
        others = [v for v in range(5) if v != r0]
        style = rng.random()
        if style < 0.6:
            for j, v in zip(cl[0], rng.sample(others, 4)):
                r5[j] = v
        else:
            for j in cl[0]:
                r5[j] = rng.choice(others)
        for c in cl[1:]:
            c = list(c)
            rng.shuffle(c)
            if rng.random() < 0.85:
                r5[c[0]] = r0
                v = rng.choice(others)
                r5[c[1]] = v
                r5[c[2]] = v
            else:
                for j in c:
                    r5[j] = rng.randrange(5)
        if n == 175:
            r5 = {j: r5[j] + 5 * rng.choice([0, 0, 0, 1]) for j in idx}
        return n, build(n, {7: r7, n // 7: r5})
    if fam == 'lev7':             # two or three levels of 7 (49, 343) with 5
        n = rng.choice([245, 245, 1715, 1225])
        k7 = factorint(n)[7]
        st = rng.random()
        if st < 0.4:              # all in one class modulo 7; the second level a full group, or groups
            r7 = tree_digits(idx, 7, k7, [22])
        elif st < 0.7:            # few classes modulo 7, one of at least 14
            a = rng.choice([14, 15, 16, 17, 18, 20])
            rest = 22 - a
            sh = [a] + (list(rng.choice(parts_exact(rest, rng.choice([1, 2]), 1))) if rest >= 2 else [rest])
            r7 = tree_digits(idx, 7, k7, sh)
        else:
            r7 = tree_digits(idx, 7, k7, None)
        k5 = factorint(n)[5]
        if rng.random() < 0.6:
            r5 = coupled5(classes_from(r7))
            if k5 == 2:
                r5 = {j: r5[j] + 5 * rng.choice([0, 0, 1, 2]) for j in idx}
        else:
            r5 = tree_digits(idx, 5, k5, None)
        return n, build(n, {7 ** k7: r7, 5 ** k5: r5})
    if fam == 'lev5':             # two or three levels of 5 (25, 125), with 7
        n = rng.choice([175, 175, 875, 25, 125])
        k5 = factorint(n)[5]
        st = rng.random()
        if st < 0.5:
            first = list(rng.choice([(14, 2, 2, 2, 2), (12, 4, 2, 2, 2), (10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2),
                                     (8, 6, 4, 2, 2), (6, 4, 4, 4, 4), (6, 6, 6, 2, 2), (8, 5, 5, 2, 2), (11, 5, 2, 2, 2),
                                     (9, 7, 2, 2, 2), (7, 7, 4, 2, 2), (22,), (20, 2), (18, 2, 2), (12, 10), (16, 6), (10, 10, 2),
                                     (14, 8), (12, 6, 4), (7, 5, 5, 3, 2), (12, 5, 5)]))
        elif st < 0.75:
            first = list(rng.choice(P5ALL))
        else:
            first = None
        r5 = tree_digits(idx, 5, k5, first)
        d = {5 ** k5: r5}
        if n % 7 == 0:
            d[7] = tree_digits(idx, 7, 1, None)
        return n, build(n, d)
    if fam == 'q11':              # 11, 13 in the modulus
        n = rng.choice([385, 55, 77, 5005, 715])
        d = {}
        for p in factorint(n):
            if p == 11:
                sh = rng.choice([[12] + [1] * 10, [2] * 11, None, [11, 2] + [1] * 9, [10, 3] + [1] * 9, [3] + [2] * 9 + [1]])
                if sh is not None and sum(sh) != 22:
                    sh = None
                d[11] = tree_digits(idx, 11, 1, sh)
            elif p == 13:
                d[13] = tree_digits(idx, 13, 1, rng.choice([[10] + [1] * 12, None]))
            else:
                d[p] = tree_digits(idx, p, 1, None)
        return n, build(n, d)
    if fam == 'tree':
        n = rng.choice([35, 175, 245, 1225, 875, 1715, 385])
        d = {}
        for p, k in factorint(n).items():
            d[p ** k] = tree_digits(idx, p, k, None)
        return n, build(n, d)
    raise ValueError(fam)


ALL = ['even7', 'ns7', 'margins', 'top', 'd436', 'lev7', 'lev5', 'q11', 'tree']
fams = FAMS or ALL
t0 = time.time()
while time.time() - t0 < SECONDS:
    fam = rng.choice(fams)
    n, D = gen(fam)
    test_D(D, n, fam)
print("seed", SEED, "seconds", round(time.time() - t0), "families", fams)
print("numbers by kind:", dict(sorted(kinds.items())))
print("largest values met:")
for k in sorted(big):
    print("  ", k, ":", big[k], " at ", bigwho.get(k))
print("closest to the rule (quotient, met, bound, structure, modulus, multiset):")
for k in sorted(tight):
    print("  ", k, ":", tight[k])
print("ASSERTED in every multiset D of twenty-two elements: N' inside the union of the N_q, q <= 19; |N'| <= 23504; "
      "(5): |N_5 outside sum 0| <= 9932; every level of 5 equals Tool 1's formula (all signings and those outside sum 0); "
      "the lowest live level i with signings outside sum 0 has <= 7692; the signings outside sum 0 bad at higher powers of 5 "
      "lie in T(D,i); |T(D,i)| <= tb(classes) <= 2240; T empty if a class has one element; at least five classes; "
      "(7): at most three live levels; each live level: any sum <= the product of the factors of its groups (Tool 2''' with (N7)); "
      "outside sum 0 <= the rule of the proof for its structure (tight form, actual classes outside G) and <= 4380; "
      "pure powers of 7 equal the formula; |N_7 outside sum 0| <= 13140; N_11 outside sum 0 <= 330, N_13 <= 92, N_17 <= 8, N_19 <= 2")
