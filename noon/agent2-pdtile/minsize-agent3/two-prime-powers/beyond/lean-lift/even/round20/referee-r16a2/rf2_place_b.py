# Second look.  Counts against Remark R20''' (1), Remark H20' and Remark V18' on the family of the record on Z_2835:
# its ten pairs keep their residues modulo 81 (so the 3-tree, with C of 3-split (6,6,4)); the residues modulo 5 and 7
# are dealt again.  rf.analyse20 (the referee's own counter, every divisor) asserts the cover, Lemma I20, Lemma W20.
#  family A (R20'''): modulo 5 as the record (P u P' is the class 4); modulo 7 every partition of the ten pairs with
#     sizes (4,4,4,2,2,2,2) in which (a) P and P' are one class of four [all 210], (b) P and P' lie in two different
#     classes of four [a random sample], (c) another [a random sample].  ASSERTED: Bad outside F_0 = 34434 only in (a).
#  family B (H20' (beta)): modulo 5 two pairs to a class, P and P' in different classes; modulo 7 a random partition of
#     sizes (4,4,4,2,2,2,2).  ASSERTED: |S| <= 32.
#  family C (H20' (gamma), V18'): P and P' each have one element in the class a and one in the class b modulo 5 (their
#     two elements differ modulo 5 only).  ASSERTED: |S| <= 64, |N'(A)| <= 32, |N'(A')| <= 32.
# usage: rf2_place.py A seconds | BC seconds
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

which = sys.argv[1]; secs = float(sys.argv[2])
rng = np.random.default_rng(21 if which == 'A' else 22)
n = 2835
R81 = [36, 60, 33, 21, 54, 21, 45, 6, 13, 59]        # the eight pairs of C, then P (class 1 modulo 3), P' (class 2)
R5 = [1, 0, 2, 3, 1, 0, 2, 3, 4, 4]
R7 = [1, 4, 0, 6, 2, 5, 6, 1, 3, 3]

def crt3(a, b, c):
    # x = a mod 81, b mod 5, c mod 7
    for x in range(a, n, 81):
        if x % 5 == b and x % 7 == c: return x

def build(r5, r7, r5b=None):
    # r5b: second residues modulo 5 of the two elements of P and P' (family C)
    B = []
    for i in range(10):
        x = crt3(R81[i], r5[i], r7[i])
        y = x if (r5b is None or i < 8) else crt3(R81[i], r5b[i - 8], r7[i])
        B += [x, y]
    return B

def sizes(B, q):
    c = {}
    for b in B: c[b % q] = c.get(b % q, 0) + 1
    return tuple(sorted(c.values(), reverse=True))

t0 = time.time()
rec = build(R5, R7)
assert sorted(rec) == sorted([36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598])
if which == 'A':
    def r7_of(blocks):
        r7 = [None] * 10; lab = 0
        for bl in blocks:
            for i in bl: r7[i] = lab
            lab += 1
        for i in range(10):
            if r7[i] is None: r7[i] = lab; lab += 1
        assert lab == 7
        return r7
    cases = []
    two = list(itertools.combinations(range(8), 2))
    for x in range(len(two)):
        for y in range(x + 1, len(two)):
            if not set(two[x]) & set(two[y]): cases.append(('a', [(8, 9), two[x], two[y]]))
    na = len(cases)
    allb = [('b', [(8, i), (9, j), kl]) for i in range(8) for j in range(8) if i != j for kl in itertools.combinations([t for t in range(8) if t not in (i, j)], 2)]
    nb = len(allb)
    idx = rng.permutation(nb)
    cases = [allb[t] for t in range(nb)]   # second run: every partition of kind (b), and no other
    # (c): P a class of two by itself or with P' elsewhere
    for _ in range(0):
        perm = [int(t) for t in rng.permutation(10)]
        bl = [tuple(sorted(perm[0:2])), tuple(sorted(perm[2:4])), tuple(sorted(perm[4:6]))]
        inblock = {i for b in bl for i in b}
        if (8, 9) in bl or (8 in inblock and 9 in inblock): continue
        cases.append(('c', bl))
    stats = {}; done = 0; top = {}
    for typ, bl in cases:
        if time.time() - t0 > secs: break
        B = build(R5, r7_of(bl))
        assert sizes(B, 5) == (4, 4, 4, 4, 4) and sizes(B, 7) == (4, 4, 4, 2, 2, 2, 2)
        r = rf.analyse20(B, n, rng)
        assert r['splitC'] == (6, 6, 4)
        assert r['BAD'] <= 34434
        if r['BAD'] == 34434: assert typ == 'a', ('34434 outside (a)', B)
        key = (typ, r['BAD'], r['S'], r['XW'], r['NP'], r['nA'], r['nA2'])
        stats[key] = stats.get(key, 0) + 1; done += 1
    print('family A: %d partitions counted (second run: none of the %d of (a); ALL %d of (b); none of (c)); %d seconds' % (done, na, nb, time.time() - t0))
    print('by kind: (kind, Bad outside F_0, S, X_W, N\'(B), N\'(A), N\'(A\')): number of partitions')
    for key in sorted(stats, key=lambda k: (k[0], -k[1])): print('  ', key, stats[key])
    print('counted by kind:', {t: sum(v for k, v in stats.items() if k[0] == t) for t in 'abc'})
else:
    cntB = cntC = 0; maxB = 0; maxC = 0; maxNA = 0; histB = {}; histC = {}
    while time.time() - t0 < secs:
        perm7 = [int(t) for t in rng.permutation(10)]
        r7 = [None] * 10
        for lab, grp in enumerate([perm7[0:2], perm7[2:4], perm7[4:6], perm7[6:7], perm7[7:8], perm7[8:9], perm7[9:10]]):
            for i in grp: r7[i] = lab
        cp = [int(t) for t in rng.permutation(8)]; cls = [int(t) for t in rng.permutation(5)]
        r5 = [None] * 10
        if rng.random() < 0.5:
            # family B: P with cp[0] in the class cls[0], P' with cp[1] in cls[1]
            r5[8] = cls[0]; r5[cp[0]] = cls[0]; r5[9] = cls[1]; r5[cp[1]] = cls[1]
            for t in range(3):
                r5[cp[2 + 2 * t]] = cls[2 + t]; r5[cp[3 + 2 * t]] = cls[2 + t]
            B = build(r5, r7)
            assert sizes(B, 5) == (4, 4, 4, 4, 4)
            r = rf.analyse20(B, n, rng)
            assert r['S'] <= 32, ("H20' (beta)", B, r)
            cntB += 1; maxB = max(maxB, r['S']); histB[r['S']] = histB.get(r['S'], 0) + 1
            assert r['BAD'] <= 34434
        else:
            # family C: P = {a, b}, P' = {a, b} modulo 5; cp[0] in a, cp[1] in b
            a, b = cls[0], cls[1]
            r5[8] = a; r5[9] = a; r5[cp[0]] = a; r5[cp[1]] = b
            for t in range(3):
                r5[cp[2 + 2 * t]] = cls[2 + t]; r5[cp[3 + 2 * t]] = cls[2 + t]
            B = build(r5, r7, r5b=[b, b])
            assert sizes(B, 5) == (4, 4, 4, 4, 4) and sizes(B[:18], 5) == (4, 4, 4, 3, 3) and sizes(B[:16] + B[18:], 5) == (4, 4, 4, 3, 3)
            j0, cl = rf.split3(B, n)
            assert [sorted(c) for c in cl] == [list(range(16)), [16, 17], [18, 19]]
            r = rf.analyse20(B, n, rng)
            assert r['S'] <= 64, ("H20' (gamma)", B, r)
            assert r['nA'] <= 32 and r['nA2'] <= 32, ("V18'", B, r)
            cntC += 1; maxC = max(maxC, r['S']); maxNA = max(maxNA, r['nA'], r['nA2']); histC[(r['S'], r['nA'], r['nA2'])] = histC.get((r['S'], r['nA'], r['nA2']), 0) + 1
            assert r['BAD'] <= 34434
    print("family B (each pair inside a class modulo 5, two classes; C meets all five): %d multisets; asserted |S| <= 32; largest |S| met %d; values of |S|: %s" % (cntB, maxB, sorted(histB.items())))
    print("family C (P and P' each over the same two classes modulo 5): %d multisets; asserted |S| <= 64, |N'(A)|, |N'(A')| <= 32; largest |S| met %d; largest |N'(A)| or |N'(A')| met %d; (S, N'(A), N'(A')): %s" % (cntC, maxC, maxNA, sorted(histC.items())))
    print('seconds', round(time.time() - t0))
