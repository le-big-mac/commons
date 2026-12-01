# COUNTS-A: a designed family for Tool 2''' (N7), c >= 1: a full group of 7 (level 1, Z_35) without a single element,
# residues modulo 5 chosen class by class so that many signings are bad at 35:
#   mode zero: every class of 7 is by itself bad at 5 (all slices 0; pairs with two different signs);
#   mode two:  every subclass of two sits on the residues {a, b} and has both signs v; every other class T is such
#              that T with two elements on a, b of sign -v has five equal sums.
# All the assertions of ca_tests.check are made for every multiset.
# usage: ca_tests_d.py SEED SECONDS
import sys, time, random
from ca_tests import check, Stats, tree, crt_build, NS7, LEV7, rand_partition


def odd5(s, rnd):
    p = [1] * 5
    for _ in range((s - 5) // 2):
        p[rnd.randrange(5)] += 2
    return p


def gen_k(rnd):
    """first live level 2 with the full group (2^7) or (4,2^6); the other 9 or 7 elements in ONE class modulo 49 that
    is a full group at level 3 (the two structures of T23's list that the families of ca_tests do not build)."""
    n = rnd.choice([343, 1715])
    if rnd.random() < 0.5:
        g, k, sub = [2] * 7, 9, rnd.choice([[3, 1, 1, 1, 1, 1, 1], [2, 2, 1, 1, 1, 1, 1]])
    else:
        g, k, sub = [4] + [2] * 6, 7, [1] * 7
    spec = ([sum(g), k], [(g, [None] * 7), ([k], [(sub, [None] * 7)])])
    res = {343: tree(7, 3, 23, rnd, spec)}
    if n % 5 == 0:
        u = rnd.random()
        if u < 0.4:
            res[5] = [0] * 23
        else:
            r5 = []
            for s in g + [k]:
                x = rnd.randrange(5)
                r5 += [x] * s if rnd.random() < 0.8 else [rnd.randrange(5) for _ in range(s)]
            res[5] = r5
    return crt_build(n, res), n, 'lev7K'


def gen_d(rnd):
    if rnd.random() < 0.25:
        return gen_k(rnd)
    n = 35
    shape = list(rnd.choice(NS7 + LEV7)) if rnd.random() < 0.7 else rand_partition(23, 7, rnd, minpart=2, exact=7)
    if 1 in shape:
        shape = [4, 4, 4, 4, 3, 2, 2]
    r7 = tree(7, 1, 23, rnd, (shape, [None] * 7))
    mode = rnd.choice(['zero', 'two', 'two'])
    dig = rnd.sample(range(5), 5)
    r5 = []
    if mode == 'zero':
        for s in shape:
            if s % 2 == 0:
                k = rnd.choice([1, 1, 2]) if s >= 4 else 1
                if k == 1:
                    r5 += [rnd.choice(dig)] * s
                else:
                    a = 2 * rnd.randint(1, s // 2 - 1)
                    x, y = rnd.sample(dig, 2)
                    r5 += [x] * a + [y] * (s - a)
            elif s >= 5:
                for d_, c in zip(dig, odd5(s, rnd)):
                    r5 += [d_] * c
            else:
                r5 += [rnd.choice(dig)] * s
    else:
        a, b, c, d, e = dig
        for s in shape:
            if s == 2:
                r5 += [a, b]
            elif s % 2 == 0:
                al = 2 * rnd.randint(0, s // 2 - 1) + 1
                r5 += [a] * al + [b] * (s - al)
            else:
                al = 2 * rnd.randint(0, (s - 3) // 2)
                r5 += [c, d, e] + [a] * al + [b] * (s - 3 - al)
    assert len(r5) == 23
    return crt_build(n, {7: r7, 5: r5}), n, mode


def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rnd = random.Random(seed)
    st = Stats()
    t0 = time.time()
    while time.time() - t0 < secs:
        B, n, mode = gen_d(rnd)
        check(B, n, st, 'ns7d-' + mode)
    print('seed %d, %.0f s, family ns7d: multisets of twenty-three elements counted exactly: %d; no assertion failed'
          % (seed, time.time() - t0, st.nmult))
    print('by kind:')
    for k in sorted(st.kind):
        print('   %s: %d' % (k, st.kind[k]))
    print('the largest met (lines with 0 left out):')
    nzero = 0
    for k in sorted(st.mx):
        v, extra = st.mx[k]
        if v == 0:
            nzero += 1
            continue
        print('   %s: %d%s' % (k, v, ('   ' + str(extra)) if extra is not None and 'outside' not in k else ''))
    print('   (lines with 0: %d)' % nzero)


main()
