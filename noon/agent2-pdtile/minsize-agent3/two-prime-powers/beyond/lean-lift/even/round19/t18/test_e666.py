"""T18: test of Lemma E666 and of the sum |S'| + |N'(B)| on multisets with the 3-split (6,6,6) on moduli 3*m,
m prime to 3 (no deeper level of 3, so III is empty and Bad outside F0 = E + S' + N').  Exact (lib18.bad_at).
For every multiset: E = signings bad at 3 with three equal class sums not 0 (ASSERTED: exactly 7184);
S' = signings bad at some d with 3 | d, outside F0, with class sums not all equal (ASSERTED: at most 96);
N' = signings bad at some d prime to 3, outside F0 (ASSERTED: at most 544; at most P5 + 288, P5 the number of
signings outside F0 bad at 5 or 25; at most P5 + 32 if 168 < P5 <= 256: Lemma N18 (c), (d)).  ASSERTED for EVERY
multiset: |S'| + |N'| <= 552 (Lemma E666 (7)).
If the multiset is one full group of one of the five structures at level 1 or 2 of 5 (ASSERTED: |S'| at most
8, 32, 66, 66, 66; |N'| at most 544, 512, 482, 480, 484; |S'| + |N'| at most 552).
For the other multisets the largest |S'| + |N'| met is also printed.
The residues modulo 5: a structure (the five heavy ones, or one with two elements outside, or two odd groups, or
random), dealt to the three classes of six either at random or 'targeted' (one class gets s minus a permutation
of (4,2,2,2,2) when that is possible).  usage: test_e666.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib18, tables18
from collections import Counter
seed, SECS = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
A = lib18.signs(18); SUM = A.sum(axis=1, dtype=np.int64)
HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
OTHER = [(6, 3, 3, 3, 3), (5, 4, 3, 3, 3), (4, 4, 4, 3, 3), (4, 4, 4, 2, 2, 2), (6, 4, 2, 2, 2, 2), (9, 1, 1, 1, 1, 5), (7, 3, 1, 1, 1, 5), (5, 5, 2, 2, 2, 2), (4, 4, 2, 2, 2, 4), (8, 2, 2, 2, 2, 2)]
P7 = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (12, 1, 1, 1, 1, 1, 1), (9, 4, 1, 1, 1, 1, 1), (4, 2, 2, 2, 2, 2, 2, 2), (10, 3, 1, 1, 1, 1, 1)]
def deal5(pat):
    """residues modulo 5 for the 18 elements (elements 0-5, 6-11, 12-17 are the three classes of six)"""
    r = [k % 5 if k < 5 else rng.randrange(5) for k, sz in enumerate(pat) for _ in range(sz)]
    mode = rng.random()
    if mode < 0.35: rng.shuffle(r); return r
    if mode < 0.6:
        pairs = [r[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pairs); return [x for p in pairs for x in p]
    # targeted: class 0 gets s - (a permutation of (4,2,2,2,2)) if possible
    s = list(pat[:5]); perms = [p for p in set(tuple(4 if t == j else 2 for t in range(5)) for j in range(5)) if all(s[t] - p[t] >= 0 for t in range(5)) and sum(s) == 18]
    if not perms: rng.shuffle(r); return r
    p = rng.choice(perms); k0 = [s[t] - p[t] for t in range(5)]
    rest = [t for t in range(5) for _ in range(p[t])]
    if rng.random() < 0.5:
        prs = [rest[i:i + 2] for i in range(0, 12, 2)]; rng.shuffle(prs); rest = [x for q in prs for x in q]
    else: rng.shuffle(rest)
    return [t for t in range(5) for _ in range(k0[t])] + rest
MIDLIST = [((4, 4, 4, 2, 2), (2,)), ((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ((6, 4, 2, 2, 2), (2,)), ((8, 2, 2, 2, 2), (2,)), ((7, 3, 1, 1, 1), (1, 1, 1, 1, 1)),
           ((7, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ((5, 5, 1, 1, 1), (1, 1, 1, 1, 1)), ((5, 1, 1, 1, 1), (5, 1, 1, 1, 1)), ((4, 4, 2, 2, 2), (4,)), ((4, 4, 2, 2, 2), (2, 2)),
           ((6, 2, 2, 2, 2), (4,)), ((5, 3, 3, 1, 1), (1, 1, 1, 1, 1)), ((5, 3, 1, 1, 1), (3, 1, 1, 1, 1)), ((5, 1, 1, 1, 1), (3, 3, 1, 1, 1))]
def two_group25():
    """18 residues modulo 25: two classes modulo 5 (two groups at level 2), each with the given subclass sizes"""
    ga, gb = rng.choice(MIDLIST); d0, d1 = rng.sample(range(5), 2); out = []
    for d, sizes in ((d0, ga), (d1, gb)):
        subs = rng.sample(range(5), len(sizes))
        for sub, sz in zip(subs, sizes): out += [d + 5 * sub] * sz
    assert len(out) == 18
    return out
def crt(n, res):
    x = 0
    for q, rr in res.items(): x = (x + (n // q) * pow(n // q, -1, q) * rr) % n
    return x
mid = [0, 0]; last = [0, 0, 0]
t0 = time.time(); cnt = 0; heavy = Counter(); hmaxS = Counter(); hmaxSum = Counter(); omax = (0, None); oS = 0; ocnt = 0; bigS = Counter()
while time.time() - t0 < SECS:
    q5 = rng.choice([5, 5, 5, 25]); q7 = rng.choice([1, 7, 7, 7]); q11 = rng.choice([1, 1, 1, 11]); n = 3 * q5 * q7 * q11
    kind = rng.random()
    pat = rng.choice(HEAVY) if kind < 0.6 else (rng.choice(OTHER) if kind < 0.9 else None)
    r5 = deal5(pat) if pat else [rng.randrange(5) for _ in range(18)]
    if q5 == 25 and rng.random() < 0.5: r5 = two_group25(); rng.shuffle(r5) if rng.random() < 0.7 else None; pat = None
    elif q5 == 25:
        if pat and rng.random() < 0.5: r5 = [5 * x + rng.randrange(1) for x in r5] if rng.random() < 0.5 else [x + 5 * rng.randrange(5) for x in r5]
        else: r5 = [x + 5 * rng.choice([0, 0, rng.randrange(5)]) for x in r5]
    if q7 > 1:
        p7 = rng.choice(P7); r7 = [k % 7 if k < 7 else rng.randrange(7) for k, sz in enumerate(p7) for _ in range(sz)]
        if rng.random() < 0.5:
            prs = [r7[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(prs); r7 = [x for q in prs for x in q]
        else: rng.shuffle(r7)
    B = []
    for k in range(18):
        res = {3: k // 6, q5: r5[k] % q5}
        if q7 > 1: res[7] = r7[k]
        if q11 > 1: res[11] = rng.randrange(11) if rng.random() < 0.7 else 0
        B.append(crt(n, res))
    cnt += 1
    F0 = SUM == 0; Nv = np.zeros(len(A), dtype=bool); IIv = Nv.copy(); P5v = Nv.copy()
    for d in lib18.divisors(n):
        b = lib18.bad_at(B, d, A)
        if d % 3: Nv |= b
        else: IIv |= b
        if d in (5, 25): P5v |= b
    sums = [A[:, 6 * c:6 * c + 6].sum(axis=1, dtype=np.int64) for c in range(3)]
    eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
    E = 2 * int((IIv & ~F0 & eq).sum()); S = 2 * int((IIv & ~F0 & ~eq).sum()); N = 2 * int((Nv & ~F0).sum())
    P5 = 2 * int((P5v & ~F0).sum())
    assert E == 7184 and S <= 96 and N <= 544 and S + N <= 552 and N <= P5 + 288, (B, n, E, S, N, P5)      # Lemma E666 (1), (7), Lemma N18 (c)
    if 140 < P5 <= 256: assert N <= P5 + 32, (B, n, N, P5); mid[0] += 1; mid[1] = max(mid[1], S + N)   # Lemma N18 (d), Remark N18' (ii)
    if P5 <= 168: assert S + N <= 536, (B, n, S, N, P5); last[0] += 1; last[1] = max(last[1], S + N); last[2] = max(last[2], S)   # Remark E666'
    if P5 <= 140: assert S + N <= 524 and N <= 428, (B, n, S, N, P5)
    g = None
    for i in (1, 2):
        if q5 % 5 ** i == 0 and len(set(b % 5 ** (i - 1) for b in B)) == 1:
            h = tuple(sorted(Counter(b % 5 ** i for b in B).values(), reverse=True))
            if h in tables18.E666S: g = h
    if g:
        assert S <= tables18.E666S[g] and N <= tables18.N18BIG[g] and S + N <= 552, (B, n, g, S, N)
        heavy[g] += 1; hmaxS[g] = max(hmaxS[g], S); hmaxSum[g] = max(hmaxSum[g], S + N)
    else:
        ocnt += 1; oS = max(oS, S)
        if S + N > omax[0]: omax = (S + N, (S, N, n, sorted(B)))
    if S: bigS[S] += 1
print('seed %d: %d multisets with the 3-split (6,6,6) on moduli 3*m, %.0f seconds; all assertions passed' % (seed, cnt, time.time() - t0))
print('the five structures (multisets; largest |S′| met; largest |S′| + |N′| met): ' + '; '.join('%s: %d; %d; %d' % (g, heavy[g], hmaxS[g], hmaxSum[g]) for g in HEAVY))
print('the other multisets: %d; largest |S′| met %d; largest |S′| + |N′| met %d (as |S′| %d, |N′| %d on Z_%d: %s)' % ((ocnt, oS, omax[0]) + omax[1]))
print('of them with more than 168 and at most 256 signings outside sum 0 at the powers of 5 (Lemma N18 (d): asserted |N′| at most that number + 32): %d multisets, largest |S′| + |N′| met %d' % tuple(mid))
print('added after the reports: asserted |S′| + |N′| <= 536 for the %d multisets with at most 168 such signings (largest sum met %d, largest |S′| met %d), <= 524 and |N′| <= 428 with at most 140; |N′| at most that number + 32 between 141 and 256' % tuple(last))
print('values of |S′| other than 0 with their numbers of multisets: %s' % sorted(bigS.items()))
