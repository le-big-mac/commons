# COUNTS-A: tests of O23's statements for twenty-three elements on small moduli, exact counts by ca_count.py.
# usage: ca_tests.py SEED SECONDS FAMILY[,FAMILY...]
# Every assertion is written from the text's statements (Tool 2''', Lemma L23, Lemma B23, Lemma C23 (a)); the numbers
# omega, n are typed from the text's part 1 (their sources are another copy's work).
import sys, time, random, itertools
from math import comb
from functools import lru_cache
import numpy as np
from ca_count import Counter, classes, divisors, factor, live_levels

M = 23
OM5 = [None, 0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924, 13006, 3432, 49164]   # powers of 5
OMALL = [None, 0, 2, 0, 6, 2, 20, 8, 70, 26, 254, 92, 932, 330, 3466]                          # all prime to 3


def parts_exact(n, k, mx=None):
    """partitions of n into exactly k parts >= 1, non-increasing."""
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(mx, n - (k - 1)), 0, -1):
        if a * k < n:
            break
        for rest in parts_exact(n - a, k - 1, a):
            yield (a,) + rest


def parts_all(n, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for a in range(min(mx, n), 0, -1):
        for rest in parts_all(n - a, a):
            yield (a,) + rest


def phi(q, shape):
    """Tool 2''' : phi(G) for a full group with the sizes `shape` (q of them); q = 7: powers of 5; q >= 11: all."""
    om = OM5 if q == 7 else OMALL
    if 1 in shape:
        pr = 2
        for r in shape:
            if r >= 2:
                pr *= om[r + 1] // 2
        return pr
    s = tuple(sorted(shape, reverse=True))
    if q == 7:
        c = s.count(2)
        if c == 0:
            return {(3,) * 7: 4376, (4,) + (3,) * 6: 4380, (5,) + (3,) * 6: 14590, (4, 4) + (3,) * 5: 4392}[s]
        w = 1
        for r in s:
            if r >= 3:
                w *= OM5[r + 2] // 2
        if 3 in s:
            return 2 * w
        return 2 * w + 2 ** c * w
    if q == 11:
        return {(2,) * 11: 2050, (3,) + (2,) * 10: 2}[s]
    raise ValueError((q, shape))


@lru_cache(None)
def W(q, R):
    if R == 0:
        return 1
    om = OM5 if q == 7 else OMALL
    best = 0
    for u in range(1, R + 1):
        if u < len(om):
            best = max(best, om[u] * W(q, R - u))
    for g in range(q, R + 1):
        for shape in parts_exact(g, q):
            if q >= 13 and 1 not in shape:
                continue
            try:
                f = phi(q, shape)
            except KeyError:
                continue
            best = max(best, f * W(q, R - g))
    return best


@lru_cache(None)
def P7(R):
    return max(int(np.prod([W(7, r) for r in p], dtype=object)) if p else 1 for p in parts_all(R))


def upper7(s, R):
    pr = 1
    for r in s:
        pr *= W(7, r)
    return pr * P7(R)


def groups_at(B, p, a):
    """level a of p: dict class modulo p^(a-1) -> dict class modulo p^a -> list of indices."""
    g = {}
    for i, b in enumerate(B):
        g.setdefault(b % p ** (a - 1), {}).setdefault(b % p ** a, []).append(i)
    return g


def heavy(B, p, n):
    """level i at which B has the single structure at p (one class modulo p^(i-1), classes (m-p+1, 1^(p-1)) modulo p^i)."""
    i = 1
    while n % p ** i == 0:
        if len(set(b % p ** (i - 1) for b in B)) == 1:
            c = classes(B, p ** i)
            if c == (len(B) - p + 1,) + (1,) * (p - 1):
                return i
        i += 1
    return None


class Stats:
    def __init__(self):
        self.kind = {}
        self.mx = {}
        self.nmult = 0

    def k(self, name):
        self.kind[name] = self.kind.get(name, 0) + 1

    def m(self, name, v, extra=None):
        if name not in self.mx or v > self.mx[name][0]:
            self.mx[name] = (v, extra)


def sigma(C, idxs):
    lo, hi = C.tables({i: 1 for i in idxs})
    return (hi[:, None] + lo[None, :]).ravel()


def Emask(C, B, p, lev):
    cl = {}
    for i, b in enumerate(B):
        cl.setdefault(b % p ** lev, []).append(i)
    T = max(cl.values(), key=len)
    S = [i for i in range(len(B)) if i not in T]
    sT = sigma(C, T)
    sS = sigma(C, S)
    return ((sT == 1) & (sS == p - 1)) | ((sT == -1) & (sS == -(p - 1)))


def check(B, n, st, fam):
    """all the assertions for one multiset of twenty-three elements on Z_n."""
    assert len(B) == M
    C = Counter(B, n)
    f = factor(n)
    ds = [d for d in divisors(n) if d % 3 != 0]
    live = {p: live_levels(B, p, n) for p in f}

    def alllive(e):
        return all(a in live[p] for p, a in factor(e).items())

    cnt = lambda mask: 2 * int(mask.sum())
    Nmask = C.badmask(ds)
    assert len(C.badidx(1)) == 0
    Nq = {}
    union = np.zeros(C.size, dtype=bool)
    for q in f:
        if q == 3:
            continue
        es = [e for e in ds if e > 1 and max(factor(e)) == q and alllive(e)]
        Nq[q] = C.badmask(es)
        union |= Nq[q]
    assert (union == Nmask).all(), ('N(B) is not the union of the N_q', B, n)
    st.nmult += 1
    st.k('family ' + fam)
    st.k('modulus %d' % n)
    h5 = heavy(B, 5, n) if 5 in f else None
    h7 = heavy(B, 7, n) if 7 in f else None
    nN = cnt(Nmask)
    st.m('N(B)', nN, (n, sorted(B)))
    # the sums of Lemma B23
    if h5 and h7:
        assert nN <= 237866
        st.k('heavy at 5 and at 7')
    elif h5:
        assert nN <= 228264, (nN, B, n)
        st.k('heavy at 5, not at 7')
        st.m('N(B), heavy at 5 and not at 7', nN)
    else:
        assert nN <= 199514, (nN, B, n)
        st.k('not heavy at 5')
        st.m('N(B), not heavy at 5', nN)
    # (B5)
    if 5 in f:
        pure = {i: C.badmask([5 ** i]) for i in range(1, f[5] + 1)}
        nonempty = [i for i in pure if pure[i].any()]
        assert len(nonempty) <= 1, ('two levels of 5 with signings', B, n)
        n5 = cnt(Nq[5])
        assert n5 <= 184756
        if len(live[5]) >= 2:
            st.k('5: two or more live levels')
        if h5:
            E = Emask(C, B, 5, h5)
            assert (Nq[5] == pure[h5]).all() and (Nq[5] == E).all() and n5 == 184756, ('(B5) heavy', B, n)
        else:
            assert n5 <= 145860, ('(B5) not heavy', n5, B, n)
            st.m('N_5, not heavy at 5', n5, (n, classes(B, 5)))
    # (B7), Tool 2''' at 7, Lemma L23
    if 7 in f:
        K5 = f.get(5, 0)
        L = {a: C.badmask([7 ** a * 5 ** k for k in range(K5 + 1)]) for a in range(1, f[7] + 1)}
        n7 = cnt(Nq[7])
        lv = live[7]
        assert n7 <= 49164
        if lv:
            l = lv[0]
            allowed = L[l].copy()
            if len(lv) >= 2:
                allowed |= L[lv[1]]
                st.k('7: two or more live levels')
            if sum(1 for cls in groups_at(B, 7, l).values() if len(cls) == 7) >= 2:
                st.k('7: two or more full groups at the first live level')
            assert not (Nq[7] & ~allowed).any(), ('(B7): N_7 outside the first two live levels', B, n)
            # Tool 2''' at every live level, for every full group
            for a in lv:
                g = groups_at(B, 7, a)
                nL = cnt(L[a])
                for cls in g.values():
                    if len(cls) == 7:
                        shape = tuple(sorted((len(c) for c in cls.values()), reverse=True))
                        R = M - sum(shape)
                        bound = phi(7, shape) * W(7, R)
                        assert nL <= bound, ('Tool 2 at 7', shape, R, nL, bound, B, n)
                        if 1 not in shape:
                            st.k('7: a full group without a single element')
                            st.m('7 no single %s R=%d: met (bound %d)' % (shape, R, bound), nL, (n, sorted(B)))
                            if a == 1 and 5 in f:
                                st.m('7 no single %s R=%d: met outside "bad at 7^a"' % (shape, R),
                                     cnt(L[a] & ~C.badmask([7 ** a])))
                        if a == l and R == 0 and shape[0] < 17:
                            pass
            # Lemma L23
            gl = groups_at(B, 7, l)
            cl_sizes = sorted((len(c) for cls in gl.values() for c in cls.values()), reverse=True)
            for a in lv[1:]:
                if L[a].any():
                    nL = cnt(L[a])
                    assert min(cl_sizes) >= 2 and max(cl_sizes) >= 7, ('L23 (a)', B, n)
                    assert a == lv[1], ('L23 (b)', B, n)
                    for cls in gl.values():
                        if len(cls) == 7:
                            shape = tuple(sorted((len(c) for c in cls.values()), reverse=True))
                            R = M - sum(shape)
                            assert nL <= upper7(shape, R) <= 4480, ('L23 (c)', shape, R, nL, B, n)
                            st.m('L23: second live level with signings, first level %s R=%d (upper7 %d)'
                                 % (shape, R, upper7(shape, R)), nL, (n, sorted(B)))
                    st.k('7: a second live level with signings')
                    st.m('L23: the largest |L_(7,l\')| met', nL, (n, sorted(B)))
        else:
            assert n7 == 0
        if h7:
            st.k('heavy at 7')
            if h5 or 5 not in f:
                E = Emask(C, B, 7, h7)
                assert (Nq[7] == E).all() and (Nq[7] == C.badmask([7 ** h7])).all() and n7 == 48620, ('(B7) heavy', B, n)
                st.k('(B7): N_7 = E_7 asserted')
            else:
                st.k('heavy at 7, not heavy at 5, 5 divides the modulus')
                st.m('N_7, heavy at 7, not heavy at 5, 5 | modulus (allowed 49164)', n7, (n, sorted(B)))
        else:
            assert n7 <= 39018, ('(B7) not heavy', n7, B, n)
            st.m('N_7, not heavy at 7 (allowed 39018)', n7, (n, sorted(B)))
        # Lemma C23 (a)
        if h5 and lv:
            l = lv[0]
            gl = groups_at(B, 7, l)
            if len(gl) == 1:
                cls = list(gl.values())[0]
                shape = tuple(sorted((len(c) for c in cls.values()), reverse=True))
                if len(cls) == 7 and 1 in shape:
                    if all(r % 2 == 1 for r in shape):
                        num = 1
                        num2 = 1
                        for r in shape:
                            num *= comb(r, (r + 1) // 2)
                            num2 *= comb(r, (r - 1) // 2)
                        num += num2
                    else:
                        num = 0
                    pure7 = C.badmask([7 ** l])
                    assert (Nq[7] == pure7).all() and n7 == num, ('C23 (a)', shape, n7, num, B, n)
                    st.k('Lemma C23 (a) asserted')
                    if shape == (15, 3, 1, 1, 1, 1, 1):
                        assert n7 == 38610
                        st.k('Lemma C23 (a) with (15,3,1^5)')
                    if any(r % 2 == 0 for r in shape):
                        st.k('Lemma C23 (a) with an even size (N_7 empty)')
    # (B11) ... (B23)
    for q, bq in [(11, 3466), (13, 932), (17, 70), (19, 20), (23, 2)]:
        if q in f:
            nq = cnt(Nq[q])
            assert nq <= bq, ('(B%d)' % q, nq, B, n)
            st.m('N_%d (allowed %d)' % (q, bq), nq)
            lv = live[q]
            if lv:
                a = lv[0]
                rest = n // q ** f[q]
                es = [q ** a * e for e in divisors(rest) if e % 3 != 0]
                La = C.badmask(es)
                # only the first live level has signings
                assert not (Nq[q] & ~La).any(), ('(B%d): signings above the first live level' % q, B, n)
                g = groups_at(B, q, a)
                nfull = 0
                for cls in g.values():
                    if len(cls) == q:
                        nfull += 1
                        shape = tuple(sorted((len(c) for c in cls.values()), reverse=True))
                        R = M - sum(shape)
                        bound = phi(q, shape) * W(q, R)
                        assert cnt(La) <= bound, ('Tool 2 at %d' % q, shape, R, cnt(La), bound, B, n)
                        if 1 not in shape:
                            st.k('%d: a full group without a single element' % q)
                            st.m('%d no single %s R=%d: met (bound %d)' % (q, shape, R, bound), cnt(La))
                if nfull >= 2:
                    st.k('%d: two full groups at one level' % q)
                    st.m('%d: two full groups at one level: met' % q, cnt(La))
                if len(lv) >= 2:
                    st.k('%d: two live levels' % q)
    return C


# ---------------------------------------------------------------- generators

def crt_build(n, res):
    B = []
    for j in range(M):
        x = 0
        for P, rl in res.items():
            Mo = n // P
            x += rl[j] * Mo * pow(Mo, -1, P)
        B.append(x % n)
    return B


def tree(p, A, k, rnd, spec):
    """residues modulo p^A of k elements; spec None: one class at all levels; else (sizes, subspecs)."""
    if A == 0 or spec is None:
        return [0] * k
    sizes, subs = spec
    assert sum(sizes) == k and len(sizes) <= p
    digits = rnd.sample(range(p), len(sizes))
    out = []
    for dg, sz, sb in zip(digits, sizes, subs):
        out += [dg + p * x for x in tree(p, A - 1, sz, rnd, sb)]
    return out


def rand_partition(k, maxparts, rnd, minpart=1, exact=None):
    """a random partition of k into at most maxparts parts (exactly `exact` if given), each >= minpart."""
    j = exact if exact else rnd.randint(1, min(maxparts, k // minpart))
    if j * minpart > k:
        return None
    sizes = [minpart] * j
    for _ in range(k - j * minpart):
        # rich get richer, so that large classes occur
        w = [s ** rnd.choice([0, 1, 2]) + 0.01 for s in sizes]
        t = rnd.random() * sum(w)
        acc = 0
        for i, wi in enumerate(w):
            acc += wi
            if t <= acc:
                sizes[i] += 1
                break
    return sorted(sizes, reverse=True)


def rand_spec(p, A, k, rnd, pfull=0.6):
    if A == 0 or k == 1:
        return None
    u = rnd.random()
    if k >= p and u < pfull:
        sizes = rand_partition(k, p, rnd, exact=p)
    elif u < 0.8:
        return None if rnd.random() < 0.7 else ([k], [rand_spec(p, A - 1, k, rnd, pfull)])
    else:
        sizes = rand_partition(k, p, rnd)
    return (sizes, [rand_spec(p, A - 1, s, rnd, pfull) for s in sizes])


def pooled(p, A, sizes_in_order, rnd):
    """residues modulo p^A, chosen class by class of ANOTHER prime (sizes_in_order): modes that carry signings."""
    P = p ** A
    out = []
    r0 = rnd.randrange(P)
    others = [x for x in range(p) if x != r0 % p]
    for s in sizes_in_order:
        mode = rnd.choice(['r0', 'r0', 'pool2', 'distinct', 'others', 'rand', 'r0+pair'])
        if mode == 'r0':
            out += [r0] * s
        elif mode == 'pool2':
            pool = [r0, rnd.randrange(P)]
            out += [rnd.choice(pool) for _ in range(s)]
        elif mode == 'distinct' and s <= p:
            out += rnd.sample(range(p), s)
        elif mode == 'others' and s == p - 1:
            out += others
        elif mode == 'r0+pair' and s == 3:
            y = rnd.choice(others)
            out += [r0, y, y]
        else:
            out += [rnd.randrange(P) for _ in range(s)]
    return out


def perm_apply(lst, rnd, keep=False):
    if keep:
        return list(lst)
    l = list(lst)
    rnd.shuffle(l)
    return l


NS7 = [(5, 3, 3, 3, 3, 3, 3), (4, 4, 3, 3, 3, 3, 3), (11, 2, 2, 2, 2, 2, 2), (9, 4, 2, 2, 2, 2, 2), (7, 6, 2, 2, 2, 2, 2),
       (5, 4, 4, 4, 2, 2, 2), (5, 5, 5, 2, 2, 2, 2), (7, 4, 4, 2, 2, 2, 2), (5, 5, 4, 3, 2, 2, 2), (6, 3, 3, 3, 3, 3, 2),
       (6, 6, 3, 2, 2, 2, 2), (8, 5, 2, 2, 2, 2, 2), (4, 4, 4, 4, 3, 2, 2), (4, 4, 4, 4, 4, 2, 1 + 0)]
LEV7 = [(11, 2, 2, 2, 2, 2, 2), (10, 3, 2, 2, 2, 2, 2), (9, 4, 2, 2, 2, 2, 2), (9, 3, 3, 2, 2, 2, 2), (8, 5, 2, 2, 2, 2, 2),
        (8, 4, 3, 2, 2, 2, 2), (8, 3, 3, 3, 2, 2, 2), (7, 6, 2, 2, 2, 2, 2), (7, 5, 3, 2, 2, 2, 2), (7, 4, 4, 2, 2, 2, 2),
        (7, 4, 3, 3, 2, 2, 2), (7, 3, 3, 3, 3, 2, 2)]


def gen(fam, rnd):
    """returns (B, n) or None."""
    if fam == 'ns7':            # a full group of 7 without a single element at level 1
        n = rnd.choice([35, 35, 175])
        A5 = 2 if n == 175 else 1
        shape = rnd.choice(NS7) if rnd.random() < 0.8 else tuple(rand_partition(23, 7, rnd, minpart=2, exact=7))
        if 1 in shape:
            shape = (4, 4, 4, 4, 3, 2, 2)
        r7 = tree(7, 1, 23, rnd, (list(shape), [None] * 7))
        if rnd.random() < 0.25:
            r5 = [0] * 23
        else:
            r5 = pooled(5, A5, shape, rnd)
        return crt_build(n, {7: r7, 5 ** A5: r5}), n
    if fam == 'ns7b':           # level 2 of 7: (3^7) and two elements, (4,3^6) and one element, pairs beside
        n = 245
        which = rnd.choice(['37+2', '436+1', '2^7+...'])
        if which == '37+2':
            spec = ([21, 2], [([3] * 7, [None] * 7), None if rnd.random() < 0.7 else ([1, 1], [None, None])])
            order = [3] * 7 + [2]
        elif which == '436+1':
            spec = ([22, 1], [([4] + [3] * 6, [None] * 7), None])
            order = [4] + [3] * 6 + [1]
        else:
            sh = rand_partition(21, 7, rnd, minpart=2, exact=7)
            spec = ([21, 2], [(sh, [None] * 7), None])
            order = sh + [2]
        r7 = tree(7, 2, 23, rnd, spec)
        r5 = [0] * 23 if rnd.random() < 0.3 else pooled(5, 1, order, rnd)
        return crt_build(n, {49: r7, 5: r5}), n
    if fam == 'two7':           # two or three full groups of 7 at level 2
        n = rnd.choice([49, 245, 245])
        top, subs, order = rnd.choice([
            ([14, 7, 2], [([2] * 7, [None] * 7), ([1] * 7, [None] * 7), None], [2] * 7 + [7, 2]),
            ([16, 7], [([4] + [2] * 6, [None] * 7), ([1] * 7, [None] * 7)], [4] + [2] * 6 + [7]),
            ([15, 8], [([3] + [2] * 6, [None] * 7), ([2] + [1] * 6, [None] * 7)], [3] + [2] * 6 + [8]),
            ([14, 9], [([2] * 7, [None] * 7), ([3] + [1] * 6, [None] * 7)], [2] * 7 + [9]),
            ([7, 7, 7, 2], [([1] * 7, [None] * 7)] * 3 + [None], [7, 7, 7, 2]),
            ([13, 10], [([7] + [1] * 6, [None] * 7), ([4] + [1] * 6, [None] * 7)], [13, 10]),
            ([12, 9, 2], [([6] + [1] * 6, [None] * 7), ([3] + [1] * 6, [None] * 7), None], [12, 9, 2]),
            ([11, 8, 4], [([5] + [1] * 6, [None] * 7), ([2] + [1] * 6, [None] * 7), None], [11, 8, 4])])
        res = {49: tree(7, 2, 23, rnd, (top, subs))}
        if n % 5 == 0:
            res[5] = [0] * 23 if rnd.random() < 0.4 else pooled(5, 1, order, rnd)
        return crt_build(n, res), n
    if fam == 'lev7':           # two live levels of 7
        n = rnd.choice([245, 245, 1225, 49])
        shape = list(rnd.choice(LEV7))
        subs = []
        for s in shape:
            if s >= 7 and rnd.random() < 0.9:
                sh = rand_partition(s, 7, rnd, exact=7)
                subs.append((sh, [None] * 7))
            elif rnd.random() < 0.12 and s >= 2:
                sh = rand_partition(s, 7, rnd)
                subs.append((sh, [None] * len(sh)))
            else:
                subs.append(None)
        r7 = tree(7, 2, 23, rnd, (shape, subs))
        res = {49: r7}
        if n % 5 == 0:
            A5 = 2 if n == 1225 else 1
            res[5 ** A5] = [0] * 23 if rnd.random() < 0.4 else pooled(5, A5, shape, rnd)
        return crt_build(n, res), n
    if fam == 'lev7R':          # first live level 2 with further elements, second live level 3
        n = rnd.choice([343, 1715])
        g = rnd.choice([(9, 2, 2, 2, 2, 2, 2), (7, 2, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (7, 4, 2, 2, 2, 2, 2),
                        (11, 2, 2, 2, 2, 2, 2), (7, 3, 2, 2, 2, 2, 2)])
        R = 23 - sum(g)
        subs = [(rand_partition(s, 7, rnd, exact=7), [None] * 7) if s >= 7 else None for s in g]
        top_sizes = [sum(g)]
        top_subs = [(list(g), subs)]
        if R:
            rp = rand_partition(R, 6, rnd)
            top_sizes += rp
            top_subs += [None] * len(rp)
        r7 = tree(7, 3, 23, rnd, (top_sizes, top_subs))
        res = {343: r7}
        if n % 5 == 0:
            res[5] = [0] * 23 if rnd.random() < 0.5 else pooled(5, 1, list(g) + [R] * (1 if R else 0), rnd)
        return crt_build(n, res), n
    if fam == 'b5':             # levels of 5
        n = rnd.choice([125, 175, 25, 875, 385])
        A5 = factor(n)[5]
        u = rnd.random()
        if u < 0.25:
            spec = ([19, 1, 1, 1, 1], [rand_spec(5, A5 - 1, 19, rnd), None, None, None, None])
        elif u < 0.5:
            sh = rnd.choice([[17, 3, 1, 1, 1], [15, 5, 1, 1, 1], [13, 7, 1, 1, 1], [9, 5, 3, 3, 3], [7, 7, 3, 3, 3],
                             [5, 5, 5, 5, 3], [11, 3, 3, 3, 3], [15, 3, 3, 1, 1], [7, 5, 5, 3, 3], [11, 5, 3, 3, 1]])
            spec = (sh, [rand_spec(5, A5 - 1, s, rnd, 0.8) for s in sh])
        elif u < 0.65 and A5 >= 2:
            spec = ([23], [([19, 1, 1, 1, 1], [rand_spec(5, A5 - 2, 19, rnd), None, None, None, None])])
        else:
            spec = rand_spec(5, A5, 23, rnd, 0.8)
        res = {5 ** A5: perm_apply(tree(5, A5, 23, rnd, spec), rnd)}
        for p in factor(n):
            if p != 5:
                Ap = factor(n)[p]
                res[p ** Ap] = perm_apply(tree(p, Ap, 23, rnd, rand_spec(p, Ap, 23, rnd)), rnd)
        return crt_build(n, res), n
    if fam == 'h7':             # heavy at 7; 5 heavy, designed, or random
        n = rnd.choice([35, 35, 175, 385, 77, 245])
        f = factor(n)
        A7 = f[7]
        if A7 == 1:
            r7 = tree(7, 1, 23, rnd, ([17, 1, 1, 1, 1, 1, 1], [None] * 7))
        else:
            r7 = tree(7, 2, 23, rnd, ([23], [([17, 1, 1, 1, 1, 1, 1], [None] * 7)]))
        res = {7 ** A7: r7}          # elements 0..16 the class of seventeen, 17..22 the single elements
        if 5 in f:
            A5 = f[5]
            u = rnd.random()
            if u < 0.3:               # heavy at 5, S_5 anywhere
                r5 = tree(5, A5, 23, rnd, ([19, 1, 1, 1, 1], [None] * 5) if A5 == 1 or rnd.random() < 0.5
                          else ([23], [([19, 1, 1, 1, 1], [None] * 5)]))
                r5 = perm_apply(r5, rnd)
            elif u < 0.65:            # design: the six single elements of 7 in one class modulo 5 with part of T
                sh = rnd.choice([[4, 4, 4, 4, 2], [6, 4, 4, 2, 2], [8, 4, 2, 2, 2], [10, 2, 2, 2, 2], [6, 6, 2, 2, 2],
                                 [4, 4, 4, 3, 3], [6, 4, 4, 4]])
                # eighteen elements T + b_0 with these classes; b_0 (index 17) in a random class
                lab = []
                for ci, s in enumerate(sh):
                    lab += [ci] * s
                rnd.shuffle(lab)
                dig = rnd.sample(range(5), len(sh))
                r18 = [dig[x] for x in lab]            # for the indices 0..17
                r5 = r18 + [r18[17]] * 5
                if A5 == 2:
                    r5 = [x + 5 * rnd.choice([0, 0, 0, 1]) for x in r5]
            else:
                r5 = perm_apply(tree(5, A5, 23, rnd, rand_spec(5, A5, 23, rnd, 0.9)), rnd)
            res[5 ** A5] = r5
        if 11 in f:
            res[11] = perm_apply(tree(11, 1, 23, rnd, rand_spec(11, 1, 23, rnd, 0.9)), rnd)
        return crt_build(n, res), n
    if fam == 'near7':          # (15,3,1^5) and neighbours at 7, 5 designed
        n = rnd.choice([35, 35, 175])
        A5 = factor(n)[5]
        sh7 = rnd.choice([[15, 3, 1, 1, 1, 1, 1], [15, 3, 1, 1, 1, 1, 1], [13, 5, 1, 1, 1, 1, 1], [13, 3, 3, 1, 1, 1, 1],
                          [16, 2, 1, 1, 1, 1, 1], [11, 7, 1, 1, 1, 1, 1], [14, 4, 1, 1, 1, 1, 1], [12, 6, 1, 1, 1, 1, 1],
                          [15, 4, 1, 1, 1, 1]])
        r7 = tree(7, 1, 23, rnd, (sh7, [None] * len(sh7)))
        big = sh7[0]
        nsmall = 23 - big
        u = rnd.random()
        if u < 0.55:
            # the elements outside the big class all in the class of b_0 modulo 5; big class + b_0 with a shape
            cand = [p for p in parts_all(big + 1, big + 1) if len(p) == 5 or (len(p) <= 4 and rnd.random() < 0.2)]
            cand = [p for p in cand if len(p) <= 5]
            sh = list(rnd.choice(cand)) if rnd.random() < 0.5 else rnd.choice(
                [p for p in cand if all(x % 2 == 0 for x in p)] or cand)
            sh = list(sh)
            lab = []
            for ci, s in enumerate(sh):
                lab += [ci] * s
            rnd.shuffle(lab)
            dig = rnd.sample(range(5), len(sh))
            rr = [dig[x] for x in lab]                # big class (indices 0..big-1) and b_0
            r5 = rr[:big] + [rr[big]] * nsmall
        elif u < 0.8:
            r5 = perm_apply(tree(5, 1, 23, rnd, ([19, 1, 1, 1, 1], [None] * 5)), rnd, keep=rnd.random() < 0.3)
        else:
            r5 = perm_apply(tree(5, 1, 23, rnd, rand_spec(5, 1, 23, rnd, 0.9)), rnd)
        if A5 == 2:
            r5 = [x + 5 * rnd.choice([0, 0, 0, 0, 1]) for x in r5]
        return crt_build(n, {7: r7, 5 ** A5: r5}), n
    if fam == 'c23a':           # heavy at 5, one full group of 7 with a single element that holds all of B
        n = rnd.choice([35, 35, 175, 245, 385])
        f = factor(n)
        while True:
            sh7 = rand_partition(23, 7, rnd, exact=7)
            if 1 in sh7:
                break
        if rnd.random() < 0.3:
            sh7 = rnd.choice([[15, 3, 1, 1, 1, 1, 1], [13, 5, 1, 1, 1, 1, 1], [14, 4, 1, 1, 1, 1, 1], [12, 6, 1, 1, 1, 1, 1],
                              [16, 2, 1, 1, 1, 1, 1], [8, 8, 3, 1, 1, 1, 1], [10, 4, 4, 2, 1, 1, 1], [6, 6, 6, 2, 1, 1, 1]])
        if f[7] == 1:
            r7 = tree(7, 1, 23, rnd, (sh7, [None] * 7))
        else:
            r7 = tree(7, 2, 23, rnd, ([23], [(sh7, [None] * 7)]))
        # S_5: four indices; mostly inside one class of 7
        idx = list(range(23))
        u = rnd.random()
        if u < 0.6:
            bounds = np.cumsum([0] + sh7)
            cands = [c for c in range(7) if sh7[c] >= 4]
            if cands:
                c = rnd.choice(cands)
                S5 = rnd.sample(range(bounds[c], bounds[c + 1]), 4)
            else:
                S5 = rnd.sample(idx, 4)
        else:
            S5 = rnd.sample(idx, 4)
        A5 = f[5]
        dig = rnd.sample(range(5), 5)
        r5 = [dig[0]] * 23
        for t, j in enumerate(S5):
            r5[j] = dig[t + 1]
        if A5 == 2:
            if rnd.random() < 0.5:
                r5 = [3 + 5 * x for x in r5]          # heavy at level 2
            else:
                r5 = [x + 5 * rnd.choice([0, 0, 1]) for x in r5]
        res = {7 ** f[7]: r7, 5 ** A5: r5}
        if 11 in f:
            res[11] = perm_apply(tree(11, 1, 23, rnd, rand_spec(11, 1, 23, rnd, 0.9)), rnd)
        return crt_build(n, res), n
    if fam == 'ns11':           # 11: a full group without a single element; two full groups at one level
        which = rnd.choice(['3,2^10', '3,2^10 design', '2^11+1', '1^11 twice + 1', '2,1^10 + 1^11', 'big'])
        if which in ('3,2^10', '3,2^10 design'):
            n = rnd.choice([55, 385])
            r11 = tree(11, 1, 23, rnd, ([3] + [2] * 10, [None] * 11))
            if which == '3,2^10 design':
                dig = rnd.sample(range(5), 5)
                r5 = dig[:3] + [dig[3], dig[4]] * 10
            else:
                r5 = pooled(5, 1, [3] + [2] * 10, rnd)
            res = {11: r11, 5: r5}
            if n == 385:
                res[7] = [0] * 23 if rnd.random() < 0.5 else pooled(7, 1, [3] + [2] * 10, rnd)
            return crt_build(n, res), n
        if which == 'big':
            n = rnd.choice([55, 385, 77])
            sh = rnd.choice([[13] + [1] * 10, [11, 3] + [1] * 9, [9, 5] + [1] * 9, [12, 2] + [1] * 9, [7, 7] + [1] * 9,
                             [9, 3, 3] + [1] * 8])
            res = {11: tree(11, 1, 23, rnd, (sh, [None] * 11))}
            for p in factor(n):
                if p != 11:
                    res[p] = perm_apply(tree(p, 1, 23, rnd, rand_spec(p, 1, 23, rnd, 0.9)), rnd, keep=rnd.random() < 0.5)
            return crt_build(n, res), n
        n = rnd.choice([121, 605])
        if which == '2^11+1':
            spec = ([22, 1], [([2] * 11, [None] * 11), None])
            order = [2] * 11 + [1]
        elif which == '1^11 twice + 1':
            spec = ([11, 11, 1], [([1] * 11, [None] * 11), ([1] * 11, [None] * 11), None])
            order = [11, 11, 1]
        else:
            spec = ([12, 11], [([2] + [1] * 10, [None] * 11), ([1] * 11, [None] * 11)])
            order = [12, 11]
        res = {121: tree(11, 2, 23, rnd, spec)}
        if n == 605:
            res[5] = [0] * 23 if rnd.random() < 0.4 else pooled(5, 1, order, rnd)
        return crt_build(n, res), n
    if fam == 'tree':           # random trees
        n = rnd.choice([35, 175, 245, 385, 1225, 455, 55, 77, 91, 1001, 125, 49, 343, 65, 85, 95, 115, 5005])
        res = {}
        for p, A in factor(n).items():
            res[p ** A] = perm_apply(tree(p, A, 23, rnd, rand_spec(p, A, 23, rnd, 0.85)), rnd, keep=rnd.random() < 0.3)
        return crt_build(n, res), n
    raise ValueError(fam)


def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    fams = sys.argv[3].split(',')
    rnd = random.Random(seed)
    st = Stats()
    t0 = time.time()
    last = t0
    while time.time() - t0 < secs:
        fam = rnd.choice(fams)
        g = gen(fam, rnd)
        if g is None:
            continue
        B, n = g
        check(B, n, st, fam)
        if time.time() - last > 60:
            last = time.time()
            print('  ... %d multisets at %.0f s' % (st.nmult, last - t0))
            sys.stdout.flush()
    print('seed %d, %.0f s, families %s: multisets of twenty-three elements counted exactly: %d; no assertion failed'
          % (seed, time.time() - t0, fams, st.nmult))
    print('by kind:')
    for k in sorted(st.kind):
        print('   %s: %d' % (k, st.kind[k]))
    print('the largest met:')
    for k in sorted(st.mx):
        v, extra = st.mx[k]
        print('   %s: %d%s' % (k, v, ('   ' + str(extra)) if extra is not None else ''))
    print('ASSERTED in every multiset where it applies: N(B) = union of the N_q(B); |N(B)| <= 237866 / 228264 / 199514 by '
          'the case; (B5): at most one level of 5 with a signing, N_5 <= 184756, N_5 = Pure_i = E_5 with 184756 if heavy '
          'at 5, <= 145860 if not; (B7): N_7 inside L of the first two live levels, <= 49164, <= 39018 if not heavy at 7, '
          'N_7 = bad at 7^l = E_7 with 48620 if heavy at 7 and (heavy at 5 or 5 not in the modulus); Tool 2\'\'\' at 7: '
          '|L_(7,a)| <= phi(G) W(R) for every live level a and every full group G; Lemma L23 (a), (b), (c) and <= 4480 '
          'wherever a live level above the first has signings; Lemma C23 (a) as set equality and number; (B11) to (B23): '
          'N_q <= 3466, 932, 70, 20, 2, no signing above the first live level, Tool 2\'\'\' for every full group of the '
          'first live level (with (N11) and W)')


if __name__ == '__main__':
    main()
