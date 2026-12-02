# |Z(C)| for classes of sixteen: those that meet the clause of Lemma III16 (b) and those that just miss it.
# Z(C) from the definition over all 65536 signings and every divisor (rowlib.zc_table); Y(C) = signings of Z(C) with
# unequal class sums at the split level j1 that have a witness (j1, e).
import sys, random, time
import numpy as np
import refcnt as rc, rowlib as rl
seed = int(sys.argv[1]); random.seed(seed)
out = open('t_z16-%d.out' % seed, 'w')

def zinfo(C, n):
    Zt, T = rl.zc_table(C, n, 8)
    j1, cl = rc.split3(C, n)
    ysz = 0
    if j1 is not None and len(cl) == 3:
        # Y(C): witness at the split level, unequal sums
        c = np.arange(65536)
        sg = rc.signs(16)
        sums = [sg[:, v].sum(axis=1) for v in cl.values()]
        uneq = ~((sums[0] == sums[1]) & (sums[1] == sums[2]))
        W = np.zeros(65536, dtype=bool)
        for e in rc.divisors(n):
            if e % 3: 
                d = 3 ** j1 * e
                if n % d: continue
                NE = np.zeros((256, 256), dtype=bool)
                for g in rc.divisors(e): NE |= T[g]
                X = T[d] & ~NE
                W |= X[c & 255, c >> 8]
        ysz = int((W & uneq).sum())
    return int(Zt.sum()), ysz

stats = {}
def record(kind, C, n, note=''):
    z, y = zinfo(C, n)
    j1, c3 = rl.three_split_sizes(C, n)
    okb, ib, szb = rl.clause_b(C, n)
    assert z <= 2226, (C, n)
    if c3 != (6, 6, 4): assert z <= 2208, (C, n)
    if okb:
        assert z <= 2208, ('Lemma III16 (b) FAILS', C, n)
        assert y == 0, ('Y(C) not empty under the clause', C, n)
    st = stats.setdefault(kind, {'n': 0, 'clause': 0, 'maxZ': 0, 'maxY': 0, 'maxZ_clause': 0, 'ex': None})
    st['n'] += 1; st['clause'] += int(okb)
    if okb: st['maxZ_clause'] = max(st['maxZ_clause'], z)
    if z > st['maxZ'] or y > st['maxY']:
        st['ex'] = (n, sorted(C), z, y, szb, c3)
    st['maxZ'] = max(st['maxZ'], z); st['maxY'] = max(st['maxY'], y)
    out.write('%s n=%d C=%s 3-split=%s list5=%s clause=%s |Z|=%d |Y|=%d %s\n' % (kind, n, sorted(C), c3, szb, okb, z, y, note)); out.flush()
    return z, y

t0 = time.time()
# (0) the named classes
D6 = [0, 0, 2, 3, 83, 87, 91, 164, 246, 249, 262, 325, 325, 326, 334, 343]
z, y = record('named: Z20 part 3 class on Z_405', D6, 405); assert (z, y) == (2218, 10), (z, y)
T16 = [0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 14]
z, y = record('named: T16 Remark E664\' on Z_15', T16, 15); print('T16 E664\' on Z_15: |Z|, |Y| =', z, y)
best = [x for x in [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319] for _ in range(2)]
z, y = record('named: class of the best multiset on Z_8505', best, 8505); assert (z, y) == (2208, 0)

# (1) the residues modulo 81 of the class D6 (which carry 1872 + 336 at the powers of 3), residues modulo 5 or 25 redrawn
r81 = [c % 81 for c in D6]
def with_list(sizes):
    """a random assignment of the sixteen positions to classes modulo 5 with the given sizes"""
    lab = []
    cls = random.sample(range(5), len(sizes))
    for c, s in zip(cls, sizes): lab += [c] * s
    random.shuffle(lab); return lab
MEET = [(4,4,4,4), (6,6,4), (6,6,2,2), (6,4,4,2), (6,5,4,1), (6,5,3,2), (5,5,4,2), (5,5,3,3), (5,4,4,3), (6,6,3,1), (6,4,3,3)]
MISS = [(4,3,3,3,3), (4,4,4,3,1), (6,6,2,1,1), (5,5,2,2,2), (6,4,2,2,2), (4,4,4,2,2), (7,7,2), (7,7,1,1), (7,5,4), (8,4,4), (6,5,5), (5,5,5,1), (7,4,4,1), (8,8), (10,6), (16,)]
nrep = int(sys.argv[2])
for rep in range(nrep):
    for kind, LL in (('meets', MEET), ('misses', MISS)):
        sizes = random.choice(LL)
        lab5 = with_list(sizes)
        mode = random.choice(['5', '25r', '25s', '5x7'])
        if mode == '5':
            n = 405; C = [rc.crt([r81[k], lab5[k]], [81, 5]) for k in range(16)]
        elif mode == '25r':
            n = 2025; C = [rc.crt([r81[k], lab5[k] + 5 * random.randrange(5)], [81, 25]) for k in range(16)]
        elif mode == '25s':
            # inside each class modulo 5: the elements spread over the classes modulo 25 one by one, as (1,1,1,1,1) or (2,1,1,1,1)
            n = 2025; C = []
            cnt = {}
            off = {c: random.randrange(5) for c in range(5)}
            for k in range(16):
                c = lab5[k]; j = cnt.get(c, 0); cnt[c] = j + 1
                C.append(rc.crt([r81[k], c + 5 * ((j + off[c]) % 5)], [81, 25]))
        else:
            n = 2835; C = [rc.crt([r81[k], lab5[k], random.randrange(7) if random.random() < .5 else k % 7], [81, 5, 7]) for k in range(16)]
        record('D6 residues modulo 81, list at 5 redrawn: ' + kind, C, n, 'sizes=%s mode=%s' % (sizes, mode))
# (2) built "five and five" across the pairs of 3-classes with two classes of seven: (7,7,2) at 5, each (2,2,1,1,1) at 25
#     K3 = six elements (three of D, three of D'), K1 = two of D, two of D', a pair; K2 = two of D, two of D'
for rep in range(max(2, nrep // 4)):
    perm = random.sample(range(5), 5); perm2 = random.sample(range(5), 5)
    dD, dDp, dF = random.sample(range(5), 3)
    def r25(cl, sub): return cl + 5 * sub
    K3 = [r25(dD, perm[0]), r25(dD, perm[1]), r25(dD, perm[2]), r25(dDp, perm2[0]), r25(dDp, perm2[1]), r25(dDp, perm2[2])]
    K1 = [r25(dD, perm[3]), r25(dD, perm[4]), r25(dDp, perm2[3]), r25(dDp, perm2[4])] + [r25(dF, 0)] * 2
    K2 = [r25(dD, perm[3]), r25(dD, perm[4]), r25(dDp, perm2[3]), r25(dDp, perm2[4])]
    for n3, n in ((3, 75), (9, 225), (81, 2025)):
        def lift(r, cls3):
            if n3 == 3: return rc.crt([cls3, r], [3, 25])
            return rc.crt([cls3 + 3 * random.randrange(n3 // 3), r], [n3, 25])
        C = [lift(r, 0) for r in K3] + [lift(r, 1) for r in K1] + [lift(r, 2) for r in K2]
        record('built (7,7,2) at 5 with (2,2,1,1,1) at 25: misses "each at most six"', C, n)
    # the same with the classes cut down to six: one element of D and of D' moved into the class F: (6,6,4): meets the clause
    K3b = list(K3); K3b[2] = r25(dF, 1); K3b[5] = r25(dF, 2)
    for n3, n in ((3, 75), (9, 225)):
        def lift(r, cls3):
            if n3 == 3: return rc.crt([cls3, r], [3, 25])
            return rc.crt([cls3 + 3 * random.randrange(n3 // 3), r], [n3, 25])
        C = [lift(r, 0) for r in K3b] + [lift(r, 1) for r in K1] + [lift(r, 2) for r in K2]
        record('the same cut to (6,6,4) at 5: meets the clause', C, n)
# (4) the residues modulo 81 of D6 (1872 + 336 at the powers of 3) with the built pattern (7,7,2) laid on its 3-classes
cl0 = [k for k in range(16) if r81[k] % 3 == 0]; cl1 = [k for k in range(16) if r81[k] % 3 == 1]; cl2 = [k for k in range(16) if r81[k] % 3 == 2]
assert (len(cl0), len(cl1), len(cl2)) == (6, 6, 4)
for rep in range(max(2, nrep // 4)):
    perm = random.sample(range(5), 5); perm2 = random.sample(range(5), 5)
    dD, dDp, dF = random.sample(range(5), 3)
    def r25(cl, sub): return cl + 5 * sub
    K3 = [r25(dD, perm[0]), r25(dD, perm[1]), r25(dD, perm[2]), r25(dDp, perm2[0]), r25(dDp, perm2[1]), r25(dDp, perm2[2])]
    K1 = [r25(dD, perm[3]), r25(dD, perm[4]), r25(dDp, perm2[3]), r25(dDp, perm2[4])] + [r25(dF, 0)] * 2
    K2 = [r25(dD, perm[3]), r25(dD, perm[4]), r25(dDp, perm2[3]), r25(dDp, perm2[4])]
    for six_a, six_b in ((cl0, cl1), (cl1, cl0)):
        a = random.sample(six_a, 6); b = random.sample(six_b, 6); c = random.sample(cl2, 4)
        C = [rc.crt([r81[k], r], [81, 25]) for k, r in zip(a, K3)] + [rc.crt([r81[k], r], [81, 25]) for k, r in zip(b, K1)] + [rc.crt([r81[k], r], [81, 25]) for k, r in zip(c, K2)]
        record('D6 residues modulo 81 with the built (7,7,2): misses "each at most six"', C, 2025)
# (3) random classes of sixteen with 3-split (6,6,4) on small moduli, clause decided by the program
for rep in range(nrep):
    n = random.choice([75, 225, 375, 525, 1575, 825, 135 * 5, 15, 45, 105])
    q = n // 3
    C = [3 * random.randrange(q) for _ in range(6)] + [1 + 3 * random.randrange(q) for _ in range(6)] + [2 + 3 * random.randrange(q) for _ in range(4)]
    if random.random() < .6:
        # few residues, pairs
        pool = [random.randrange(q) for _ in range(5)]
        C = [3 * random.choice(pool) for _ in range(6)] + [1 + 3 * random.choice(pool) for _ in range(6)] + [2 + 3 * random.choice(pool) for _ in range(4)]
    C = [c % n for c in C]
    record('random (6,6,4) modulo 3', C, n)
for k, st in sorted(stats.items()):
    print(k, '|', 'classes:', st['n'], 'of them meeting the clause:', st['clause'], '| largest |Z| =', st['maxZ'], '| largest |Z| under the clause =', st['maxZ_clause'], '| largest |Y| =', st['maxY'], '| e.g.', st['ex'])
print('seconds', round(time.time() - t0, 1))
