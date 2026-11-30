# Lemma K6 and Lemma 666 against exact counts (ref18core: all 64 signings of six elements, every divisor).
# mode "exh27": all multisets of six elements of Z_27 that contain 0 (a translate changes no count): Lemma K6 asserted
#               clause by clause; then Lemma 666 on ALL triples of the profiles met (by inclusion and exclusion over
#               sets of divisors, which is exact).
# mode "tree81": all 3-adic tree shapes of six elements of Z_81 (the counts at powers of 3 depend on the shape only),
#               Lemma K6 and then Lemma 666 on all triples of profiles.
# mode "rand SEED SECONDS": built and random multisets on moduli with 5 and 7: Lemma K6; Lemma 666 on triples.
import sys, time, itertools
import numpy as np
from ref18core import divisors, bad_at, sums_on, v_p

S6 = sums_on(6, list(range(6)))


def split_of(K, n):
    a = v_p(n, 3)
    for j in range(1, a + 1):
        cl = {}
        for b in K:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return j, tuple(sorted(cl.values(), reverse=True))
    return None, (6,)


def profile(K, n):
    return {d: bad_at(K, d) for d in divisors(n)}


def check_k6(K, n, prof):
    j, sp = split_of(K, n)
    bad = np.zeros(64, dtype=bool)
    for d, t in prof.items():
        bad |= t
    O = bad & (S6 != 0)
    Zge = np.zeros(64, dtype=bool)
    for d, t in prof.items():
        v = v_p(d, 3)
        if j is not None and v >= j:
            Zge |= t & (S6 == 0)
        # every signing of O is bad only at d with v_3(d) >= j
        if (t & O).any():
            assert j is not None and v >= j, (K, n, d)
            if sp == (3, 3):
                assert v > j, (K, n, d)
            if sp in ((4, 1, 1), (2, 2, 2)):
                assert v == j, (K, n, d)
    o, z = int(O.sum()), int(Zge.sum())
    assert o <= 2, (K, n)
    if sp == (6,):
        assert o == 0
    elif sp in ((5, 1), (3, 2, 1)):
        assert o == 0 and z == 0, (K, n)
    elif sp == (4, 2):
        assert o == 0 and z <= 12, (K, n)
    elif sp == (3, 3):
        assert z <= 2, (K, n)
    elif sp == (4, 1, 1):
        assert z == 0, (K, n)
    elif sp == (2, 2, 2):
        assert z <= 8, (K, n)
    else:
        raise AssertionError(('unknown split', sp))
    if o:
        assert z <= 8
    return j, sp, o, z


def subset_vectors(prof, ds):
    """a[D] = number of signings bad at every d of D, z[D] = those of sum 0; D over the nonempty subsets of ds."""
    a, z = [], []
    for r in range(1, len(ds) + 1):
        for D in itertools.combinations(ds, r):
            t = np.ones(64, dtype=bool)
            for d in D:
                t &= prof[d]
            a.append(int(t.sum()))
            z.append(int((t & (S6 == 0)).sum()))
    return tuple(a), tuple(z)


def signs_vec(ds):
    return np.array([(-1) ** (r + 1) for r in range(1, len(ds) + 1) for D in itertools.combinations(ds, r)], dtype=np.int64)


def all_triples(vecs, ds, label):
    """largest number of triples (bad at one common d, not all three of sum 0) over all triples of profiles."""
    sg = signs_vec(ds)
    A = np.array([v[0] for v in vecs], dtype=np.int64)
    Z = np.array([v[1] for v in vecs], dtype=np.int64)
    best = 0
    cnt = 0
    for i in range(len(vecs)):
        # T[j,k] = sum_D sg[D] (A[i,D] A[j,D] A[k,D] - Z[i,D] Z[j,D] Z[k,D])
        T = np.einsum('d,jd,kd->jk', sg * A[i], A, A) - np.einsum('d,jd,kd->jk', sg * Z[i], Z, Z)
        cnt += T.size
        best = max(best, int(T.max()))
        assert T.max() <= 1248, (label, i)
        assert T.min() >= 0
    print(label, ': profiles', len(vecs), 'ordered triples', cnt, 'largest number of triples', best, flush=True)
    return best


def direct_triples(Ks, n):
    """the same number for one triple, straight: union over d of the products, as a 64x64x64 array."""
    profs = [profile(K, n) for K in Ks]
    U = np.zeros((64, 64, 64), dtype=bool)
    for d in divisors(n):
        U |= profs[0][d][:, None, None] & profs[1][d][None, :, None] & profs[2][d][None, None, :]
    z = (S6 == 0)
    U &= ~(z[:, None, None] & z[None, :, None] & z[None, None, :])
    return int(U.sum())


def trees(k, depth):
    """all 3-adic shapes of k elements with `depth` levels left: an integer k (k equal elements) or
    ('split', children), the children being the shapes of the occupied classes at the next level (one child: no split
    at this level).  Shapes that differ only in the order of children are listed more than once; that changes nothing."""
    if depth == 0 or k == 1:
        return [k]
    out = []
    for a in range(k, 0, -1):
        for b in range(min(a, k - a), -1, -1):
            c = k - a - b
            if c > b or c < 0:
                continue
            parts = [p for p in (a, b, c) if p > 0]
            for ch in itertools.product(*[trees(p, depth - 1) for p in parts]):
                out.append(('split', tuple(ch)))
    return out


def realise(shape, base=0, step=1):
    """elements for a shape; digits in base 3 from the lowest."""
    if isinstance(shape, int):
        return [base] * shape
    out = []
    for digit, ch in enumerate(shape[1]):
        out += realise(ch, base + digit * step, step * 3)
    return out


mode = sys.argv[1]
if mode == 'exh27':
    n = 27
    ds = divisors(n)
    vecs = set()
    stat = {}
    cnt = 0
    for rest in itertools.combinations_with_replacement(range(27), 5):
        K = [0] + list(rest)
        prof = profile(K, n)
        j, sp, o, z = check_k6(K, n, prof)
        cnt += 1
        key = sp
        st = stat.setdefault(key, [0, 0, 0])
        st[0] += 1
        st[1] = max(st[1], o)
        st[2] = max(st[2], z)
        vecs.add(subset_vectors(prof, ds) + (j, sp))
    print('Z_27, all multisets of six containing 0:', cnt, '; Lemma K6 asserted on each; by 3-split: count, largest |O|, largest |Z>=|')
    for k in sorted(stat):
        print('  ', k, stat[k])
    all_triples(sorted(vecs), ds, 'Lemma 666 on Z_27')
elif mode == 'tree81':
    n = 81
    ds = divisors(n)
    shapes = trees(6, 4)
    vecs = set()
    stat = {}
    for sh in shapes:
        K = realise(sh)
        assert len(K) == 6 and all(0 <= x < 81 for x in K)
        prof = profile(K, n)
        j, sp, o, z = check_k6(K, n, prof)
        st = stat.setdefault(sp, [0, 0, 0])
        st[0] += 1
        st[1] = max(st[1], o)
        st[2] = max(st[2], z)
        vecs.add(subset_vectors(prof, ds) + (j, sp))
    print('Z_81: tree shapes of six elements:', len(shapes), '; Lemma K6 asserted on each; by 3-split: count, largest |O|, largest |Z>=|')
    for k in sorted(stat):
        print('  ', k, stat[k])
    vl = sorted(vecs)
    best = all_triples(vl, ds, 'Lemma 666 on Z_81 (tree shapes)')
    # which triples reach the largest value: their split levels and 3-splits
    sg = signs_vec(ds)
    A = np.array([v[0] for v in vl], dtype=np.int64)
    Z = np.array([v[1] for v in vl], dtype=np.int64)
    kinds = set()
    for i in range(len(vl)):
        T = np.einsum('d,jd,kd->jk', sg * A[i], A, A) - np.einsum('d,jd,kd->jk', sg * Z[i], Z, Z)
        for jj, kk in zip(*np.nonzero(T == best)):
            kinds.add(tuple(sorted([(vl[i][2], vl[i][3]), (vl[jj][2], vl[jj][3]), (vl[kk][2], vl[kk][3])])))
    print('triples with', best, ': (split level, 3-split) of the three classes:')
    for k in sorted(kinds):
        print('  ', k)
else:
    seed, secs = int(sys.argv[2]), float(sys.argv[3])
    rng = np.random.default_rng(seed)
    t0 = time.time()
    nk = 0
    nt = 0
    best = {}
    stat = {}
    while time.time() - t0 < secs:
        n = int(rng.choice([45, 135, 189, 315, 405, 567, 945, 675, 2835]))
        a = v_p(n, 3)
        m = n // 3 ** a

        def build():
            kind = rng.integers(0, 6)
            j = int(rng.integers(1, a + 1))
            base = int(rng.integers(0, 3 ** (j - 1))) if j > 1 else 0
            if kind == 0:
                digs = [0, 0, 1, 1, 2, 2]
            elif kind == 1:
                digs = [0, 0, 0, 0, 1, 2]
            elif kind == 2:
                digs = [0, 0, 0, 1, 1, 1]
            elif kind == 3:
                digs = [0, 0, 0, 0, 1, 1]
            else:
                digs = [int(x) for x in rng.integers(0, 3, size=6)]
            hi = {}
            K = []
            for dg in digs:
                r3 = base + dg * 3 ** (j - 1)
                if j < a:
                    # elements with the same digit mostly agree above
                    if dg not in hi or rng.random() < 0.25:
                        hi[dg] = int(rng.integers(0, 3 ** (a - j)))
                    r3 += hi[dg] * 3 ** j
                K.append(r3)
            if kind == 5 and j < a:
                # two cosets of three: 3-split (3,3) at level j, each class split (1,1,1) at a level j2 > j
                K = []
                for dg in (0, 1):
                    j2 = int(rng.integers(j + 1, a + 1))
                    for t in range(3):
                        K.append(base + dg * 3 ** (j - 1) + t * 3 ** (j2 - 1))
            # residue modulo the part prime to 3: few values, so that structures occur
            pool = [int(x) for x in rng.integers(0, m, size=int(rng.integers(1, 4)))]
            out = []
            for r3 in K:
                rm = pool[int(rng.integers(0, len(pool)))] if rng.random() < 0.8 else int(rng.integers(0, m))
                x = next(x for x in range(r3, n, 3 ** a) if x % m == rm)
                out.append(x)
            return out

        Ks = [build() for _ in range(3)]
        for K in Ks:
            j, sp, o, z = check_k6(K, n, profile(K, n))
            nk += 1
            st = stat.setdefault(sp, [0, 0, 0])
            st[0] += 1
            st[1] = max(st[1], o)
            st[2] = max(st[2], z)
        c = direct_triples(Ks, n)
        nt += 1
        assert c <= 1248, (Ks, n, c)
        best[n] = max(best.get(n, 0), c)
    print('built and random, seed', seed, ': multisets of six with Lemma K6 asserted:', nk, '; triples with Lemma 666 asserted:', nt)
    print('  by 3-split: count, largest |O|, largest |Z>=|:', {k: stat[k] for k in sorted(stat)})
    print('  largest number of triples by modulus:', {k: best[k] for k in sorted(best)})
print('no assertion failed')
