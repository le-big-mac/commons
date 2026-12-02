# Referee: a built family for Lemma L195 and Remark L195' (cosets of three at the top level of 3, pairs, cosets of five),
# to meet the kinds (II) and (III) of the class of five and the pairs "N with N"; every multiset through t21.check195.
import sys, time, random
import t21
from t21 import check195, crt

def build(a, K, C):
    n = 3 ** a * 5
    return [crt([r3 % 3 ** a, r5], [3 ** a, 5]) for (r3, r5) in C + K], n

def run(seed, secs):
    rnd = random.Random(seed)
    t0 = time.time()
    res = []
    while time.time() - t0 < secs:
        a = rnd.choice([4, 4, 5])
        top = 3 ** (a - 1)
        coset3 = lambda t, r5: [(t + k * top, r5) for k in range(3)]
        pair = lambda t, r5: [(t, r5)] * 2
        coset5 = lambda t: [(t, k) for k in range(5)]
        kk = rnd.choice('AABBC')
        if kk == 'A':
            L = rnd.randrange(2, a)
            K = coset3(1, 0) + pair(1 + 3 ** (L - 1), 0)
        elif kk == 'B':
            L = rnd.randrange(2, a + 1)
            K = [(1, 0)] * 3 + [(1 + 3 ** (L - 1), 0), (1 + 2 * 3 ** (L - 1), 0)]
        else:
            K = coset5(1)
        cc = rnd.choice('1223344')
        bases = [0, 3, 6, 9, 18]
        if cc == '1':
            L = rnd.randrange(2, a + 1)
            C = [(0, 0)] * 17 + [(3 ** (L - 1), 0), (2 * 3 ** (L - 1), 0)]
        elif cc == '2':
            C = []
            for _ in range(5):
                C += coset3(rnd.choice(bases), 0)
            for _ in range(2):
                C += pair(rnd.choice(bases), 0)
        elif cc == '3':
            C = []
            for _ in range(3):
                C += coset5(rnd.choice(bases))
            for _ in range(2):
                C += pair(rnd.choice(bases), rnd.randrange(5))
        else:
            L = rnd.randrange(2, a + 1)
            C = [(0, 0)] * 13 + [(3 ** (L - 1), 0)] * 3 + [(2 * 3 ** (L - 1), 0)] * 3
        B, n = build(a, K, C)
        r = check195(B, n)
        if r is not None:
            r['kinds'] = kk + cc
            res.append(r)
    return res

if __name__ == '__main__':
    t0 = time.time()
    res = run(int(sys.argv[1]), float(sys.argv[2]))
    print('built family for L195, seed', sys.argv[1], ':', len(res), 'multisets with first split (19,5) in %.0f seconds' % (time.time() - t0))
    print('  with III outside F_0 > 0:', sum(1 for r in res if r['IIIF'] > 0), '; with III° smaller than III outside F_0 (pairs "N with N" met):',
          sum(1 for r in res if r['IIIo'] < r['IIIF']), '; with III° > 0:', sum(1 for r in res if r['IIIo'] > 0))
    by = {}
    for r in res:
        if r['IIIF'] > 0:
            k = (r['sK'], 'jK<jC' if r['jK'] < r['jC'] else 'jK=jC' if r['jK'] == r['jC'] else 'jK>jC', 'C (17,1,1)' if r['sC'] == (17, 1, 1) else 'C other')
            cur = by.get(k, (0, 0, 0))
            by[k] = (cur[0] + 1, max(cur[1], r['IIIF']), r['cap'])
    for k in sorted(by):
        print('   case', k, ': multisets with III outside F_0 > 0:', by[k][0], '; largest', by[k][1], '; the number of the case', by[k][2])
    print('  largest:', max(res, key=lambda r: r['IIIF']))
    print('  largest III° among those with pairs "N with N":', max((r for r in res if r['IIIo'] < r['IIIF']), key=lambda r: r['IIIo'], default=None))
    print('failures:', len(t21.fails), '; %.0f s' % (time.time() - t0))
