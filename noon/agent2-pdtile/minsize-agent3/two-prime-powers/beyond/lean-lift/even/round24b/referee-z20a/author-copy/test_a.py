"""Z20, test of Lemma A: sub-multisets U (even size 10, 12, 14) of a multiset B under H with i = 1
(C = B without one class modulo 5: classes 0 and 1 modulo 5 of at most six elements, classes 2 and 3 of at most four, class 4 not met),
on a modulus m prime to 3.  For EVERY signing eta of N'(U) (all 2^|U| signings, every divisor of m, exact) the program ASSERTS:
 (i) eta is bad at some e > 1 prime to 5 (kind E), or
 (ii) U has exactly five elements in class 0 and five in class 1; for one k >= 2 each five lie in one class modulo 5^(k-1)
      and in five classes modulo 5^k; eta has one sign v on the ten; every class modulo 5^k of the rest of U has eta-sum 0;
      the sum of eta is 10 v.
Control (H broken): U meets all five classes modulo 5; the assertion must fail for some signing there.
usage: test_a.py SEED NUMBER"""
import sys, random
import numpy as np
import zcnt
seed = int(sys.argv[1]); NUM = int(sys.argv[2]); rng = random.Random(seed)
SIG = {r: zcnt.Signings(r) for r in (10, 12, 14)}
def signs_of(s, r): return [1 - 2 * ((s >> k) & 1) for k in range(r)]
def check(U, m, pk):
    """returns (number of N', kind E, kind (ii), failures)"""
    r = len(U); S = SIG[r]
    ds = [d for d in zcnt.divisors(m) if d > 1]
    bad = {d: S.bad_at(U, d) for d in ds}
    sums = S.sums(); anyb = np.zeros(S.N, dtype=bool); eb = np.zeros(S.N, dtype=bool)
    for d in ds:
        anyb |= bad[d]
        if d % 5: eb |= bad[d]
    Np = anyb & (sums != 0)
    nE = int((Np & eb).sum()); n2 = 0; fail = 0
    D = [x for x in range(r) if U[x] % 5 == 0]; D1 = [x for x in range(r) if U[x] % 5 == 1]
    rest = [x for x in range(r) if U[x] % 5 > 1]
    for s in np.flatnonzero(Np & ~eb):
        e = signs_of(int(s), r); ok = len(D) == 5 and len(D1) == 5
        if ok:
            v = e[D[0]]; ok = all(e[x] == v for x in D + D1) and sum(e) == 10 * v
        if ok:
            ok = False; q = 5
            while q * 5 <= pk:
                q5 = q * 5
                if all(len(set(U[x] % q for x in G)) == 1 and len(set(U[x] % q5 for x in G)) == 5 for G in (D, D1)):
                    cls = {}
                    for x in rest: cls[U[x] % q5] = cls.get(U[x] % q5, 0) + e[x]
                    if all(t == 0 for t in cls.values()): ok = True
                q = q5
        if ok: n2 += 1
        else: fail += 1
    return int(Np.sum()), nE, n2, fail
def make(m, pk, other, full5=False):
    r = rng.choice((10, 12, 14))
    while True:
        nD, nD1 = rng.choice(((5, 5), (5, 5), (6, 5), (6, 6), (5, 4), (4, 4), (6, 4), (5, 3)))
        rem = r - nD - nD1
        if 0 <= rem <= 8: break
    n2 = min(4, rng.randint(max(0, rem - 4), min(4, rem))); n3 = rem - n2
    cls = [0] * nD + [1] * nD1 + [2] * n2 + [3] * n3
    if full5 and n2 + n3 >= 2: cls[-1] = 4
    def res5(c, style):
        # residue modulo pk in the class c modulo 5
        if pk == 25:
            return c + 5 * (style % 5)
        return c + 5 * (style % 5) + 25 * ((style // 5) % 5)
    U5 = []
    styleD = rng.choice(('distinct', 'distinct', 'random', 'deep'))
    for c in (0, 1, 2, 3, 4):
        k = cls.count(c)
        if k == 0: continue
        if c in (0, 1):
            if styleD == 'distinct': st = list(range(5))[:k] + [rng.randrange(5)] * max(0, k - 5)
            elif styleD == 'deep' and pk == 125: st = [5 * t + 1 for t in range(5)][:k] + [1] * max(0, k - 5)
            else: st = [rng.randrange(25) for _ in range(k)]
        else:
            w = rng.choice(('same', 'pairs', 'random'))
            if w == 'same': st = [rng.randrange(25)] * k
            elif w == 'pairs':
                a, b = rng.randrange(25), rng.randrange(25); st = ([a, a, b, b])[:k]
            else: st = [rng.randrange(25) for _ in range(k)]
        U5 += [res5(c, s) for s in st]
    if other == 1: return U5
    w = rng.choice(('zero', 'random', 'pairs', 'same10'))
    if w == 'zero': ro = [0] * r
    elif w == 'random': ro = [rng.randrange(other) for _ in range(r)]
    elif w == 'pairs': ro = [(t // 2) % other for t in range(r)]; rng.shuffle(ro)
    else: ro = [0] * 10 + [rng.randrange(other) for _ in range(r - 10)]
    return [zcnt.crt([a, b], [pk, other]) for a, b in zip(U5, ro)]
tot = dict(multisets=0, withN=0, N=0, E=0, two=0, fail=0); ctl = dict(multisets=0, fail=0)
MODS = [(25, 1), (125, 1), (25, 7), (25, 11), (125, 7), (25, 13)]
for it in range(NUM):
    pk, other = MODS[it % len(MODS)]; m = pk * other
    U = make(m, pk, other)
    n, nE, n2, fail = check(U, m, pk)
    tot['multisets'] += 1; tot['withN'] += n > 0; tot['N'] += n; tot['E'] += nE; tot['two'] += n2; tot['fail'] += fail
    assert fail == 0, (U, m)
    if it % 5 == 0:
        U = make(m, pk, other, full5=True)
        if len(set(x % 5 for x in U)) == 5:
            n, nE, n2, fail = check(U, m, pk); ctl['multisets'] += 1; ctl['fail'] += fail
print('seed %d: Lemma A asserted for every signing of N\'(U): %s' % (seed, tot))
print('seed %d: control, U meets five classes modulo 5 (H broken): %s (signings that are neither (i) nor (ii))' % (seed, ctl))
# planted controls: the assertion must be able to fail
for name, U, m, pk in (('five classes of two modulo 5 (H broken: U meets five classes)', [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], 25, 25),
                       ('one class of ten modulo 5, (2,2,2,2,2) modulo 25 (H broken: a class of more than six)', [0, 0, 5, 5, 10, 10, 15, 15, 20, 20], 25, 25),
                       ('five and five in five classes modulo 25, four with sum 0 (H holds; kind (ii))', [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3], 25, 25)):
    n, nE, n2, fail = check(U, m, pk)
    print('planted: %s: |N\'| = %d, kind E %d, kind (ii) %d, neither %d' % (name, n, nE, n2, fail))
    assert (fail > 0) == ('broken' in name) and n > 0
