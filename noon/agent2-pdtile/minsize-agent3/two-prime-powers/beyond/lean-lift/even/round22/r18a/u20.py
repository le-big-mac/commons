"""R18a: Fact E20+ , Lemma U20 and Lemma V20 against exact counts on multisets of twenty elements, moduli prime to 3.
For every multiset A: the sets of signings bad at each divisor (exactn, exact), N'(A), the minimal bad divisors M(eta).
ASSERTS for every multiset:
 (E20+)  every eta outside F_0 has at most one minimal member among the divisors PRIME TO 15 at which it is bad
         (so one of them divides all the others);
 (U20 b) every eta of Exc(A) (at least two minimal members) has a minimal member with a prime >= 11; |Exc(A)| <= 120;
         and a signing whose minimal members have only the primes 5 and 7 has exactly one;
 (U20 c) if A is one full group at a level of 5 with sizes (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2): Exc(A) is empty;
         with (4,4,4,4,4): Exc(A) holds at most the two signings with twenty equal signs;
 (V20)   if A is one group at a level of 5 with sizes (5,4,4,4,3) or (6,4,4,3,3): |N'(A)| <= 140;
 (N20)   |N'(A)| <= 2178, and <= 2048 unless A is one full group (4,4,4,4,4)   [T20's numbers, as a check of the counter].
usage: u20.py named | u20.py SEED COUNT SECONDS MODULUS [menu5 ...]"""
import sys, time, random
import numpy as np
import lib22, chk22
from lib22 import exactn

H20 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]


def primes(e):
    return sorted(exactn.factor(e))


def analyse(A, n, mx=None):
    assert n % 3 and len(A) == 20
    es = [e for e in exactn.divisors(n)]
    bs = lib22.badsets(A, n)
    N = 1 << 20
    F0 = bs.get(1, np.zeros(N, dtype=bool))
    Np = np.zeros(N, dtype=bool)
    nmin = np.zeros(N, dtype=np.int8); nmin15 = np.zeros(N, dtype=np.int8); big = np.zeros(N, dtype=bool)
    n57 = np.zeros(N, dtype=np.int8)
    for e in es:
        if e == 1 or e not in bs: continue
        Np |= bs[e]
        mn = bs[e].copy()
        for g in es:
            if 1 < g < e and e % g == 0 and g in bs: mn &= ~bs[g]
        nmin += mn
        if e % 5: nmin15 += mn          # minimal among all bad divisors and prime to 15
        if max(primes(e)) >= 11: big |= mn
        else: n57 += mn
    Np &= ~F0
    # (E20+): among the divisors prime to 15 at which eta (outside F_0) is bad, one divides all the others
    m15 = np.zeros(N, dtype=np.int8)
    for e in es:
        if e == 1 or e % 5 == 0 or e not in bs: continue
        mn = bs[e].copy()
        for g in es:
            if 1 < g < e and e % g == 0 and g % 5 and g in bs: mn &= ~bs[g]
        m15 += mn
    assert not ((m15 >= 2) & ~F0).any(), ('E20+', A, n)
    Exc = Np & (nmin >= 2)
    nexc = int(Exc.sum()); nnp = int(Np.sum())
    assert not (Exc & ~big).any(), ('U20 b', A, n)
    assert not (Np & (n57 >= 2)).any(), ('U20 a', A, n)     # at most one minimal member with primes among 5, 7
    assert nexc <= 120, ('U20 b 120', A, n)
    f = chk22.full5(A, n)
    if f in H20[1:]:
        assert nexc == 0, ('U20 c', f, A, n)
    if f == H20[0]:
        idx = set(np.flatnonzero(Exc).tolist())
        assert idx <= {0, N - 1}, ('U20 c 44444', A, n)
    if f in ((5, 4, 4, 4, 3), (6, 4, 4, 3, 3)):
        assert nnp <= 140, ('V20', f, nnp, A, n)
    assert nnp <= 2178 and (nnp <= 2048 or f == H20[0]), ('N20', nnp, f, A, n)
    if mx is not None:
        for k, v in (('Exc', nexc), ('Np', nnp), (('Exc', f), nexc), (('Np', f), nnp)):
            mx[k] = max(mx.get(k, 0), v)
        mx[('n', f)] = mx.get(('n', f), 0) + 1
    return nnp, nexc, f


MENU = {5: [[4, 4, 4, 4, 4], [6, 4, 4, 4, 2], [6, 6, 4, 2, 2], [8, 4, 4, 2, 2], [8, 6, 2, 2, 2], [5, 4, 4, 4, 3], [6, 4, 4, 3, 3], [16, 1, 1, 1, 1],
            [14, 2, 2, 1, 1], [12, 2, 2, 2, 2], [10, 4, 2, 2, 2], [14, 3, 1, 1, 1], [15, 2, 1, 1, 1]],
        7: [[4, 4, 4, 2, 2, 2, 2], [14, 1, 1, 1, 1, 1, 1], [8, 2, 2, 2, 2, 2, 2], [6, 4, 2, 2, 2, 2, 2], [12, 3, 1, 1, 1, 1, 1], [13, 2, 1, 1, 1, 1, 1],
            [7, 7, 6], [14, 6], [12, 8], [9, 3, 3, 1, 1, 1, 1, 1][:7], [20]],
        11: [[10] + [1] * 10, [6, 5] + [1] * 9, [8, 3] + [1] * 9, [6, 3, 3] + [1] * 8, [9, 2] + [1] * 9, [12, 8], [20], [8, 2] + [1] * 9 + [1]][:7],
        13: [[8] + [1] * 12, [6, 3] + [1] * 11, [6, 2] + [1] * 12, [7, 13], [14, 6], [20], [12, 8]],
        17: [[4] + [1] * 16, [20], [17, 3]], 19: [[2] + [1] * 18, [20]]}


def gen(n, rng, menus):
    fac = exactn.factor(n)
    mods, cols = [], []
    base = list(range(20))
    for p, k in sorted(fac.items()):
        opts = [s for s in menus.get(p, MENU[p]) if sum(s) == 20 and len(s) <= p]
        s = rng.choice(opts)
        r = rng.random()
        order = base[:]
        if r < 0.35: rng.shuffle(order)
        elif r < 0.6: order = order[::-1]
        elif r < 0.8:
            t = rng.randrange(20); order = order[t:] + order[:t]
        rs = list(range(p)); rng.shuffle(rs)
        col = [0] * 20; i = 0
        for t, sz in enumerate(s):
            for _ in range(sz):
                col[order[i]] = rs[t]; i += 1
        if k >= 2:
            col = [c + p * rng.randrange(p) for c in col]
            if rng.random() < 0.5:   # pairs keep their second digit
                col = [col[2 * (e // 2)] if col[2 * (e // 2)] % p == col[e] % p else col[e] for e in range(20)]
        mods.append(p ** k); cols.append(col)
    out = []
    for e in range(20):
        x = 0
        for m, c in zip(mods, cols):
            M = n // m; x += c[e] * M * pow(M, -1, m)
        out.append(x % n)
    return out


if __name__ == '__main__':
    t0 = time.time(); mx = {}
    if sys.argv[1] in ('named', 'perturb'):
        named = [('Remark U20 of R16a, Z_455', 455, [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]),
                 ('Remark E20\' of R16a, Z_1001', 1001, [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]),
                 ('A_X of R16a with two elements more, Z_5005', 5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 0, 0]),
                 ('A_X with a pair in its class 0 mod 5, Z_5005', 5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 1925, 715])]
        if sys.argv[1] == 'named':
            for name, n, A in named:
                nnp, nexc, f = analyse(A, n, mx)
                print('%s: |N\'| = %d, |Exc| = %d, full group of 5: %s' % (name, nnp, nexc, f), flush=True)
        else:
            seed, count, budget, base, K = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
            rng = random.Random(seed)
            name, n, A0 = named[base]
            done = 0; withexc = 0
            for it in range(count):
                if time.time() - t0 > budget: break
                A = list(A0)
                for pos in rng.sample(range(20), K):
                    if rng.random() < 0.5:
                        A[pos] = rng.randrange(n)
                    else:      # keep the residue modulo one prime, change the others
                        p = rng.choice(sorted(exactn.factor(n)))
                        x = rng.randrange(n)
                        A[pos] = next(y for y in (x + t for t in range(n)) if y % p == A[pos] % p) % n
                nnp, nexc, f = analyse(A, n, mx)
                done += 1; withexc += (nexc > 0)
            print('perturb %s, %d elements replaced: done %d multisets in %.0f s; %d of them with Exc not empty' % (name, K, done, time.time() - t0, withexc))
    else:
        seed, count, budget, n = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
        rng = random.Random(seed)
        menus = {}
        if len(sys.argv) > 5:
            menus[5] = [[int(c) for c in s.split(',')] for s in sys.argv[5:]]
        done = 0
        for it in range(count):
            if time.time() - t0 > budget: break
            A = gen(n, rng, menus)
            nnp, nexc, f = analyse(A, n, mx)
            done += 1
            if nexc or it < 2:
                print('%d |N\'| = %d |Exc| = %d full5 = %s A on Z_%d: %s' % (it, nnp, nexc, f, n, A), flush=True)
        print('done %d multisets in %.0f s' % (done, time.time() - t0))
    print('no assertion failed')
    for k in sorted(mx, key=str): print('   max', k, mx[k])
