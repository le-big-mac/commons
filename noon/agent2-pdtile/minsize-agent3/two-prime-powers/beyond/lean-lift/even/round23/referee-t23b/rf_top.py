# Referee's check of Theorem 2's formula from the description (written from the text's definitions, not from top23.py).
# Under (i) to (viii): elements 0,1 = S_3; 2..5 = S_5; 6..11 = S_7; 12 = y; 13..22 = S^11 (T_11 = 0..12).
# T_13 = S_3 + S_5 + five others; T_17 = S_3 + S_5 + {z}; T_19 = any five elements.
# Bad = W u F_11(0) u F_11(35) u F_11(37) u F_11(57) u F_13(0) u F_13(35) u F_17(0) u F_17(35) u F_19(0)  [u Z_23].
from itertools import combinations, product
from math import comb
import random
import sys

M = 23
ALL = (1 << M) - 1
S = {3: [0, 1], 5: [2, 3, 4, 5], 7: [6, 7, 8, 9, 10, 11]}
Y = 12
S11 = list(range(13, 23))
T11 = list(range(13))


def mask(els):
    r = 0
    for i in els:
        r |= 1 << i
    return r


MS = {p: mask(S[p]) for p in S}


def ssum(x):
    return 2 * bin(x).count('1') - M


def in_W(x):
    s = ssum(x)
    pat = {}
    for p in (3, 5, 7):
        t = x & MS[p]
        pat[p] = 1 if t == MS[p] else (-1 if t == 0 else 0)
    for p in (3, 5, 7):
        if pat[p] and s == pat[p] * p:
            return True
    if pat[3] and pat[5] and pat[7] and s == 3 * pat[3] + 5 * pat[5] + 7 * pat[7]:
        return True
    return False


def F(q, T, P):
    """the set F_q(P) for the structure 'T is the one class, everything else single elements': dict (v, e) -> set"""
    T = list(T)
    Sq = [i for i in range(M) if i not in T]
    assert len(Sq) == q - 1 and len(T) == M - q + 1
    for p in P:
        assert all(i in T for i in S[p])
    free = [i for i in T if not any(i in S[p] for p in P)]
    out = {}
    for v in (1, -1):
        for e in product((1, -1), repeat=len(P)):
            base = mask(Sq) if v == 1 else 0
            for p, ep in zip(P, e):
                if ep == 1:
                    base |= MS[p]
            target = v + sum(e)
            f = len(free)
            res = set()
            if abs(target) <= f and (f + target) % 2 == 0:
                for c in combinations(free, (f + target) // 2):
                    x = base | mask(c)
                    # the definition, checked: sum on T equals v + sum e_p p
                    res.add(x)
            out[(v, e)] = res
    return out


def flat(d):
    r = set()
    for s in d.values():
        assert not (r & s)
        r |= s
    return r


F11 = {P: flat(F(11, T11, P)) for P in [(), (3, 5), (3, 7), (5, 7)]}
assert [len(F11[P]) for P in [(), (3, 5), (3, 7), (5, 7)]] == [3432, 252, 70, 20]
Z11 = set().union(*F11.values())
assert len(Z11) == 3774
assert not any(in_W(x) for x in Z11)
assert ALL in F11[(5, 7)] and 0 in F11[(5, 7)]


CACHE13 = {}


def formula(a, b, h, s3in):
    return 947100 - 4 * b - 2 * comb(a + b, 3) - 2 * comb(a + b, 2) - 2 * comb(h, 2) - 2 * (1 if s3in else 0)


def count_config(T13, z, T19, check_pairs=True):
    a = len([i for i in T13 if i in S[7]])
    b = 1 if Y in T13 else 0
    h = len([i for i in T19 if i in S[7] or i == Y])
    s3in = all(i in T19 for i in S[3])
    k13 = tuple(sorted(T13))
    if k13 not in CACHE13:
        f13 = {P: flat(F(13, T13, P)) for P in [(), (3, 5)]}
        assert [len(f13[P]) for P in [(), (3, 5)]] == [924, 70]
        u = Z11 | f13[()] | f13[(3, 5)]
        assert not any(in_W(x) for x in u)
        CACHE13[k13] = (f13, u)
    F13, U13 = CACHE13[k13]
    F17 = {P: flat(F(17, S[3] + S[5] + [z], P)) for P in [(), (3, 5)]}
    F19 = {(): flat(F(19, T19, ()))}
    assert [len(F17[P]) for P in [(), (3, 5)]] == [70, 6]
    assert len(F19[()]) == 20
    small = F17[()] | F17[(3, 5)] | F19[()]
    nw = sum(1 for x in small if in_W(x))
    extra = sum(1 for x in small if x not in U13)
    total = 942240 + len(U13) + extra - nw
    sets = {('11', P): F11[P] for P in F11}
    sets.update({('13', P): F13[P] for P in F13})
    sets.update({('17', P): F17[P] for P in F17})
    sets[('19', ())] = F19[()]
    if check_pairs:
        assert nw == 0
        want = {(('11', (5, 7)), ('13', ())): 4 + 2 * b,
                (('11', (3, 5)), ('13', ())): 2 * comb(a + b, 3),
                (('11', ()), ('13', (3, 5))): 2 * comb(a + b, 2),
                (('11', (3, 7)), ('13', (3, 5))): 2 * b,
                (('11', (3, 5)), ('19', ())): 2 * comb(h, 2),
                (('17', (3, 5)), ('19', ())): 2 * (1 if s3in else 0)}
        keys = list(sets)
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                k = (keys[i], keys[j])
                got = len(sets[keys[i]] & sets[keys[j]])
                assert got == want.get(k, 0), (k, got, a, b, h, s3in)
        # no signing lies in three of the sets
        cnt = {}
        for s in sets.values():
            for x in s:
                cnt[x] = cnt.get(x, 0) + 1
        assert max(cnt.values()) <= 2
    assert total == formula(a, b, h, s3in), (total, a, b, h, s3in)
    return total, (a, b, h, s3in)


def configs():
    """all ways up to a permutation of the elements: T13's others (a from S_7, b from y, c from S^11);
    z by type; T19 by the number of its elements of each kind."""
    for a in range(0, 6):
        for b in (0, 1):
            c = 5 - a - b
            if c < 0:
                continue
            T13 = S[3] + S[5] + S[7][:a] + ([Y] if b else []) + S11[:c]
            ztypes = []
            if a >= 1:
                ztypes.append(('S7 in T13', S[7][0]))
            if a <= 5:
                ztypes.append(('S7 not in T13', S[7][5]))
            ztypes.append(('y', Y))
            if c >= 1:
                ztypes.append(('S11 in T13', S11[0]))
            ztypes.append(('S11 not in T13', S11[9]))
            for zt, z in ztypes:
                kinds = [S[3], S[5],
                         [i for i in S[7][:a] if i != z], [i for i in S[7][a:] if i != z],
                         [i for i in [Y] if i != z],
                         [i for i in S11[:c] if i != z], [i for i in S11[c:] if i != z],
                         [z]]
                assert sorted(sum(kinds, [])) == list(range(M))
                for cnts in product(*[range(len(k) + 1) for k in kinds]):
                    if sum(cnts) != 5:
                        continue
                    T19 = []
                    for k, n in zip(kinds, cnts):
                        T19 += k[:n]
                    yield T13, z, T19, (a, b, zt)


if __name__ == '__main__':
    n = 0
    hist = {}
    params = set()
    for T13, z, T19, lab in configs():
        total, par = count_config(T13, z, T19, check_pairs=(n % 7 == 0))
        hist[total] = hist.get(total, 0) + 1
        params.add(par)
        n += 1
    top = sorted(hist.items(), reverse=True)
    print('configurations (a, b; type of z; T_19 by kind): %d; the formula holds in every one (ASSERTED); pairwise intersections as the text says in every 7th (ASSERTED)' % n)
    print('counts from the top:', top[:8], '; the least:', min(hist))
    print('values of (a, b, h, [S_3 in T_19]) met:', len(params))
    # random configurations without any labelling by type
    rnd = random.Random(23)
    others = S[7] + [Y] + S11
    m = 0
    for _ in range(1500):
        T13 = S[3] + S[5] + rnd.sample(others, 5)
        z = rnd.choice(others)
        T19 = rnd.sample(range(M), 5)
        count_config(T13, z, T19, check_pairs=True)
        m += 1
    print('random configurations (T_13, z, T_19 drawn as sets, no types): %d; formula and all pairwise intersections ASSERTED' % m)
