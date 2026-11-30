# Second look: my own recounts and recomputations.
import sys, itertools
sys.argv = ['t20.py', '0', '0', 'none']
import numpy as np
import cyc, pieces20, list_c
from list_c import p, FF, FC, A_LIST
from list_c2 import max_restr

src = open('t20.py').read().split("MODL = [")[0]
ns = {}
exec(compile(src, 't20-defs', 'exec'), ns)
analyse, full_group_5 = ns['analyse'], ns['full_group_5']

print('== (3) the multiset with 218824 on Z_14175')
n = 14175
B = [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877]
o = analyse(B, n)          # asserts every clause of the text as returned and of my E1 to E3 (as in t20.py)
print({k: o[k] for k in ('kind', 'total', 'outside', 'Sp', 'TX', 'TY', 'TZ', 'III', 'Np', 'nXY', 'nXZ', 'nYZ', 'n5XY', 'n5XZ')})
pp = pieces20.pieces(B, n)
print('pieces: E', pp['E'], 'S\'', pp['Sp'], 'III', pp['III'], 'N\'', pp['Np'], 'sum', pp['E'] + pp['Sp'] + pp['III'] + pp['Np'], 'outside F_0', pp['outside'], 'all', pp['total'], 'split level', pp['j0'])
Bo = pp['B']
fg = full_group_5(Bo, n)
print('one full group at level', fg[0], 'of 5: k_X, k_Y, k_Z =', fg[1:], ' s =', tuple(x + y + z for x, y, z in zip(*fg[1:])))
kX, kY, kZ = fg[1:]
ff = FF(kX, kY, kZ)
print('FF', ff, 'FC', FC(kX, kY), 'CF', FC(kX, kZ), ' FF + 2 =', ff + 2, ' b_Y, b_Z =', max_restr(kY, kX), max_restr(kZ, kX),
      ' bound of (f):', ff + 2 + min(4 * o['nXY'], 8 * max_restr(kY, kX)) + min(4 * o['nXZ'], 8 * max_restr(kZ, kX)))
for name, part in (('X', Bo[0:8]), ('Y', Bo[8:14]), ('Z', Bo[14:20])):
    print('  ', name, 'mod 5:', sorted(b % 5 for b in part), 'mod 25:', sorted(b % 25 for b in part), 'mod 7:', sorted(b % 7 for b in part), 'mod 81:', sorted(b % 81 for b in part))

print('== (2) the table by w for (6,2,2,2,2): exact largest 22*c + min(128, 8*b)')
a = (6, 2, 2, 2, 2)
byw = {}
for kX in itertools.product(*[range(x + 1) for x in a]):
    if sum(kX) != 8:
        continue
    kY = tuple(x - y for x, y in zip(a, kX))
    w = kY[0]
    c, b = max_restr(kX, kY), max_restr(kY, kX)
    v = 22 * c + min(128, 8 * b)
    if v > byw.get(w, (-1,))[0]:
        byw[w] = (v, c, b)
print([(w, byw[w]) for w in sorted(byw)])

print('== (2) (g): the values of FF_X + 2 + FF_Y + FF_Z over the triples with sum (4,4,4,4,4)')
cnt = {}
for kX in itertools.product(range(5), repeat=5):
    if sum(kX) != 8:
        continue
    for kY in itertools.product(*[range(5 - x) for x in kX]):
        if sum(kY) != 6:
            continue
        kZ = tuple(4 - x - y for x, y in zip(kX, kY))
        v = FF(kX, kY, kZ) + 2 + FF(kY, kX, kZ) + FF(kZ, kX, kY)
        cnt[v] = cnt.get(v, 0) + 1
print(dict(sorted(cnt.items())), 'triples in all:', sum(cnt.values()))

print('== (4) Remarks L1, L2, L3: the function F of Lemma III866, all distributions on four levels')
LEV = range(4)


def dists(total):
    """all (first level m, distribution o on levels >= m with o[m] > 0, sum <= total), and the empty one"""
    out = [(None, (0, 0, 0, 0))]
    for o in itertools.product(range(total + 1), repeat=4):
        if 0 < sum(o) <= total:
            m = min(v for v in LEV if o[v] > 0)
            out.append((m, o))
    return out


def zeta(m, v, Z, zbar):
    return Z if (m is None or v < m) else zbar


def Fval(classes):
    """classes: list of (m, o, Z, zbar)"""
    tot = 0
    for v in LEV:
        pa = 1; pb = 1
        for m, o, Z, zb in classes:
            z = zeta(m, v, Z, zb)
            pa *= o[v] + z
            pb *= z
        tot += pa - pb
    return tot


def best(consts, nV=None):
    """largest F over all distributions, optionally with exactly nV exponents carrying levels (nV = 1 means at most one)"""
    D = [dists(c[0]) for c in consts]
    bestv = 0
    for dC in D[0]:
        for d1 in D[1]:
            for d2 in (D[2] if len(D) > 2 else [None]):
                ds = [dC, d1] + ([d2] if d2 is not None else [])
                if nV is not None:
                    V = set(v for (m, o) in ds for v in LEV if o[v] > 0)
                    if (nV == 1 and len(V) > 1) or (nV == 2 and len(V) != 2):
                        continue
                f = Fval([(m, o, c[1], c[2]) for (m, o), c in zip(ds, consts)])
                bestv = max(bestv, f)
    return bestv


C8 = (8, 70, 24); K6 = (2, 20, 8)
print('eight, six, six with (8, 24), (2, 8), (2, 8): all', best([C8, K6, K6]), ' one exponent', best([C8, K6, K6], 1), ' two exponents', best([C8, K6, K6], 2))
for name, (ob, zb) in (('(4,2,2)', (8, 24)), ('(6,2)', (4, 16)), ('(5,3)', (8, 6)), ('(6,1,1)', (8, 8)), ('(4,3,1)', (6, 0)), ('(3,3,2)', (6, 4)), ('O(C) empty', (0, 70))):
    print('   class of eight', name, 'constants', (ob, zb), ': largest F', best([(ob, 70, zb), K6, K6]))
print('   one class of six without O:', best([C8, K6, (0, 20, 20)]))
print('two classes of eight: all', best([C8, C8]), ' one exponent', best([C8, C8], 1), ' both with O, one exponent:',
      max(Fval([(m, o, 70, 24), (m2, o2, 70, 24)]) for (m, o) in dists(8) for (m2, o2) in dists(8)
          if m is not None and m2 is not None and len(set(v for oo in (o, o2) for v in LEV if oo[v] > 0)) == 1))
print('arithmetic: 27232 + 850 + 4160 + 2178 =', 27232 + 850 + 4160 + 2178, ' 27232 + 4160 + 2646 =', 27232 + 4160 + 2646, ' 6*752 =', 6 * 752)


# exact counts of tuples of bad signings with a common divisor, not all of sum 0
def bad_sets(K, n):
    return {d: cyc.bad_small(K, d) for d in cyc.divisors(n)}


def levels_of_O(K, n):
    bs = bad_sets(K, n)
    st = cyc.sums_table(len(K))
    lev = {}
    for idx in range(1 << len(K)):
        if st[idx] == 0:
            continue
        vs = set(cyc.v_p(d, 3) for d in bs if bs[d][idx])
        if vs:
            lev[idx] = vs
    return lev


def count_tuples(classes, n):
    bs = [bad_sets(K, n) for K in classes]
    sts = [cyc.sums_table(len(K)) for K in classes]
    shape = tuple(1 << len(K) for K in classes)
    acc = np.zeros(shape, dtype=bool)
    for d in cyc.divisors(n):
        if len(classes) == 3:
            acc |= bs[0][d][:, None, None] & bs[1][d][None, :, None] & bs[2][d][None, None, :]
        else:
            acc |= bs[0][d][:, None] & bs[1][d][None, :]
    if len(classes) == 3:
        zero = (sts[0] == 0)[:, None, None] & (sts[1] == 0)[None, :, None] & (sts[2] == 0)[None, None, :]
    else:
        zero = (sts[0] == 0)[:, None] & (sts[1] == 0)[None, :]
    return int((acc & ~zero).sum())


print('== exact counts for Remarks L2, L3')
C = [0, 0, 0, 0, 1, 1, 2, 2]
K1 = [0, 0, 3, 3, 6, 6]
E6 = [0] * 6
E8 = [0] * 8
for name, cls, n in (('one exponent: C (4,2,2), two classes of six equal elements, Z_9', [C, E6, E6], 9),
                     ('two exponents: C (4,2,2) at 1, K (2,2,2) at 2, a class of six equal elements, Z_9', [C, K1, E6], 9),
                     ('two classes of eight: C (4,2,2) and eight equal elements, Z_9', [C, E8], 9),
                     ('two classes of eight: C (4,2,2) twice, Z_9', [C, C], 9)):
    V = set()
    info = []
    for K in cls:
        lev = levels_of_O(K, n)
        info.append((len(lev), sorted(set(tuple(sorted(v)) for v in lev.values()))))
        for v in lev.values():
            V |= v
    print(name, '| tuples:', count_tuples(cls, n), '| |O| and levels by class:', info, '| exponents with levels:', sorted(V))

print('== (4) Remark L4: the two multisets')
A = [0, 9, 18, 1, 10, 19, 2, 11, 20]
bs = bad_sets(A, 27)
print('nine on Z_27: the constant signing is bad at', [d for d in bs if bs[d][0]], ' and its negative at', [d for d in bs if bs[d][(1 << 9) - 1]])
A = [36, 27, 18, 9, 30, 15, 10, 40, 25, 20, 5, 35]
bs = bad_sets(A, 45)
idx = sum(1 << t for t in range(4, 12))        # + on the first four, - on the rest
st = cyc.sums_table(12)
print('twelve on Z_45: classes modulo 3:', sorted(np.unique([x % 3 for x in A], return_counts=True)[1].tolist(), reverse=True), ' the signing with sum', int(st[idx]), 'is bad at', [d for d in bs if bs[d][idx]],
      ' its negative at', [d for d in bs if bs[d][(1 << 12) - 1 - idx]])

print('== (4) Remark L5: seven elements and the 3-split (6,1,1)')
import random
random.seed(7)
st7 = cyc.sums_table(7)
seen = set(); n7 = 0
for trial in range(4000):
    n = random.choice([5, 7, 35, 25, 49, 55, 77, 175, 245, 15, 21, 105, 45])
    pool = random.sample(range(n), random.randrange(1, min(n, 8)))
    r = random.random()
    if r < 0.3:
        A = [random.choice(pool) for _ in range(7)]
    elif r < 0.6 and n % 7 == 0:
        A = [(t * (n // 7) + random.choice([0, 0, 7 * random.randrange(max(1, n // 7))])) % n for t in range(7)]
    elif n % 5 == 0:
        base = [t * (n // 5) % n for t in range(5)]
        A = base + [random.choice(base + pool) for _ in range(2)]
    else:
        A = [random.randrange(n) for _ in range(7)]
    acc = np.zeros(128, dtype=bool)
    for e in cyc.divisors(n):
        if e % 3:
            acc |= cyc.bad_small(A, e)
    sums = set(np.abs(st7[acc]).tolist())
    assert sums <= {5, 7}, (A, n, sums)
    seen |= sums; n7 += 1
print('seven elements:', n7, 'multisets, the sums of the signings of N met:', sorted(seen), '(asserted inside {5, 7} up to sign)')
st8 = cyc.sums_table(8)
n611 = 0; withO = 0
for trial in range(3000):
    m = random.choice([1, 5, 7, 35, 25])
    a3 = random.choice([9, 27, 81]) if m > 1 else random.choice([27, 81, 243])
    n = a3 * m
    # split level j: six elements in one class modulo 3^j, two single classes
    j = random.randrange(1, cyc.v_p(a3, 3) + 1)
    base = random.randrange(3 ** (j - 1))
    cls = random.sample(range(3), 3)
    def lift(c):
        r3 = base + 3 ** (j - 1) * c + 3 ** j * random.randrange(a3 // 3 ** j)
        rm = random.choice(mpool)
        return (r3 * m * pow(m, -1, a3) + rm * a3 * pow(a3, -1, m)) % n if m > 1 else r3
    mpool = random.sample(range(m), random.randrange(1, min(m, 5) + 1)) if m > 1 else [0]
    six = [lift(cls[0]) for _ in range(6)]
    if random.random() < 0.6:
        six = [six[0], six[0], six[2], six[2], six[4], six[4]]
    Cc = six + [lift(cls[1]), lift(cls[2])]
    cl = {}
    for x in Cc:
        cl.setdefault(x % 3 ** j, 0)
        cl[x % 3 ** j] += 1
    if sorted(cl.values()) != [1, 1, 6] or len(set(x % 3 ** (j - 1) for x in Cc)) != 1:
        continue
    bad0 = np.zeros(256, dtype=bool); anyO = False
    for d in cyc.divisors(n):
        if cyc.v_p(d, 3) >= j:
            bd = cyc.bad_small(Cc, d)
            bad0 |= bd & (st8 == 0)
            anyO = anyO or bool((bd & (st8 != 0)).any())
    assert not bad0.any(), ('Remark L5 (b) fails', Cc, n)
    n611 += 1; withO += int(anyO)
print('classes of eight with 3-split (6,1,1):', n611, '(', withO, 'with a bad signing outside F_0 at or above the split level ): no signing of sum 0 bad at or above the split level (asserted)')
