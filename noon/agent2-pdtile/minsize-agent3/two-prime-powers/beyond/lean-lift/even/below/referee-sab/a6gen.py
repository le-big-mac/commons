# a6gen.py -- referee: Lemma A6 as stated (any d > 1, any m), also for one prime and for three primes,
# with three kinds of independent sets in EVERY cell; counts from the definition (ndcount.bad_arrays).
import sys, random
from fractions import Fraction as F
from ndcount import bad_arrays, structure, gvecs, primes_of, divisors, c_
from rkcheck import rank_exact

def indep_greedy(order, gv):
    S = []
    for y in order:
        if rank_exact([gv[z] for z in S + [y]]) == len(S) + 1:
            S.append(y)
    return S

def test(B, n, rnd, stats):
    m = len(B)
    bad = bad_arrays(B, n)
    for d in divisors(n):
        if d == 1:
            continue
        badd = 2 * int(bad[d].sum())
        st = structure(B, n, d)
        gv = gvecs(st['g'])
        b1 = F(2 ** m); b2 = F(2 ** m); b3 = F(2 ** m)
        for cc, pl in st['cells'].items():
            O = sorted(pl)
            rk = rank_exact([gv[y] for y in O])
            S1 = indep_greedy(sorted(O, key=lambda y: -pl[y]), gv)
            S2 = indep_greedy(sorted(O, key=lambda y: pl[y]), gv)
            assert len(S1) == rk and len(S2) == rk
            o3 = O[:]; rnd.shuffle(o3)
            S3 = indep_greedy(o3, gv)
            S3 = S3[:rnd.randint(0, len(S3))]
            for y in S1:
                b1 *= c_(pl[y])
            for y in S2:
                b2 *= c_(pl[y])
            b3 *= F(1, 2 ** (rk - len(S3)))
            for y in S3:
                b3 *= c_(pl[y])
        key = (len(primes_of(d)),)
        s = stats.setdefault(key, dict(cases=0, pos=0, r1=F(0), r2=F(0), r3=F(0)))
        s['cases'] += 1
        if badd:
            s['pos'] += 1
        assert badd <= b1 and badd <= b2 and badd <= b3, ('A6 FAILS', B, n, d, badd, b1, b2, b3)
        s['r1'] = max(s['r1'], F(badd) / b1)
        s['r2'] = max(s['r2'], F(badd) / b2)
        s['r3'] = max(s['r3'], F(badd) / b3)

if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[1]))
    stats = {}
    nm = 0
    for n, ms, cnt in [(9, range(4, 13), 40), (15, range(4, 15), 60), (21, range(6, 15), 40), (25, range(5, 15), 40),
                       (35, range(8, 15), 30), (45, range(6, 14), 40), (75, range(6, 14), 30), (105, range(8, 14), 40)]:
        for m in ms:
            for t in range(cnt):
                sup = rnd.sample(range(n), rnd.randint(2, min(n, 9)))
                if t % 3 == 0:
                    # support inside the union of the subgroups, where relations live
                    cand = sorted({(n // p) * i % n for p in primes_of(n) for i in range(p)})
                    sup = rnd.sample(cand, rnd.randint(2, min(len(cand), 10)))
                B = [rnd.choice(sup) for _ in range(m)]
                if t % 2:
                    sh = rnd.randrange(n)
                    B = [(b + sh) % n for b in B]
                test(B, n, rnd, stats)
                nm += 1
    # designed: one element in each nonzero class of the subgroups of orders 3, 5, 7 on Z_105, and heavier
    base = [35, 70] + [21 * i for i in range(1, 5)] + [15 * i for i in range(1, 7)]
    for extra in ([], [0], [0, 0], [35, 35], [21, 21], [0, 15]):
        test(base + extra, 105, rnd, stats)
        nm += 1
    print('multisets:', nm)
    print('primes of d | pairs (B, d) | with a signing bad at d | max bad/bound: basis by largest | basis by smallest | random independent sets')
    for key in sorted(stats):
        s = stats[key]
        print('%d | %d | %d | %.4f | %.4f | %.4f' % (key[0], s['cases'], s['pos'], float(s['r1']), float(s['r2']), float(s['r3'])))
    print('ASSERTED: #bad at d <= the bound of Lemma A6 for each of the three choices, every pair (B, d)')
