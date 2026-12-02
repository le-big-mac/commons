"""Role R1644, test run (g): the main placement ((8,4,4,4,4) at 5, Y u Z the class of eight; the best multiset's
3-parts and residues modulo 5) with OTHER structures at 7: B one full group at 7 with one of N24's four lists
(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2) or with (8,6,2^5), (10,4,2^5), (12,2^6), the
two classes of four laid on the classes of 7 in even numbers (4, or 2 and 2), the elements of C at random.
ASSERTED by cnt1644.analyse: Lemma E7 (512; weight at most 4) and, for the four lists, Remark T7 (trade at most 2312).
usage: run_g.py seed"""
import sys, random
import cnt1644
rnd = random.Random(int(sys.argv[1]))
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C0 = [x for x in X for _ in (0, 1)]; Y0 = [3646] * 4; Z0 = [8021] * 4
LISTS = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
ncase = 0; best = {}
for t7 in LISTS:
    for rep in range(8):
        # even placements of Y and Z on the classes of 7
        for attempt in range(1000):
            def lay():
                if rnd.random() < 0.5:
                    k = rnd.randrange(7); return [k] * 4
                k1, k2 = rnd.sample(range(7), 2); return [k1, k1, k2, k2]
            y7, z7 = lay(), lay()
            left = list(t7)
            for k in y7 + z7: left[k] -= 1
            if min(left) >= 0: break
        else: continue
        c7 = [k for k in range(7) for _ in range(left[k])]
        if rep % 2: rnd.shuffle(c7)
        f = lambda b, r: crt([b % 1215, r], [1215, 7])
        C = [f(b, r) for b, r in zip(C0, c7)]; Y = [f(b, r) for b, r in zip(Y0, y7)]; Z = [f(b, r) for b, r in zip(Z0, z7)]
        r = cnt1644.analyse(8505, C, Y, Z, 'g', verbose=False)
        assert r['main']
        ncase += 1
        print('7:%s y7=%s z7=%s %s: outside sum 0 %d = %d + %d + %d + %d; S\' outside N\' not pure on both sides %d; |A(B)| %d; together %d; four full groups: %s; largest number of signings for one eta of sum +-14: %s' % (
            str(t7).replace(' ', ''), y7, z7, 'C shuffled' if rep % 2 else 'C in order', r['outside'], r['E'], r['S'], r['IIIo'], r['Np'], r['S'] - r['S_PP'], r['AB'], r['trade'], r['four'], r.get('maxw14A')), flush=True)
        key = t7
        if r['trade'] > best.get(key, (-1,))[0]: best[key] = (r['trade'], r['S'] - r['S_PP'], r['AB'], r['outside'])
print('run (g): %d multisets, every assertion passed' % ncase)
for k in LISTS:
    if k in best: print('   %s: largest (S\' outside N\' not pure on both sides) + |A(B)| met: %d = %d + %d (outside sum 0: %d)' % ((str(k).replace(' ', ''),) + best[k]))
