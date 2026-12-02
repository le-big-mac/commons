"""T24: the Rules on FAMILIES built to have signings in II and in III (the rows test of tests24.py meets few).
usage: tests24b.py SEED SECONDS
Family A (rows of one even class X of at least four elements and two odd classes Y, Z of at least three): modulo 5 the
class X is (x-4,1,1,1,1) and Y, Z lie in its first class (the family of Remark L996'); modulo 7, if x = 6 and half of the
time, X is six single elements and Y, Z lie in the seventh class; for (9,9,6), four times of ten, a second family: modulo 5
X is (1,1,1,1,2) and Y, Z are (2,2,2,2,1) each, so that Y u Z is (4,4,4,4,2); then up to three elements get new residues.
Family B (every first split): every class is made of pairs of equal elements and, if its size is odd, one triple
t, t + n/3, t + 2n/3 (three elements that differ in the top digit of 3 only; a class of one element is one element); the
units get their digits of 3 from a random tree and their residues at the other primes from a palette of at most three.
ASSERTED for every multiset: tests24.check_row (Lemma T, (R0), every column of the row, (R6) and the two pieces of (R6'')
for the rows of one even and two odd classes, the row); and Remark OS': for a multiset of the row (17,7) or (15,9) the
signings of III outside F_0 number at most 429632 or 420864."""
import sys, time, random
import fast24, lib24t, tlib24, tables24 as T, tests24 as Q
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
mixed = [s for s in T.splits(24) if len(s) == 3 and s[2] > 1 and not all(r % 2 == 0 for r in s) and [r for r in s if r % 2 == 0][0] >= 4]
def famA(n, sp):
    x = [r for r in sp if r % 2 == 0][0]; y, z = [r for r in sp if r % 2]; pf = lib24t.ppfac(n); a = tlib24.v3(n); res = {}; alt = rng.random() < 0.4
    for p_, q in pf:
        if p_ == 3: continue
        cl = rng.sample(range(p_), p_)
        if p_ == 5 and sp == (9, 9, 6) and alt: xs = [cl[0], cl[1], cl[2], cl[3], cl[4], cl[4]]; ys = [c for c in cl[:4] for _ in (0, 1)] + [cl[4]]; zs = list(ys)      # the second family: Y u Z is (4,4,4,4,2) modulo 5, X is (1,1,1,1,2)
        elif p_ == 5: xs = [cl[0]] * (x - 4) + cl[1:5]; ys = [cl[0]] * y; zs = [cl[0]] * z
        elif p_ == 7 and x == 6 and rng.random() < 0.5: xs = cl[1:7]; ys = [cl[0]] * y; zs = [cl[0]] * z
        else: xs = [cl[0]] * x; ys = [cl[0]] * y; zs = [cl[0]] * z
        res[q] = xs + ys + zs
    c3 = [0] * x + [1] * y + [2] * z
    B = [tlib24.crt([(3 ** a, (c3[i] + 3 * rng.randrange(3 ** (a - 1))) % 3 ** a)] + [(q, res[q][i]) for p_, q in pf if p_ != 3]) for i in range(24)]
    for _ in range(rng.choice([0, 0, 1, 2, 3])):
        i = rng.randrange(24); p_, q = rng.choice([pq for pq in pf if pq[0] != 3]); B[i] = tlib24.crt([(qq, rng.randrange(q) if qq == q else B[i] % qq) for pp, qq in pf])
    return B
def famB(n, sp):
    pf = lib24t.ppfac(n); a = tlib24.v3(n); rest = [q for p_, q in pf if p_ != 3]; pal = {q: rng.sample(range(q), rng.randint(1, min(q, 3))) for q in rest}; B = []
    for c, r in zip(rng.sample(range(3), len(sp)), sp):
        units = ([3] if r % 2 and r >= 3 else [1] if r == 1 else []) + [2] * ((r - (3 if r % 2 and r >= 3 else 1 if r == 1 else 0)) // 2)
        for dg, k in zip(tlib24.tree(rng, len(units), 1, a - 1), units):
            base = (c + 3 * sum(d * 3 ** t for t, d in enumerate(dg))) % 3 ** (a - 1); top = rng.randrange(3); rs = [(q, rng.choice(pal[q])) for q in rest]
            if k == 3: B += [tlib24.crt([(3 ** a, base + 3 ** (a - 1) * t)] + rs) for t in range(3)]
            else: B += [tlib24.crt([(3 ** a, base + 3 ** (a - 1) * top)] + rs)] * k
    return B
nb = {'A': 0, 'B': 0}; per = {}; bestn = (0, None)
while time.time() - t0 < secs:
    if rng.random() < 0.45:
        fam = 'A'; n = rng.choice([105, 315, 525, 1155, 945]); sp = (9, 9, 6) if rng.random() < 0.4 else rng.choice(mixed); B = famA(n, sp)
    else:
        fam = 'B'; n = rng.choice([45, 135, 315, 405, 945, 2835, 1215, 189]); sp = rng.choice(T.splits(24)); B = famB(n, sp)
    if len(B) != 24: continue
    p = Q.check_row(B, n); nb[fam] += 1
    assert (p["split"] != (17, 7) or p["IIIF"] <= 429632) and (p["split"] != (15, 9) or p["IIIF"] <= 420864), ("OS'", B, n, p["IIIF"])        # Remark OS'
    if p['split'] == (9, 9, 6) and p.get('IIn', 0) > bestn[0]: bestn = (p['IIn'], (n, sorted(B), p['II']))
    k = per.setdefault(p['split'], [0, 0, 0, 0, 0])
    k[0] += 1; k[1] = max(k[1], p['IIrest'] if 'IIrest' in p else p['IIoutN'] if len(p['split']) == 2 else p['II']); k[2] = max(k[2], p['IIIF']); k[3] = max(k[3], p['Np']); k[4] = max(k[4], p['bad'] - p['F0'])
print('families, seed %d: %d multisets of family A and %d of family B in %.0f seconds, %d first splits met; no assertion failed' % (seed, nb['A'], nb['B'], time.time() - t0, len(per)))
print('   rows in which a signing of II (outside F_0 and E; for two classes: outside F_0 and N\') was met: %d; rows in which a signing of III outside F_0 was met: %d' % (sum(1 for k in per.values() if k[1]), sum(1 for k in per.values() if k[2])))
for sp in sorted(per, reverse=True):
    k = per[sp]; row = Q.ROWS[sp]; print('   %s: %d multisets; largest "II other" %d (column %d), III outside F_0 %d (column %d), N\' %d, bad outside F_0 %d (row %d)' % (str(sp).replace(' ', '').replace(',)', ')'), k[0], k[1], row[3], k[2], row[5], k[3], k[4], row[8]))
print('   the largest number met of signings of II with unequal sums of the two classes of nine, for (9,9,6): %d of 34816 at (modulus, multiset, |II|) %s' % bestn)
