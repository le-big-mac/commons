# COUNTS-A: the step of Theorem O23 (O3) "heavy at 5, not heavy at 7, the first live level of 7 not ((15,3,1^5); 0):
# |N_7(B)| <= 34320", asserted on multisets heavy at 5 with all kinds of trees at 7 (and all assertions of ca_tests.check).
# usage: ca_tests_o3.py SEED SECONDS
import sys, time, random
import numpy as np
from ca_count import divisors, factor, live_levels
from ca_tests import check, Stats, tree, crt_build, NS7, LEV7, rand_partition, rand_spec, heavy, groups_at, gen


def gen_h5any(rnd):
    n = rnd.choice([35, 35, 245, 175, 1225])
    f = factor(n)
    A7, A5 = f[7], f[5]
    u = rnd.random()
    if u < 0.35:
        sh = list(rnd.choice(NS7 + LEV7))
        if 1 in sh:
            sh = [5, 3, 3, 3, 3, 3, 3]
        subs = [(rand_partition(s, 7, rnd, exact=7), [None] * 7) if (s >= 7 and A7 == 2 and rnd.random() < 0.8) else None
                for s in sh]
        r7 = tree(7, A7, 23, rnd, (sh, subs))
    elif u < 0.6:
        while True:
            sh = rand_partition(23, 7, rnd, exact=7)
            if 1 in sh:
                break
        r7 = tree(7, A7, 23, rnd, (sh, [None] * 7)) if A7 == 1 or rnd.random() < 0.5 else \
            tree(7, 2, 23, rnd, ([23], [(sh, [None] * 7)]))
    else:
        r7 = tree(7, A7, 23, rnd, rand_spec(7, A7, 23, rnd, 0.9))
    # heavy at 5: S_5 four random indices, or four inside one class of 7 (the first indices of the tree order)
    idx = list(range(23))
    if rnd.random() < 0.5:
        k = rnd.randrange(0, 20)
        S5 = idx[k:k + 4]
    else:
        S5 = rnd.sample(idx, 4)
    dig = rnd.sample(range(5), 5)
    r5 = [dig[0]] * 23
    for t, j in enumerate(S5):
        r5[j] = dig[t + 1]
    if A5 == 2:
        r5 = [3 + 5 * x for x in r5] if rnd.random() < 0.5 else [x + 5 * rnd.choice([0, 0, 1]) for x in r5]
    return crt_build(n, {7 ** A7: r7, 5 ** A5: r5}), n


def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rnd = random.Random(seed)
    st = Stats()
    t0 = time.time()
    n_o3 = 0
    n_153 = 0
    mx = (0, None)
    shapes = {}
    while time.time() - t0 < secs:
        u = rnd.random()
        if u < 0.6:
            B, n = gen_h5any(rnd)
            fam = 'h5any'
        else:
            fam = rnd.choice(['c23a', 'near7', 'b5'])
            B, n = gen(fam, rnd)
        C = check(B, n, st, fam)
        f = factor(n)
        if 7 not in f or 5 not in f:
            continue
        h5, h7 = heavy(B, 5, n), heavy(B, 7, n)
        if not h5 or h7:
            continue
        live = {p: live_levels(B, p, n) for p in f}
        es = [e for e in divisors(n) if e % 3 and e > 1 and max(factor(e)) == 7
              and all(a in live[p] for p, a in factor(e).items())]
        n7 = 2 * int(C.badmask(es).sum())
        is153 = False
        key = 'no live level of 7'
        if live[7]:
            l = live[7][0]
            g = groups_at(B, 7, l)
            fulls = [tuple(sorted((len(c) for c in cls.values()), reverse=True)) for cls in g.values() if len(cls) == 7]
            is153 = len(g) == 1 and fulls[0] == (15, 3, 1, 1, 1, 1, 1)
            key = (tuple(fulls), 23 - sum(sum(x) for x in fulls))
        if is153:
            n_153 += 1
            assert n7 == 38610
        else:
            n_o3 += 1
            assert n7 <= 34320, ('(O3): N_7 above 34320', n7, B, n)
            if key not in shapes or n7 > shapes[key]:
                shapes[key] = n7
            if n7 > mx[0]:
                mx = (n7, (n, key, sorted(B)))
    print('seed %d, %.0f s: multisets counted exactly: %d (by family: %s); no assertion failed'
          % (seed, time.time() - t0, st.nmult, {k: v for k, v in st.kind.items() if k.startswith('family')}))
    print('heavy at 5, not heavy at 7: with ((15,3,1^5); 0) at the first live level of 7: %d (N_7 = 38610 asserted); '
          'with another structure or no live level: %d (N_7 <= 34320 asserted); different structures of the first live '
          'level among these: %d' % (n_153, n_o3, len(shapes)))
    print('the largest N_7 met among the latter:', mx)
    top = sorted(shapes.items(), key=lambda kv: -kv[1])[:8]
    print('the eight largest N_7 by structure (full groups of the first live level, R):', top)
    print('kinds:', {k: v for k, v in sorted(st.kind.items()) if not k.startswith('modulus') and not k.startswith('family')})


main()
