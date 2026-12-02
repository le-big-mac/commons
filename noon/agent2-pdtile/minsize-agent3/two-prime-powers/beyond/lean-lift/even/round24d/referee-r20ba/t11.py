"""Second look, the trade: the class of Z20's Fact 8 (a) with two pairs, named multisets and a family.
usage: t11.py named | t11.py fam SEED SECONDS"""
import sys, time
from collections import Counter
import numpy as np
import refcount as rc, refframe as rf, trade2 as tr

t0 = time.time()
CZ = tr.CZ
cnt7 = Counter(x % 7 for x in CZ)
twos = sorted(v for v in cnt7 if cnt7[v] == 2)
fours = sorted(v for v in cnt7 if cnt7[v] == 4)
miss = [v for v in range(5) if all(x % 5 != v for x in CZ)][0]


def run(name, C, P, Pp, n):
    r = rf.analyse(C, P, Pp, n, lev5=1)
    info = tr.check(C, P, Pp, n, r)
    print('%s | n=%d %s | Z(C)=%d AB=%d g prime to 7: %s | row: %s | bound %s%s | B7=%s C7=%s | B=%s' % (
        name, n, rf.line(r), info['nZ'], r['AB'], info['ng'], info['row'], info['bound'],
        (' EQUAL' if info['bound'] == r['out'] else ''), tr.sizes(C + P + Pp, 7), tr.sizes(C, 7), C + P + Pp), flush=True)
    return r, info


if sys.argv[1] == 'named':
    REC = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
    cl = sorted(rf.classes5(REC, 3).values(), key=lambda v: -len(v))
    C, P, Pp = [REC[k] for k in cl[0]], [REC[k] for k in cl[1]], [REC[k] for k in cl[2]]
    r, info = run('the record', C, P, Pp, 467775)
    assert r['out'] == 501954
    # Remark R24' (6): P u P' is the class of four of B modulo 11
    c11 = Counter(x % 11 for x in REC)
    assert sorted(c11.values(), reverse=True) == [4] + [2] * 10 and len(set(x % 11 for x in P + Pp)) == 1 and c11[P[0] % 11] == 4
    for name, p7, exp in (('row 1: the pairs on two classes of two', (twos[0], twos[0], twos[1], twos[1]), 501450),
                          ('row 2: on a class of four and a class of two', (fours[0], fours[0], twos[0], twos[0]), 501322),
                          ('row 3: on two classes of four', (fours[0], fours[0], fours[1], fours[1]), 501202),
                          ('row 4: both on one class of two', (twos[0],) * 4, 501578),
                          ('row 5: both on one class of four', (fours[0],) * 4, 501418),
                          ('both pairs over the same two classes of two', (twos[0], twos[1], twos[0], twos[1]), 501442),
                          ('P over two classes of two, P\' on a class of four', (twos[0], twos[1], fours[0], fours[0]), 499394)):
        C, P, Pp, n = tr.fact8(p7)
        r, info = run(name, C, P, Pp, n)
        assert r['out'] == exp, (name, r['out'], exp)
    print('ALL ASSERTIONS HELD on the record and 7 named multisets; the seven counts are the author\'s; %.0f s' % (time.time() - t0))
else:
    seed, secs = int(sys.argv[2]), float(sys.argv[3])
    rng = np.random.default_rng(seed)
    # the 3-split of C for re-laying the residues modulo 7 by the lists of FORM
    j = 1
    while len(set((3 * (x % 81)) % 3 ** j for x in CZ)) == 1:
        j += 1
    kcl = sorted(rf.classes5([3 * (x % 81) for x in CZ], 3 ** j).values(), key=lambda v: -len(v))
    assert [len(v) for v in kcl] == [8, 6, 6]
    NL = [(2, 2, 2, 2, 0, 0, 0), (2, 2, 2, 1, 1, 0, 0), (2, 2, 1, 1, 1, 1, 0), (2, 1, 1, 1, 1, 1, 1)]
    cnt = 0
    by = {}
    while time.time() - t0 < secs:
        mode = cnt % 8
        r7C = None
        if mode in (5, 6):          # another laying of FORM(1): K_8 with multiplicities n, K_6 and K_6' the complements
            nl = NL[int(rng.integers(4))] if mode == 6 else NL[0]
            perm = [int(x) for x in rng.permutation(7)]
            k8 = [perm[q] for q in range(7) for _ in range(nl[q])]
            k6 = [perm[q] for q in range(7) for _ in range(2 - nl[q])]
            r7C = [None] * 20
            for pos, v in zip(kcl[0], rng.permutation(k8)):
                r7C[pos] = int(v)
            for kc in kcl[1:]:
                for pos, v in zip(kc, rng.permutation(k6)):
                    r7C[pos] = int(v)
        if mode in (0, 1, 2, 5, 6):    # each pair inside one class modulo 7
            a, b = int(rng.integers(7)), int(rng.integers(7))
            if mode == 1:
                b = a
            p7 = (a, a, b, b)
        elif mode == 3:                # both pairs over the same two classes
            a, b = [int(x) for x in rng.choice(7, size=2, replace=False)]
            p7 = (a, b, a, b)
        else:                          # free
            p7 = tuple(int(x) for x in rng.integers(7, size=4))
        p243 = (1, 1, 2, 2)
        if rng.integers(6) == 0:
            p243 = (1, 1 + 3 * int(rng.integers(1, 81)), 2, 2)
        p25 = tuple(miss + 5 * int(rng.integers(5)) for _ in range(4)) if rng.integers(3) == 0 else None
        with11 = bool(rng.integers(4) > 0)
        p11 = (0, 0, 0, 0) if rng.integers(4) > 0 else tuple(int(x) for x in rng.integers(11, size=4))
        C, P, Pp, n = tr.fact8(p7, p243=p243, with11=with11, p25=p25, r7C=r7C, p11=p11)
        r, info = run('mode %d' % mode, C, P, Pp, n)
        cnt += 1
        key = info['row'] if info['row'] else ('Z(C) <= 31848' if r['placement'] == 'alpha' else r['placement'])
        b = by.setdefault(key, dict(n=0, out=0, bound=0, eq=0, S=0, AB=0))
        b['n'] += 1; b['out'] = max(b['out'], r['out']); b['S'] = max(b['S'], r['S']); b['AB'] = max(b['AB'], r['AB'])
        if info['bound']:
            b['bound'] = max(b['bound'], info['bound']); b['eq'] += int(info['bound'] == r['out'])
    for key, b in sorted(by.items()):
        print('SUMMARY %s: multisets %d; largest count %d; largest bound of the row %d; equal to the bound: %d; largest |S| %d; largest |A(B)| %d' % (key, b['n'], b['out'], b['bound'], b['eq'], b['S'], b['AB']))
    print('ALL ASSERTIONS HELD on %d multisets (seed %d); %.0f s' % (cnt, seed, time.time() - t0))
