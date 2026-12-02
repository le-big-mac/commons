"""Z20, test of Proposition 4 (the kind 5 at the split level: at most 72, with its shape), of Proposition 5 (the kind E:
at most II_row) and of the sums of Lemma A and the Facts, on multisets C of twenty elements under H with i = 1, on
Z_n, n = 3 * pk * other (pk = 25 or 125; other = 1, 7, 11 or 13), with three classes modulo 3 of the sizes of a row.
Since 9 does not divide n, every witness is at the split level: Z(C) = E(C) u (S'(C) n Z_II(C)).  Exact (zcnt: all 2^20
signings at every divisor).  For every multiset the program ASSERTS:
  every signing of Z(C) with class sums not all equal has every difference of two class sums in the allowed set of the pair;
  those with all differences in {0, 10, -10} (kind 5) number at most 72, exactly two class sums are equal, the third class
     holds four elements of each of the two classes of six modulo 5 with the sign -w, the two others one each with the sign w;
  the others (kind E) number at most II_row (iitab.ii_row);  |Z(C)| = E(row) + s_C.
This is test_b.py with two more assertions for the signings of the kind 5: the three parts of F and of F' have equal sums,
and their number is at most 2 m(F) m(F').   test_b3.py: with three more assertions for the statements added after the reports (see patch_b3.py).   usage: test_b3.py SEED SECONDS"""
import sys, time, random
import numpy as np
import zcnt, iitab
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed)
S = zcnt.Signings(20)
ROWS = [k for k, _, _ in iitab.ROWS]
IIROW = {k: iitab.ii_row(k)[0] for k in ROWS}
EROW = {k: iitab.E(k) for k in ROWS}
BITS = (1 - 2 * ((np.arange(1 << 20)[:, None] >> np.arange(20)) & 1)).astype(np.int8)

def build(k):
    """returns (cls3, r5 (residue modulo pk), pk, rother, other, tag)"""
    pk = rng.choice((25, 25, 25, 125)); other = rng.choice((1, 7, 7, 7, 7, 11, 13))
    # elements 0..5: D (class 0 modulo 5), 6..11: D' (class 1), 12..15: F (class 2), 16..19: F' (class 3)
    c5 = [0] * 6 + [1] * 6 + [2] * 4 + [3] * 4
    lift = (lambda c, s: c + 5 * s) if pk == 25 else rng.choice(((lambda c, s: c + 5 * s), (lambda c, s: c + 5 * 2 + 25 * s)))
    r5 = [lift(0, s) for s in (0, 0, 1, 2, 3, 4)] + [lift(1, s) for s in (0, 0, 1, 2, 3, 4)]
    for c in (2, 3):
        w = rng.choice(('same', 'same', 'pairs', 'random'))
        st = [rng.randrange(5)] * 4 if w == 'same' else [0, 0, 1, 1] if w == 'pairs' else [rng.randrange(5) for _ in range(4)]
        r5 += [c + 5 * s for s in st]
    # classes modulo 3: template of the kind 5: the eight single elements in a class of at least eight
    big = rng.choice([t for t in range(3) if k[t] >= 8]); o1, o2 = [t for t in range(3) if t != big]
    cls3 = [None] * 20
    for x in (2, 3, 4, 5, 8, 9, 10, 11): cls3[x] = big
    cls3[0], cls3[6], cls3[1], cls3[7] = o1, o1, o2, o2
    cap = {big: k[big] - 8, o1: k[o1] - 2, o2: k[o2] - 2}
    rest = list(range(12, 20))
    if rng.random() < 0.5: rng.shuffle(rest)
    order = [o1, o2, big]; rng.shuffle(order)
    for x in rest:
        for t in order:
            if cap[t] > 0: cls3[x] = t; cap[t] -= 1; break
    tag = 'template'
    # perturbations
    if rng.random() < 0.6:
        tag = 'perturbed'
        for _ in range(rng.choice((1, 1, 2, 3))):
            if rng.random() < 0.5:
                a, b = rng.sample(range(20), 2); cls3[a], cls3[b] = cls3[b], cls3[a]
            else:
                a = rng.randrange(20); r5[a] = r5[a] % 5 + 5 * rng.randrange(pk // 5)
    # residues modulo the other prime
    if other == 1: ro = [0] * 20
    else:
        w = rng.choice(('zero', 'E', 'E', 'pairs', 'random'))
        ro = [0] * 20
        if w == 'E':
            members = {t: [x for x in range(20) if cls3[x] == t] for t in range(3)}
            for t in range(3): rng.shuffle(members[t])
            big2 = max(range(3), key=lambda t: k[t]); sm = [t for t in range(3) if t != big2]
            if other == 7:
                # the largest class in pairs of classes 0.., each smaller class in pairs on the classes that are left (or on 0, 0)
                kb = k[big2]; nb = kb // 2
                for idx, x in enumerate(members[big2]): ro[x] = (idx // 2) % 7
                for t in sm:
                    if k[t] == 2: 
                        for x in members[t]: ro[x] = 0
                    else:
                        free = [q for q in range(7) if q >= nb] or [0, 1]
                        if rng.random() < 0.5: free = [0, 1] + free
                        for idx, x in enumerate(members[t]): ro[x] = free[(idx // 2) % len(free)]
            else:
                # 11 or 13: the largest class as single elements, a smaller class together
                for idx, x in enumerate(members[big2]): ro[x] = (1 + idx) % other
                for t in sm:
                    for x in members[t]: ro[x] = 0
            tag += '+E%d' % other
        elif w == 'pairs':
            ro = [(t // 2) % other for t in range(20)]; rng.shuffle(ro); tag += '+pairs%d' % other
        elif w == 'random':
            ro = [rng.randrange(other) for _ in range(20)]; tag += '+random%d' % other
    return cls3, r5, pk, ro, other, tag

STAT = dict(multisets=0, notlive7=0, notlive7_with11or13=0, maxNp=0, withNp=0, E_with_live7=0)
def test(k, cls3, r5, pk, ro, other):
    ks = tuple(sorted(k, reverse=True)); n = 3 * pk * other
    C = [zcnt.crt([a, b, c], [3, pk, other]) for a, b, c in zip(cls3, r5, ro)]
    res = zcnt.analyse(C, n, S, want_sets=True)
    Z = np.flatnonzero(res['sets']['Z'])
    sg = BITS[Z].astype(np.int16)
    a = np.stack([sg[:, [x for x in range(20) if cls3[x] == t]].sum(axis=1) for t in range(3)], axis=1)
    eq = (a[:, 0] == a[:, 1]) & (a[:, 1] == a[:, 2])
    assert int(eq.sum()) == EROW[ks], (C, n, int(eq.sum()))
    sp = a[~eq]; sgp = sg[~eq]
    n5 = nE = 0
    Dset = list(range(0, 6)); D1set = list(range(6, 12))
    for row, e in zip(sp, sgp):
        kind5 = True
        for s in range(3):
            for t in range(s + 1, 3):
                dlt = int(row[s] - row[t])
                assert dlt in iitab.allowed(k[s] + k[t]), (C, n, row)
                if dlt in iitab.SE(k[s] + k[t]): kind5 = False
        if kind5:
            n5 += 1
            vals = [int(v) for v in row]
            odd = [t for t in range(3) if vals.count(vals[t]) == 1]
            assert len(odd) == 1, (C, n, row)
            t3 = odd[0]; t1 = [t for t in range(3) if t != t3][0]
            w = (vals[t1] - vals[t3]) // 10
            assert abs(w) == 1
            for G in (Dset, D1set):
                assert sum(1 for x in G if cls3[x] == t3) == 4 and all(sum(1 for x in G if cls3[x] == t) == 1 for t in range(3) if t != t3), (C, n, row)
                assert all(e[x] == (-w if cls3[x] == t3 else w) for x in G), (C, n, row)
            for Fset in (list(range(12, 16)), list(range(16, 20))):
                ps = [sum(int(e[x]) for x in Fset if cls3[x] == t) for t in range(3)]
                assert ps[0] == ps[1] == ps[2], (C, n, row)
        else: nE += 1
    def mF(Fset):
        cnt = sorted(sum(1 for x in Fset if cls3[x] == t) for t in range(3))
        return 6 if cnt == [0, 0, 4] else 4 if cnt == [0, 2, 2] else 0
    assert n5 <= 2 * mF(range(12, 16)) * mF(range(16, 20)), (C, n, n5)
    assert n5 <= 72 and nE <= IIROW[ks], (C, n, n5, nE)
    assert res['Z'] == EROW[ks] + n5 + nE
    if ks in ((14, 4, 2), (12, 4, 4), (10, 6, 4), (8, 8, 4)): assert n5 <= 48, (C, n, n5)                      # (a)
    live7 = other == 7 and len(set(x % 7 for x in C)) == 7
    if not live7: assert nE == 0, (C, n, nE)                                                                # (b)
    bad = res['sets']['bad']; ek = np.zeros(1 << 20, dtype=bool)
    for d in bad:
        if d > 1 and d % 3 and d % 5: ek |= bad[d]
    assert res['Np'] <= 128 and not (res['sets']['Np'] & ~ek).any(), (C, n, res['Np'])                    # (c)
    STAT['multisets'] += 1; STAT['notlive7'] += not live7; STAT['notlive7_with11or13'] += (not live7) and other in (11, 13)
    STAT['maxNp'] = max(STAT['maxNp'], res['Np']); STAT['withNp'] += res['Np'] > 0; STAT['E_with_live7'] += live7 and nE > 0
    return n5, nE, C, n

t0 = time.time(); stats = {k: dict(multisets=0, with5=0, withE=0, max5=0, maxE=0, maxs=0, best=None) for k in ROWS}
it = 0
while time.time() - t0 < secs:
    k = ROWS[it % len(ROWS)] if rng.random() < 0.6 else rng.choice(((8, 6, 6), (16, 2, 2)))
    it += 1
    k = tuple(rng.sample(k, 3))            # the order of the classes at random
    cls3, r5, pk, ro, other, tag = build(k)
    n5, nE, C, n = test(k, cls3, r5, pk, ro, other)
    key = tuple(sorted(k, reverse=True)); st = stats[key]
    st['multisets'] += 1; st['with5'] += n5 > 0; st['withE'] += nE > 0
    st['max5'] = max(st['max5'], n5); st['maxE'] = max(st['maxE'], nE)
    if n5 + nE > st['maxs'] or st['best'] is None: st['maxs'] = n5 + nE; st['best'] = (sorted(C), n, tag)
print('seed %d, %d s, %d multisets; all assertions held' % (seed, time.time() - t0, it))
print('  added assertions held in every multiset: (a) kind 5 at most 48 in the rows (14,4,2), (12,4,4), (10,6,4), (8,8,4); (b) no kind E without a live level of 7; (c) N\'(C) all of the kind E and at most 128: %s' % STAT)
for k in ROWS:
    st = stats[k]
    print('  row %s: multisets %d, with kind 5: %d, with kind E: %d; largest kind 5: %d (bound 72); largest kind E: %d (bound %d); largest s_C: %d, at %s' % (k, st['multisets'], st['with5'], st['withE'], st['max5'], st['maxE'], IIROW[k], st['maxs'], st['best']))
