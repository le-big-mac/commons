"""R1244: tests of Lemma H44 and Lemma S44 (B one full group (4,4,4,4,4) at a level of 5).
part A (KIND = A): multisets A of sixteen elements on moduli prime to 3, all in one class modulo 5^(i-1) (i = 1 or 2),
  with at most four elements in each class modulo 5^i; N'(A) from the definition (all 2^16 signings).  ASSERTED:
  vector (4,4,4,2,2): the signings outside F_0 bad at 5^i are the 128 with five equal sums +-2, and at most 8 others are in N'(A);
  vectors (4,4,4,4,0), (4,4,4,3,1), (4,4,3,3,2): |N'(A)| <= 8;   vector (4,3,3,3,3): |N'(A)| <= 10.
part B (KIND = B): multisets B of twenty elements on Z_(3m) with classes (12,4,4) modulo 3 that are one full group
  (4,4,4,4,4) at level 1 or 2 of 5; pieces by p20.pieces(check=True).  ASSERTED: |S'| <= 224; |S'| <= 60 unless both
  Y and Z have two elements in each of two classes modulo 5^i; |S'| + |N'(B)| <= 2402; |N'(B)| <= 2178.
usage: t_h44.py KIND SEED SECONDS"""
import sys, time, random
import numpy as np
from collections import Counter
import lib20, p20
from p20 import full_signs
kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); rng = random.Random(seed)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
SH7 = [(4, 2, 2, 2, 2, 2, 2)] * 4 + [(10, 1, 1, 1, 1, 1, 1)] * 2 + [(7, 4, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (6, 3, 3, 1, 1, 1, 1), (4, 4, 4, 1, 1, 1, 1), (3, 3, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2, -2), (3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (8, 8), (16,), (12, 4), (4, 3, 3, 3, 3)]
SH11 = [(6,) + (1,) * 10] * 3 + [(4, 3) + (1,) * 9, (4,) + (1,) * 10 + (-2,), (1,) * 11 + (-5,), (16,), (12, 4)]
SH13 = [(4,) + (1,) * 12, (16,), (12, 4)]
def labels(shape, q, m, pairs):
    out = []; c = 0
    for s in shape:
        if s > 0: out += [c % q] * s; c += 1
        else: out += [rng.randrange(max(c, 1)) % q] * (-s)
    out = (out + out)[:m]
    if pairs and all(out[2 * k] == out[2 * k + 1] for k in range(m // 2)):
        pr = [out[2 * k] for k in range(m // 2)]; rng.shuffle(pr); return [x for x in pr for _ in (0, 1)]
    rng.shuffle(out); return out
VEC = [(4, 4, 4, 2, 2)] * 3 + [(4, 4, 4, 4, 0)] * 3 + [(4, 4, 4, 3, 1)] * 3 + [(4, 4, 3, 3, 2)] * 3 + [(4, 3, 3, 3, 3)] * 4
A16 = full_signs(16); SUM16 = A16.sum(axis=1, dtype=np.int64)
def partA():
    cnt = Counter(); top = {}; t0 = time.time()
    while time.time() - t0 < secs:
        a = list(rng.choice(VEC)); rng.shuffle(a); lev = rng.choice([1, 1, 2]); q5 = 5 ** lev
        q = rng.choice([7, 7, 7, 11, 13]); ex = rng.choice([1, 1, 7, 11, 13]); mods = [q] + ([ex] if ex not in (1, q) or (ex == 7 and q == 7) else [])
        if mods == [7, 7]: mods = [49]
        n = q5
        for x in mods: n *= x
        l5 = [c for c, s in enumerate(a) for _ in range(s)]; pairs = rng.random() < 0.5
        if rng.random() < 0.5: rng.shuffle(l5)
        lq = labels(rng.choice({7: SH7, 11: SH11, 13: SH13}[q]), q, 16, pairs)
        if rng.random() < 0.4: lq.sort()
        B = []; pal = {}
        for x5, xq in zip(l5, lq):
            res = [(q5, (x5 if lev == 1 else 3 + 5 * x5))]
            if mods[0] == 49: res.append((49, xq + 7 * pal.setdefault(('49', xq), rng.randrange(7) if rng.random() < 0.3 else 0)))
            else: res.append((q, xq))
            for x in mods[1:]: res.append((x, pal.setdefault((x, x5 if rng.random() < 0.5 else xq), rng.randrange(x) if rng.random() < 0.4 else 0)))
            B.append(crt(res))
        bad = {d: lib20.bad_at(B, d, A16) for d in lib20.divisors(n) if d > 1}
        Np = np.zeros(1 << 16, dtype=bool)
        for d in bad: Np |= bad[d]
        Np &= SUM16 != 0; key = tuple(sorted(a, reverse=True)); nN = int(Np.sum()); cnt[key] += 1
        if key == (4, 4, 4, 2, 2):
            N5 = bad[q5] & (SUM16 != 0)
            sums = np.array([A16[:, [k for k in range(16) if l5[k] == c]].sum(axis=1, dtype=np.int64) for c in range(5)])
            five = (np.abs(sums[0]) == 2) & (sums == sums[0][None, :]).all(axis=0)
            assert (N5 == five).all() and int(N5.sum()) == 128, ('H44 (a) N_5', B, n)
            assert int((Np & ~N5).sum()) <= 8, ('H44 (a) others', B, n); val = int((Np & ~N5).sum())
        elif key == (4, 3, 3, 3, 3): assert nN <= 10, ('H44 (c)', B, n, nN); val = nN
        else: assert nN <= 8, ('H44 (b)', B, n, nN, key); val = nN
        if val > top.get(key, (-1,))[0]: top[key] = (val, n, sorted(B))
    print('part A, seed %d, %.0f seconds: multisets by vector %s; no assertion failed' % (seed, time.time() - t0, dict(cnt)))
    for key in top: print('   vector %s: largest number met (for (4,4,4,2,2): of signings of N\' outside N_5; else |N\'|): %d on Z_%d %s' % (key, top[key][0], top[key][1], top[key][2]))
S7 = [(4, 4, 4, 2, 2, 2, 2)] * 3 + [(8, 2, 2, 2, 2, 2, 2)] * 3 + [(6, 4, 2, 2, 2, 2, 2), (4, 4, 4, 4, 4), (8, 4, 4, 4), (10, 2, 2, 2, 2, 2), (20,)]
def partB():
    cnt = Counter(); top = {}; t0 = time.time()
    def note(key, val, n, B, r):
        if val > top.get(key, (-1,))[0]: top[key] = (val, n, sorted(B), {x: r[x] for x in ('out', 'S', 'N', 'SuN', 'WY', 'WZ')})
    while time.time() - t0 < secs:
        lev = rng.choice([1, 1, 1, 2]); q5 = 5 ** lev; m = q5 * rng.choice([1, 7, 7, 7, 7, 11, 13, 77]); n = 3 * m
        pairs = rng.random() < 0.75
        if pairs:                                              # ten pairs: six of C, two of Y, two of Z; classes modulo 5 of the pairs
            r = rng.random(); cls5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
            if r < 0.3: yz = [0, 1, 0, 1]
            elif r < 0.55: yz = [0, 1, 0, 2]
            elif r < 0.8: yz = [0, 1, 2, 3]
            elif r < 0.9: yz = [0, 0, 1, 2]
            else: yz = [0, 0, 1, 1]
            rest = list(cls5)
            for x in yz: rest.remove(x)
            rng.shuffle(rest); l5 = [x for x in rest + yz for _ in (0, 1)]
        else:
            l5 = [c for c in range(5) for _ in range(4)]; rng.shuffle(l5)
        s7 = rng.choice(S7); r = rng.random()
        if pairs:
            lab = [c for c, s in enumerate(s7) for _ in range(s // 2)]; rng.shuffle(lab)
            if r < 0.4 and s7[0] >= 4:                         # C u Y is (4,2^6) at 7 with Y the class of four, when the shape allows
                lab = sorted(lab, key=lambda c: (s7[c] != 4 and s7[c] != 8, rng.random())); lab = lab[4:] + lab[:4] if s7[0] == 8 else lab[2:8] + lab[:2] + lab[8:]
            l7 = [x for x in lab for _ in (0, 1)]
        else:
            l7 = [c for c, s in enumerate(s7) for _ in range(s)]; rng.shuffle(l7)
        B = []; pal = {}
        for k in range(20):
            res = [(3, 0 if k < 12 else 1 if k < 16 else 2), (q5, l5[k] if lev == 1 else 2 + 5 * l5[k])]
            for q in (7, 11, 13):
                if m % q == 0: res.append((q, l7[k] % q if q == 7 else pal.setdefault((q, l7[k] if rng.random() < 0.5 else l5[k]), rng.randrange(q) if rng.random() < 0.3 else 0)))
            B.append(crt(res))
        rr = p20.pieces(B, n, check=True); assert rr['split'] == (12, 4, 4)
        kY = tuple(sorted(Counter(l5[12:16]).values(), reverse=True)); kZ = tuple(sorted(Counter(l5[16:20]).values(), reverse=True))
        both = kY == (2, 2) and kZ == (2, 2); cnt[(kY, kZ) if kY <= kZ else (kZ, kY)] += 1
        assert rr['S'] <= 224 and rr['N'] <= 2178 and rr['S'] + rr['N'] <= 2402, ('S44', B, n, rr['S'], rr['N'])
        if not both: assert rr['S'] <= 60, ('S44 not both', B, n, rr['S'], kY, kZ)
        note('|S\'| when Y and Z are both 2 + 2', rr['S'], n, B, rr) if both else note('|S\'| otherwise', rr['S'], n, B, rr)
        note('|S\'| + |N\'|', rr['S'] + rr['N'], n, B, rr); note('|S\' u N\'|', rr['SuN'], n, B, rr); note('|N\'|', rr['N'], n, B, rr)
    print('part B, seed %d, %.0f seconds: multisets by the vectors of Y and Z %s; no assertion failed' % (seed, time.time() - t0, dict(cnt)))
    for key in top: print('   largest %s: %d on Z_%d %s %s' % (key, top[key][0], top[key][1], top[key][2], top[key][3]))
partA() if kind == 'A' else partB()
