# Twenty-two elements with first split (10,8,4): the clauses of Lemma S1084, Lemma S1084+ and Theorem R1084 from the
# definitions (all 4194304 signings, every divisor, by rf_lib).
# usage: t22.py SEED SECONDS [FAMILY]
import sys, time, random
import numpy as np
from math import comb
import rf_lib as L
import rf_gen as G

seed, secs = int(sys.argv[1]), float(sys.argv[2])
fam = sys.argv[3] if len(sys.argv) > 3 else 'mix'
rng = random.Random(seed)

SP5 = [[12, 4, 2, 2, 2], [6, 4, 4, 4, 4], [14, 2, 2, 2, 2], [10, 4, 4, 2, 2], [8, 4, 4, 4, 2], [6, 6, 4, 4, 2], [8, 6, 4, 2, 2],
       [10, 6, 2, 2, 2], [8, 8, 2, 2, 2], [6, 6, 6, 2, 2], [16, 2, 2, 1, 1], [18, 1, 1, 1, 1], [12, 6, 2, 1, 1]]
SP7 = [[4, 4, 4, 4, 2, 2, 2], [8, 4, 2, 2, 2, 2, 2], [6, 6, 2, 2, 2, 2, 2], [16, 1, 1, 1, 1, 1, 1], [10, 2, 2, 2, 2, 2, 2],
       [12, 4, 2, 1, 1, 1, 1], [6, 4, 4, 2, 2, 2, 2]]
MODS = [[(5, 1)], [(5, 1), (7, 1)], [(5, 1), (7, 1)], [(5, 2)], [(5, 2), (7, 1)], [(5, 1), (7, 2)], [(5, 1), (7, 1), (11, 1)],
        [(5, 1), (11, 1)], [(7, 1), (11, 1)], [(5, 1), (7, 1), (13, 1)], [(5, 1), (13, 1)], [(7, 1)], [(5, 1), (11, 1), (13, 1)]]

def make(rng):
    pairs = rng.random() < 0.7
    pp = rng.choice(MODS)
    k = rng.choice([1, 1, 2, 2, 3])
    j0 = 1 if k == 1 else rng.choice([1, 1, 2])
    # block layout: the three classes in a random order of blocks, so that forced lists of 5 and 7 meet them in all ways
    sizes = {'X': 10, 'Y': 8, 'Z': 4}
    lay = rng.sample(['X', 'Y', 'Z'], 3)
    if pairs:
        cls = [c for c in lay for _ in range(sizes[c] // 2)]
        mm = 11
    else:
        cls = [c for c in lay for _ in range(sizes[c])]
        mm = 22
    specials = {}
    if rng.random() < 0.75:
        for q, a in pp:
            if q == 5 and rng.random() < 0.85:
                specials[5] = rng.choice(SP5)
            if q == 7 and rng.random() < 0.7:
                specials[7] = rng.choice(SP7)
        if pairs:
            specials = {q: [x // 2 for x in sp] for q, sp in specials.items() if all(x % 2 == 0 for x in sp)}
        specials = {q: sp for q, sp in specials.items() if len(sp) <= q and sum(sp) == mm}
    mprime, R = G.multiset(mm, pp, rng, specials)
    # the 3-adic part
    base = {'X': 0, 'Y': 1, 'Z': 2}
    perm = rng.sample([0, 1, 2], 3)
    three = 3 ** k
    r3 = []
    low = rng.randrange(3 ** (j0 - 1))
    pool = {c: [rng.randrange(3 ** (k - j0)) for _ in range(rng.choice([1, 2, 3, 4]))] for c in 'XYZ'}
    for c in cls:
        hi = rng.choice(pool[c]) if k > j0 else 0
        r3.append(low + 3 ** (j0 - 1) * perm[base[c]] + 3 ** j0 * hi)
    n = three * mprime
    B = []
    for a, b in zip(r3, R):
        x = (a * mprime * pow(mprime, -1, three) + b * three * pow(three, -1, mprime)) % n
        B.append(x)
    if pairs:
        B = [b for b in B for _ in range(2)]
        if rng.random() < 0.2:
            # break one pair, keeping the residue modulo 3^j0
            i = rng.randrange(22)
            B[i] = (B[i] + 3 ** j0 * rng.randrange(n // 3 ** j0)) % n
    return n, B

def analyse(n, B, stats):
    m = 22
    P = L.pieces22(B, n)
    if P['sizes'] != (10, 8, 4):
        return False
    X, Y, Z = P['X'], P['Y'], P['Z']
    f0 = P['f0']
    assert int(f0.sum()) == 705432
    assert not (P['low'] & ~P['N']).any(), ('Lemma T, first case', n, B)
    out = P['bad'] & ~f0
    assert np.array_equal(out, P['E'] | P['Sp'] | P['IIIo'] | P['Np']), ('the cover', n, B)
    E, Sp, IIIo, Np = (int(P[k].sum()) for k in ('E', 'Sp', 'IIIo', 'Np'))
    SX, SY, SZD = (int(P[k].sum()) for k in ('SX', 'SY', 'SZD'))
    assert E == 100800 and not (P['E'] & ~P['II']).any(), ('|E| or E in II', n, B)
    assert SX + SY + SZD == Sp
    assert SX <= 1848 and SY <= 1680 and SZD <= 136 and Sp <= 3664, ('Lemma S1084 / S1084+', n, B, SX, SY, SZD)
    assert Np <= (8206 if n % 11 == 0 else 8204), ('N22', n, B, Np)
    assert IIIo <= 17952, ('Lemma III1084', n, B, IIIo)
    tot = int(out.sum())
    assert tot <= 131154, ('THE THEOREM', n, B, tot)
    assert tot + 705432 <= 836930, ('ABOVE 836930', n, B, tot)
    # Lemma S1084 (1) and the three counts of its proof, with N' of the unions counted from the definition
    A14 = X + Z
    A12 = Y + Z
    N14 = L.nprime([B[i] for i in A14], n)
    N12 = L.nprime([B[i] for i in A12], n)
    rows14 = L.signs(14)[N14]
    rows12 = L.signs(12)[N12]
    k14, k12 = rows14.shape[0], rows12.shape[0]
    assert k14 <= 34 and k12 <= 8
    tau14 = -rows14[:, 10:].sum(axis=1)
    Wt = int(sum(comb(8, (8 + int(t)) // 2) for t in tau14))
    tau12 = -rows12[:, 8:].sum(axis=1)
    WY = int(sum(comb(10, (10 + int(t)) // 2) for t in tau12))
    pb = 0
    for r in rows14:
        pb += int((rows12[:, 8:] == r[10:][None, :]).all(axis=1).sum()) if k12 else 0
    assert SX <= Wt <= 1848, ('S_X against the weight', n, B, SX, Wt)
    assert SY <= WY <= 1680, ('S_Y against the weight', n, B, SY, WY)
    assert SZD <= pb <= 136, ('S_ZD against the pairs', n, B, SZD, pb)
    # (1): for every signing of S', (eps|C, -eps|C') lies in N'(C u C') exactly if the sums differ, for (X,Z), (Y,Z)
    idx = np.nonzero(P['Sp'])[0]
    if len(idx):
        for (C1, C2, Nsub) in ((X, Z, N14), (Y, Z, N12)):
            sub = np.zeros(len(idx), dtype=np.int64)
            for t, pos in enumerate(C1):
                sub |= ((idx >> pos) & 1) << t
            for t, pos in enumerate(C2):
                sub |= (1 - ((idx >> pos) & 1)) << (len(C1) + t)
            s1 = sum((((idx >> pos) & 1) * 2 - 1) for pos in C1)
            s2 = sum((((idx >> pos) & 1) * 2 - 1) for pos in C2)
            assert np.array_equal(Nsub[sub], s1 != s2), ('Lemma S1084 (1)', n, B)
    common = int((P['Sp'] & P['Np']).sum())
    st = stats
    st['count'] += 1
    for key, val in (('total', tot), ('S\'', Sp), ('S_X', SX), ('S_Y', SY), ('S_ZD', SZD), ('N\'', Np), ('III°', IIIo),
                     ('S\' u N\'', int((P['Sp'] | P['Np']).sum())), ('S\' + N\'', Sp + Np), ('S\' and N\' common', common),
                     ('Wt', Wt), ('WY', WY), ('pairs for S_ZD', pb)):
        if val > st['max'].get(key, (-1,))[0]:
            st['max'][key] = (val, n, sorted(B))
    if SX == Wt and SX > 0:
        st['SX=Wt'] += 1
    if SY == WY and SY > 0:
        st['SY=WY'] += 1
    st['mods'][n] = st['mods'].get(n, 0) + 1
    return True

if __name__ == '__main__':
    stats = dict(count=0, max={}, mods={})
    stats['SX=Wt'] = 0
    stats['SY=WY'] = 0
    t0 = time.time()
    tried = 0
    while time.time() - t0 < secs:
        n, B = make(rng)
        tried += 1
        analyse(n, B, stats)
    print(f'family {fam}, seed {seed}: {stats["count"]} multisets of twenty-two elements with first split (10,8,4), all signings, '
          f'every divisor; no assertion failed ({tried} built)')
    print('   largest values met (each over the run, not together), with a multiset:')
    for key, v in stats['max'].items():
        print(f'      {key}: {v[0]} on Z_{v[1]} {v[2]}')
    print('   |S_X| equal to the weight of N\'(X u Z), S_X not empty:', stats['SX=Wt'], '; |S_Y| equal to its weight, S_Y not empty:', stats['SY=WY'])
    print('   moduli:', dict(sorted(stats['mods'].items())))
