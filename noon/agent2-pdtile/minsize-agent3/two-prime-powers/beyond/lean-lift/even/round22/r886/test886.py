"""R886: tests of Lemma S886 and Theorem R886 on multisets of twenty-two elements with first split (8,8,6), by exact counts over all
4194304 signings and every divisor (lib886.analyse, which ASSERTS every clause: the cover (R0)/(R4), |E| = 103616, |III minus F_0| <= 16192,
the bounds for T_X, T_X', T_Y through the unions, rho <= 11 / 16, n1 <= 96 outside the three full groups, the table bound inside them,
|S'| <= 3106, |S'| + |N'| <= 11104 (10896 under (6,4,4,4,4)), the row <= 130912).  On Z_15 also: |S'| equal to the formula of census15.py.
Families (argument FAM): special = X four pairs in four classes modulo 5 (or 25) and Y in one class; three = X u X' one of the three full
groups; h6 = B one full group (6,4,4,4,4); rand = structured residues from gen886; mid = X u X' with one of six structures of T16's Lemma N16 (a), (b)
that have two groups or a second level of 5 (modulus 3*25 or 3*25*7), Y on residues of X u X' or at random; all = a mixture.
both14 = the family special with X four pairs in four classes modulo 5 and X' u Y in the fifth, laid modulo 25 as a full group with Y one class
(the case (14,2,2,2,2) of Lemma S886 (c)).
usage: test886.py FAM SEED SECONDS"""
import sys, time, random, math
from collections import Counter
import lib886, gen886
fam, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return math.comb(k, (k + s) // 2)
def formula15(kx, kx2, ky):
    tot = 0
    for d1, d2 in [(2, 0), (-2, 0), (0, 2), (0, -2), (2, 2), (-2, -2)]:
        pr = 1
        for t in range(5): pr *= sum(p(kx[t], s) * p(kx2[t], s + d1) * p(ky[t], s + d2) for s in range(-8, 9))
        tot += pr
    return tot
def spread(k):
    out = []
    for c, s in enumerate(k): out += [c] * s
    return out
def comp(m, parts=5): return list(gen886.composition(rng, m, parts))
def five(f):
    """residues modulo 5 of the positions 0-7 (X), 8-15 (X'), 16-21 (Y)"""
    if f in ('special', 'both14'):
        kx = [0, 2, 2, 2, 2]; ky = [6, 0, 0, 0, 0] if rng.random() < 0.8 else [0, 6, 0, 0, 0]
        kx2 = rng.choice([[8, 0, 0, 0, 0], [2, 0, 2, 2, 2], [0, 2, 2, 2, 2], [6, 0, 0, 0, 2], [6, 2, 0, 0, 0], [4, 4, 0, 0, 0], [4, 2, 2, 0, 0], [7, 1, 0, 0, 0], comp(8), comp(8)])
        if f == 'both14': ky = [6, 0, 0, 0, 0]; kx2 = [8, 0, 0, 0, 0]
    elif f == 'three':
        L = list(rng.choice(lib886.THREE)); rng.shuffle(L)
        while True:
            kx = [rng.randint(0, l) for l in L]
            if sum(kx) == 8: break
        kx2 = [l - k for l, k in zip(L, kx)]
        ky = rng.choice([comp(6), comp(6), [6, 0, 0, 0, 0], [0, 0, 0, 0, 6], [4, 2, 0, 0, 0], [2, 2, 2, 0, 0], [0, 0, 2, 2, 2], [2, 0, 0, 2, 2]])
        if rng.random() < 0.5: kx, kx2 = kx2, kx
    elif f == 'y6':
        if rng.random() < 0.5:
            pp = spread([2, 2, 2, 2]); rng.shuffle(pp); xs = [pp[i // 2] + 1 for i in range(16)]
        else:
            xs = [c + 1 for c in spread([4, 4, 4, 4])]; rng.shuffle(xs)
        perm = list(range(5)); rng.shuffle(perm)
        return [perm[x] for x in xs + [0] * 6]
    elif f == 'h6':
        pos = spread([6, 4, 4, 4, 4])
        if rng.random() < 0.5:                       # pairs
            pp = spread([3, 2, 2, 2, 2]); rng.shuffle(pp); pos = [pp[i // 2] for i in range(22)]
        else: rng.shuffle(pos)
        return pos
    else:
        r = gen886.residues(rng, 5, 1, 22)
        if rng.random() < 0.5: r = [r[i // 2 * 2] for i in range(22)]
        return r
    a, b, c = spread(kx), spread(kx2), spread(ky)
    perm = list(range(5)); rng.shuffle(perm)
    return [perm[x] for x in a + b + c]
st = Counter(); mx = Counter(); k = 0; best = (0, None)
while time.time() - t0 < secs:
    f = fam if fam != 'all' else rng.choice(['special', 'three', 'h6', 'rand', 'mid'])
    shape = rng.choice(['15', '15', '105', '105', '105', '75', '525', '165', '195', '45', '315', '1155', '135', '945'])
    if f == 'mid': shape = rng.choice(['75', '75', '525'])
    if f == 'both14': shape = rng.choice(['75', '75', '525'])
    r5 = five(f) if f != 'mid' else None; res = []
    q3 = 9 if shape in ('45', '315') else 3
    r3 = [0] * 8 + [1] * 8 + [2] * 6
    if q3 == 9:
        sub = rng.choice([[0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 0, 0, 1, 1], [0, 0, 1, 1, 2, 2, 2, 2], [0, 0, 0, 1, 1, 1, 2, 2], [0] * 8])
        sub2 = rng.choice([[0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 0, 0, 1, 1], [0] * 8, [0, 0, 0, 0, 0, 1, 1, 2]])
        sub3 = rng.choice([[0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 2], [0] * 6, [0, 0, 0, 1, 1, 1]])
        r3 = [x + 3 * y for x, y in zip(r3, sub + sub2 + sub3)]
    if shape in ('135', '945'):
        q3 = 27; lx, lx2, ly = rng.choice([2, 3]), rng.choice([2, 3]), rng.choice([2, 3])
        e8 = rng.choice([[0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 0, 0, 1, 1], [0] * 8]); e8b = rng.choice([[0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 1, 1, 2, 2, 2, 2]])
        e6 = rng.choice([[0, 0, 1, 1, 2, 2], [0, 0, 1, 1, 2, 2], [0] * 6, [0, 0, 0, 0, 1, 2]])
        r3 = [0 + 3 ** (lx - 1) * y for y in e8] + [1 + 3 ** (lx2 - 1) * y for y in e8b] + [2 + 3 ** (ly - 1) * y for y in e6]
    cols = [(r3, q3)]
    if f == 'mid':
        MID = [[0] * 4 + [5] * 4 + [10] * 2 + [15] * 2 + [20] * 2 + [1, 1], [0] * 7 + [5, 10, 15, 20] + [1, 6, 11, 16, 21], [0] * 5 + [5] * 3 + [10, 15, 20] + [1, 6, 11, 16, 21],
               [0] * 6 + [5] * 2 + [10] * 2 + [15] * 2 + [20] * 2 + [1, 1], [0] * 5 + [5, 10, 15, 20] + [1] * 3 + [6, 11, 16, 21], [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]]
        a16 = list(rng.choice(MID))
        if rng.random() < 0.7: rng.shuffle(a16)
        y = [rng.choice(a16) for _ in range(6)] if rng.random() < 0.6 else [rng.randrange(25) for _ in range(6)]
        if rng.random() < 0.4: y = [y[i // 2 * 2] for i in range(6)]
        if rng.random() < 0.3: y = [y[0]] * 6
        r5 = a16 + y; cols.append((r5, 25))
    elif shape in ('75', '525') and f in ('special', 'both14') and len(set(r5[8:])) == 1 and (f == 'both14' or rng.random() < 0.6):
        c0 = r5[8]; r5 = r5[:8] + [c0 + 5 * t for t in rng.choice([[1, 1, 2, 2, 3, 3, 4, 4], [1, 1, 2, 2, 3, 3, 4, 0], [1, 1, 1, 1, 2, 2, 3, 4]])] + [c0] * 6
        cols.append((r5, 25)); st['family special with X\' u Y laid at a second level of 5'] += 1
    elif shape in ('75', '525'):
        # a second level of 5: either the structure is lifted (all congruent modulo 5) or the classes are parted further
        if rng.random() < 0.4: r5 = [5 * x + rng.choice([0, 0, 1]) * 0 for x in r5]
        else: r5 = [x + 5 * rng.choice([0, 0, 0, 1, 2, 3, 4]) if rng.random() < 0.6 else x for x in r5]
        if rng.random() < 0.5: r5 = [r5[i // 2 * 2] for i in range(22)]
        cols.append((r5, 25))
    else: cols.append((r5, 5))
    if shape in ('105', '525', '315', '1155', '945'):
        r7 = gen886.residues(rng, 7, 1, 22, order=rng.choice(['desc', 'asc', 'shuffle']))
        if rng.random() < 0.5: r7 = [r7[i // 2 * 2] for i in range(22)]
        cols.append((r7, 7))
    if shape in ('165', '1155'): cols.append((gen886.residues(rng, 11, 1, 22), 11))
    if shape == '195': cols.append((gen886.residues(rng, 13, 1, 22), 13))
    n = 1
    for _, q in cols: n *= q
    B = [gen886.crt([(col[i], q) for col, q in cols]) for i in range(22)]
    r = lib886.analyse(B, n); k += 1; st['Statement C held directly: memberships (eps|K_a, -eps|K_b) in N\' of the union checked'] += r.get('direct', 0)
    if n == 15:
        kx = [sum(1 for i in range(8) if r5[i] == c) for c in range(5)]; kx2 = [sum(1 for i in range(8, 16) if r5[i] == c) for c in range(5)]; ky = [sum(1 for i in range(16, 22) if r5[i] == c) for c in range(5)]
        assert r['Sp'] == formula15(kx, kx2, ky), ('the formula on Z_15', B, r['Sp']); st['Z_15: |S\'| equal to the formula'] += 1
    kind = ('X u X\' one of the three full groups' if r['caseIII'] else 'n1 <= 96') + (', special' if (r['sp2'] or r['sp3']) else '') + (', B (6,4,4,4,4)' if r['LB'] == (6, 4, 4, 4, 4) else '')
    st['family %s on Z_%d' % (f, n)] += 1; st['kind: ' + kind] += 1
    if r.get('y6'): st['B one full group (6,4,4,4,4) with Y its class of six (U16 (iii\') asserted: n1 <= 8, |S\'| <= 418 or 290)'] += 1; mx['B (6,4,4,4,4) with Y its class of six: largest |S\'|'] = max(mx['B (6,4,4,4,4) with Y its class of six: largest |S\'|'], r['Sp'])
    st['S886+: unions of the kinds %s' % '/'.join(sorted((r['k2'], r['k3'])))] += 1
    if r.get('eight'): st['S886+ (e): A_1 large with X or X\' the class of eight'] += 1; st['S886+ (e): of these, the other union with n > 22 (then special: asserted)'] += (r['n3'] > 22 or r['n2'] > 22) and (r['sp2'] or r['sp3'])
    mx['largest |III minus F_0| with v_3(n) - j_0 = %d' % (lib886.v3(n) - r['j0'])] = max(mx['largest |III minus F_0| with v_3(n) - j_0 = %d' % (lib886.v3(n) - r['j0'])], r['III'])
    if r['sp2'] and r['sp3']: st['(c): both unions special, A_1 ' + ('large (B one full group (14,2,2,2,2))' if r['caseIII'] else 'not large (B one full group (6,4,4,4,4))')] += 1
    elif r['sp2'] or r['sp3']: st['exactly one union special, A_1 ' + ('large' if r['caseIII'] else 'not large')] += 1
    for key, val in (('largest |S\'|', r['Sp']), ('largest |S\'| + |N\'|', r['Sp'] + r['Np']), ('largest n1', r['n1']), ('largest T_X or T_X\'', max(r['TX'], r['TX2'])), ('largest T_Y', r['TY']), ('largest row', r['out'])):
        mx[kind + ': ' + key] = max(mx[kind + ': ' + key], val)
    if r['out'] > best[0]: best = (r['out'], (n, B, lib886.line(r)))
print('family %s, seed %d, %.0f s: %d multisets of twenty-two elements counted exactly, every clause asserted' % (fam, seed, time.time() - t0, k))
for key in sorted(st): print('   %s: %d' % (key, st[key]))
for key in sorted(mx): print('   %s: %d' % (key, mx[key]))
print('the largest number outside F_0 met: %d on Z_%d: %s' % (best[0], best[1][0], best[1][1])); print('   ' + best[1][2])
