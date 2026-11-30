# Referee: pairs of bad signings of a class of eight and a class of six, bad at one common divisor, not both of sum 0.
# T16's Remark P86' claims: at most 208; at most 160 if O_8 or O_6 is empty; both not empty: 128 (j6 = j8), 208 (j6 > j8), 204 (j6 < j8).
# Also Lemma S8 (by 3-split of the eight) and T14's Lemma S6 (a), (b) are checked on every multiset.
# modes:  tree K            every 3-tree of depth <= K on Z_(3^K) (all multisets up to the automorphisms of the tree)
#         brute n           every multiset containing 0 on Z_n
#         canon K m         every multiset on Z_(3^K * m) up to the automorphisms of the 3-tree (labels modulo m free)
#         rand n seconds seed   random and built multisets on Z_n
import sys, time, itertools, random
from functools import lru_cache
import numpy as np
import plib

T0 = time.time()


def table(arr, n):
    """arr N x m residues; returns divs and mask N x 2^m (bit t <-> bad at divs[t])."""
    N, m = arr.shape
    S = plib.signs(m).astype(np.float64)
    divs = plib.divisors(n)
    mask = np.zeros((N, 1 << m), dtype=np.int64)
    for t, d in enumerate(divs):
        V = plib.powvecs(d).astype(np.float64)[arr % d]  # N x m x phi  (small integers: float arithmetic is exact)
        sums = S @ V  # N x 2^m x phi
        bad = ~sums.any(axis=2)
        mask |= bad.astype(np.int64) << t
    return divs, mask


def meta(arr, n):
    """split level (0 if none) and sorted class sizes (three numbers) for each row."""
    N, m = arr.shape
    k = plib.v3(n)
    j0 = np.zeros(N, dtype=np.int64)
    sizes = np.zeros((N, 3), dtype=np.int64)
    done = np.zeros(N, dtype=bool)
    for j in range(1, k + 1):
        r = arr % (3 ** j)
        spl = (r != r[:, :1]).any(axis=1) & ~done
        if spl.any():
            dig = (arr[spl] // 3 ** (j - 1)) % 3
            cnt = np.stack([(dig == t).sum(axis=1) for t in range(3)], axis=1)
            cnt = -np.sort(-cnt, axis=1)
            sizes[spl] = cnt
            j0[spl] = j
            done |= spl
    sizes[~done, 0] = m
    return j0, sizes


class Store:
    """distinct (split level, class sizes, profile) of the multisets of m elements; profile = sorted codes over signings,
    code = 2*mask + [sum is 0]."""

    def __init__(self, m, n):
        self.m, self.n = m, n
        self.keys = {}
        self.count = 0
        S = plib.signs(m)
        self.zero = (S.sum(axis=1) == 0).astype(np.int64)

    def add(self, arr):
        divs, mask = table(arr, self.n)
        j0, sizes = meta(arr, self.n)
        code = np.sort(2 * mask + self.zero[None, :], axis=1)
        self.count += len(arr)
        for i in range(len(arr)):
            key = (int(j0[i]), tuple(int(x) for x in sizes[i]), code[i].tobytes())
            if key not in self.keys:
                self.keys[key] = arr[i].copy()

    def profiles(self):
        out = []
        for (j0, sizes, cb), ex in self.keys.items():
            code = np.frombuffer(cb, dtype=np.int64)
            vals, cnts = np.unique(code[code > 1], return_counts=True)  # bad signings only (mask != 0)
            prof = {(int(v) >> 1, int(v) & 1): int(c) for v, c in zip(vals, cnts)}
            out.append((j0, sizes, prof, ex))
        return out


S8_BOUNDS = {  # 3-split: (max |O|, max M, max |O^>|)   from T16's Lemma S8 and the proof of Remark P86'
    (8, 0, 0): (0, None, 0), (7, 1, 0): (0, None, 0), (4, 4, 0): (0, None, 0), (5, 2, 1): (0, None, 0),
    (6, 2, 0): (4, 40, 4), (5, 3, 0): (8, 6, 8), (6, 1, 1): (8, 8, 0), (4, 3, 1): (6, 0, 0),
    (4, 2, 2): (8, 24, 0), (3, 3, 2): (6, 4, 4)}

fails = []
seen = {}


def note(name, val, ex=None):
    if name not in seen or val > seen[name][0]:
        seen[name] = (val, None if ex is None else [int(x) for x in ex])


def check_eight(profs, n):
    divs = plib.divisors(n)
    for j0, sizes, prof, ex in profs:
        O = sum(c for (D, z), c in prof.items() if not z)
        note('|O_8| split %s' % (sizes,), O, ex)
        if O > 8:
            fails.append(('|O_8| > 8', list(ex), n))
        if j0 == 0:
            if O:
                fails.append(('O_8 not empty without a split', list(ex), n))
            continue
        ge = sum(1 << t for t, d in enumerate(divs) if plib.v3(d) >= j0)
        gt = sum(1 << t for t, d in enumerate(divs) if plib.v3(d) > j0)
        for (D, z), c in prof.items():
            if not z and (D & ~ge):
                fails.append(('a signing of O_8 bad at a d without 3^(j_8)', list(ex), n))
        M = sum(c for (D, z), c in prof.items() if z and (D & ge))
        Ogt = sum(c for (D, z), c in prof.items() if not z and (D & gt))
        bO, bM, bG = S8_BOUNDS[sizes]
        note('M_8 split %s' % (sizes,), M, ex)
        note('|O_8^>| split %s' % (sizes,), Ogt, ex)
        if sizes == (6, 1, 1):
            note('|O_8|+M_8 split (6,1,1)', O + M, ex)
            if O + M > 8:
                fails.append(('(6,1,1): |O|+M > 8', list(ex), n))
        else:
            if O > bO or (bM is not None and M > bM):
                fails.append(('Lemma S8 fails for split %s: |O| %d, M %d' % (sizes, O, M), list(ex), n))
        if Ogt > bG:
            fails.append(("O_8^> larger than Remark P86' says for split %s: %d" % (sizes, Ogt), list(ex), n))
        if O and 2 * M + 22 * O > 224:
            fails.append(('2M+22|O| > 224', list(ex), n))


def check_six(profs, n):
    divs = plib.divisors(n)
    for j0, sizes, prof, ex in profs:
        O = sum(c for (D, z), c in prof.items() if not z)
        note('|O_6| split %s' % (sizes,), O, ex)
        if O > 2:
            fails.append(('|O_6| > 2', list(ex), n))
        if j0 == 0:
            if O:
                fails.append(('O_6 not empty without a split', list(ex), n))
            continue
        ge = sum(1 << t for t, d in enumerate(divs) if plib.v3(d) >= j0)
        for (D, z), c in prof.items():
            if not z and (D & ~ge):
                fails.append(('a signing of O_6 bad at a d without 3^(j_6)', list(ex), n))
        Z = sum(c for (D, z), c in prof.items() if z and (D & ge))
        note('Z_>=(six) split %s' % (sizes,), Z, ex)
        if O:
            if sizes not in ((4, 1, 1), (2, 2, 2), (3, 3, 0)):
                fails.append(('O_6 not empty for split %s' % (sizes,), list(ex), n))
            if Z > 8:
                fails.append(('S6 (b): more than 8 signings of sum 0 at 3^(j_6)', list(ex), n))


def pair_counts(p8, p6, n):
    nd = len(plib.divisors(n))
    nm = 1 << nd
    inter = (np.arange(nm)[:, None] & np.arange(nm)[None, :]) != 0  # nm x nm
    A = np.zeros((len(p8), 2 * nm))
    for i, (j0, sizes, prof, ex) in enumerate(p8):
        for (D, z), c in prof.items():
            A[i, 2 * D + z] += c
    # weight of a signing (D,z) of the eight against a profile of the six
    F = np.zeros((len(p6), 2 * nm))
    for i, (j0, sizes, prof, ex) in enumerate(p6):
        non = np.zeros(nm)
        zer = np.zeros(nm)
        for (D, z), c in prof.items():
            if z:
                zer[D] += c
            else:
                non[D] += c
        wn = inter @ non  # for each D of the eight: number of non-zero-sum signings of the six sharing a divisor
        wz = inter @ zer
        F[i, 0::2] = wn + wz  # eight signing not of sum 0: every partner
        F[i, 1::2] = wn  # eight signing of sum 0: partner must not be of sum 0
    return A @ F.T


def judge(p8, p6, n, label):
    C = pair_counts(p8, p6, n)
    e8 = np.array([not any(not z for (D, z) in prof) for (_, _, prof, _) in p8])
    e6 = np.array([not any(not z for (D, z) in prof) for (_, _, prof, _) in p6])
    j8 = np.array([j for (j, _, _, _) in p8])
    j6 = np.array([j for (j, _, _, _) in p6])
    both = (~e8)[:, None] & (~e6)[None, :]
    cases = [('one of O_8, O_6 empty', ~both, 160),
             ('both not empty, j6 = j8', both & (j6[None, :] == j8[:, None]), 128),
             ('both not empty, j6 > j8', both & (j6[None, :] > j8[:, None]), 208),
             ('both not empty, j6 < j8', both & (j6[None, :] < j8[:, None]), 204)]
    print('%s: %d distinct profiles of eight, %d of six; pairs of profiles %d' % (label, len(p8), len(p6), C.size))
    import os
    plant = int(os.environ.get('PLANT', '0'))  # a planted test of the check itself: PLANT=1 lowers every bound by one
    for name, sel, bound in cases:
        bound -= plant
        if sel.any():
            vals = np.where(sel, C, -1)
            a, b = np.unravel_index(np.argmax(vals), vals.shape)
            mx = int(vals[a, b])
            print('   %-28s pairs of profiles %8d  largest number of pairs %4d (claimed <= %d)  e.g. %s with %s  splits %s lvl %d / %s lvl %d'
                  % (name, int(sel.sum()), mx, bound, [int(x) for x in p8[a][3]], [int(x) for x in p6[b][3]], p8[a][1], p8[a][0], p6[b][1], p6[b][0]))
            if mx > bound:
                fails.append(("Remark P86' case '%s': %d > %d" % (name, mx, bound), [int(x) for x in p8[a][3]], [int(x) for x in p6[b][3]], n))
            # by split of the eight (for the table of the proof)
            if name != 'one of O_8, O_6 empty':
                bysplit = {}
                for i in range(len(p8)):
                    if sel[i].any():
                        v = int(vals[i].max())
                        s = p8[i][1]
                        bysplit[s] = max(bysplit.get(s, -1), v)
                print('        by 3-split of the eight: ' + ', '.join('%s: %d' % (s, v) for s, v in sorted(bysplit.items(), reverse=True)))
        else:
            print('   %-28s none' % name)
    print('   largest over all pairs: %d' % int(C.max()))
    sys.stdout.flush()


@lru_cache(maxsize=None)
def gen(s, t, K, m):
    """canonical multisets of s elements below a node of depth t: tuples of (offset modulo 3^K, label modulo m)."""
    if s == 0:
        return [()]
    if t == K:
        return [tuple((0, x) for x in c) for c in itertools.combinations_with_replacement(range(m), s)]
    out = []
    for s1 in range(s, -1, -1):
        for s2 in range(min(s1, s - s1), -1, -1):
            s3 = s - s1 - s2
            if s3 > s2:
                continue
            L1, L2, L3 = gen(s1, t + 1, K, m), gen(s2, t + 1, K, m), gen(s3, t + 1, K, m)
            for i1, a in enumerate(L1):
                for i2, b in enumerate(L2):
                    if s1 == s2 and i2 < i1:
                        continue
                    for i3, c in enumerate(L3):
                        if s2 == s3 and i3 < i2:
                            continue
                        el = list(a) + [(o + 3 ** t, x) for (o, x) in b] + [(o + 2 * 3 ** t, x) for (o, x) in c]
                        out.append(tuple(el))
    return out


def to_arr(lst, K, m):
    q = 3 ** K
    if m == 1:
        return np.array([[o for (o, x) in el] for el in lst], dtype=np.int64)
    tab = np.array([[plib.crt(o, q, x, m) for x in range(m)] for o in range(q)], dtype=np.int64)
    return np.array([[tab[o, x] for (o, x) in el] for el in lst], dtype=np.int64)


def feed(store, arr, batch):
    for st in range(0, len(arr), batch):
        store.add(arr[st:st + batch])


def run_all(n, arr8, arr6, label):
    s8, s6 = Store(8, n), Store(6, n)
    phi = n  # rough
    feed(s8, arr8, max(1, 60000000 // (256 * 8 * max(1, n // 2))))
    feed(s6, arr6, max(1, 60000000 // (64 * 6 * max(1, n // 2))))
    p8, p6 = s8.profiles(), s6.profiles()
    print('%s: %d multisets of eight, %d of six gone through (%.0f s)' % (label, s8.count, s6.count, time.time() - T0))
    check_eight(p8, n)
    check_six(p6, n)
    judge(p8, p6, n, label)


def rand_class(m, K, mm, rnd):
    """a built multiset of m elements on Z_(3^K*mm): a random 3-tree with clumps, labels constant / few values / random."""
    q = 3 ** K
    # 3-part
    parts = [list(range(m))]
    r3 = [0] * m
    for t in range(K):
        new = []
        for p in parts:
            mode = rnd.random()
            if len(p) == 1 or mode < 0.45:
                d = rnd.randrange(3)
                for i in p:
                    r3[i] += d * 3 ** t
                new.append(p)
            else:
                # split in clumps of 1, 2 or more
                rnd.shuffle(p)
                cl = {}
                i = 0
                while i < len(p):
                    size = rnd.choice([1, 2, 2, 2, 3, 4])
                    d = rnd.randrange(3)
                    for x in p[i:i + size]:
                        r3[x] += d * 3 ** t
                        cl.setdefault(d, []).append(x)
                    i += size
                new.extend(cl.values())
        parts = new
    kind = rnd.random()
    if mm == 1 or kind < 0.3:
        lab = [0] * m
    elif kind < 0.6:
        vals = [rnd.randrange(mm) for _ in range(rnd.choice([2, 2, 3]))]
        lab = [rnd.choice(vals) for _ in range(m)]
    elif kind < 0.8:
        # full groups of single elements at 5 or 7 where possible
        lab = [rnd.randrange(mm) for _ in range(m)]
        for pr in (5, 7):
            if mm % pr == 0 and m >= pr and rnd.random() < 0.7:
                idx = rnd.sample(range(m), pr)
                for a, i in enumerate(idx):
                    lab[i] = plib.crt(a, pr, lab[i] % (mm // pr), mm // pr) if mm // pr > 1 else a
                rest = [i for i in range(m) if i not in idx]
                for i in rest:
                    if rnd.random() < 0.8:
                        lab[i] = lab[rnd.choice(idx)]
    else:
        lab = [rnd.randrange(mm) for _ in range(m)]
    return [plib.crt(r3[i], q, lab[i], mm) for i in range(m)]


def main():
    mode = sys.argv[1]
    if mode == 'tree':
        K = int(sys.argv[2])
        n = 3 ** K
        a8 = to_arr(gen(8, 0, K, 1), K, 1)
        a6 = to_arr(gen(6, 0, K, 1), K, 1)
        run_all(n, a8, a6, 'every 3-tree of depth <= %d (Z_%d)' % (K, n))
    elif mode == 'brute':
        n = int(sys.argv[2])
        a8 = np.array([(0,) + c for c in itertools.combinations_with_replacement(range(n), 7)], dtype=np.int64)
        a6 = np.array([(0,) + c for c in itertools.combinations_with_replacement(range(n), 5)], dtype=np.int64)
        run_all(n, a8, a6, 'every multiset containing 0 on Z_%d' % n)
    elif mode == 'canon':
        K, m = int(sys.argv[2]), int(sys.argv[3])
        n = 3 ** K * m
        l8 = gen(8, 0, K, m)
        l6 = gen(6, 0, K, m)
        print('canonical forms: %d of eight, %d of six (%.0f s)' % (len(l8), len(l6), time.time() - T0))
        sys.stdout.flush()
        run_all(n, to_arr(l8, K, m), to_arr(l6, K, m), 'every multiset on Z_%d up to the automorphisms of the 3-tree' % n)
    elif mode == 'rand':
        n, secs, seed = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
        K = plib.v3(n)
        mm = n // 3 ** K
        rnd = random.Random(seed)
        s8, s6 = Store(8, n), Store(6, n)
        while time.time() - T0 < secs:
            a8 = np.array([rand_class(8, K, mm, rnd) for _ in range(200)], dtype=np.int64)
            a6 = np.array([rand_class(6, K, mm, rnd) for _ in range(200)], dtype=np.int64)
            feed(s8, a8, 50)
            feed(s6, a6, 100)
        p8, p6 = s8.profiles(), s6.profiles()
        print('random and built multisets on Z_%d, seed %d: %d of eight, %d of six' % (n, seed, s8.count, s6.count))
        check_eight(p8, n)
        check_six(p6, n)
        judge(p8, p6, n, 'built multisets on Z_%d' % n)
    print('largest values met:')
    for k in sorted(seen):
        print('   %-36s %4d   %s' % (k, seen[k][0], seen[k][1]))
    if fails:
        print('FAILURES: %d' % len(fails))
        for f in fails[:40]:
            print('   ', f)
    else:
        print('no check failed')
    print('%.0f seconds' % (time.time() - T0))


main()
