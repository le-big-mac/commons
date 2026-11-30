"""R1244: test of the row (12,4,4) by exact counts over all 2^20 signings (p20.pieces with check=True, which ASSERTS,
signing by signing: (R0); E inside II and |E| = 26334; Lemma III12 (the part on C of a signing of III outside F_0 and N'
lies in O*(C), sums 0 on Y and Z); Lemma W20 (1) (sums, eta in N'(C u Y), eta' in N'(C u Z), |S'| <= W(C u Y), W(C u Z))).
ASSERTED here in addition, for every multiset: |O*(C)| <= the number of Statement O12+ for the 3-split of C (<= 146);
|III \\ (F_0 u N')| <= 36 |O*(C)| <= 5256; W(C u Y), W(C u Z) <= 600, so |S'| <= 600; |N'| <= 2178;
bad outside F_0 <= 26334 + 5256 + 600 + 2178 = 34368.
usage: t_row.py SEED SECONDS KIND      KIND: near | gen | built | all"""
import sys, time, random
import numpy as np
from collections import Counter
import lib20, p20
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed)
O12 = {(12,): 0, (11, 1): 0, (10, 2): 84, (9, 3): 126, (8, 4): 48, (7, 5): 144, (6, 6): 84, (10, 1, 1): 92, (9, 2, 1): 0, (8, 3, 1): 78, (8, 2, 2): 146,
       (7, 4, 1): 70, (7, 3, 2): 98, (6, 5, 1): 80, (6, 4, 2): 144, (6, 3, 3): 126, (5, 5, 2): 96, (5, 4, 3): 140, (4, 4, 4): 130}
NAMED = [(2835, [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533]),
         (2835, [215, 276, 972, 972, 1071, 1071, 1160, 1160, 1269, 1269, 2034, 2034, 2105, 2166, 2388, 2388, 2455, 2455, 2455, 2455])]
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def near():
    n, B = rng.choice(NAMED); B = list(B)
    for _ in range(rng.randint(1, 3)):
        i = rng.randrange(20); r = rng.random()
        if r < 0.4: x = 3 * rng.randrange(n // 3) + B[i] % 3
        elif r < 0.7:
            p = rng.choice([3, 3, 5, 7]); x = (B[i] + (n // p) * rng.randrange(1, p)) % n
            if (x - B[i]) % 3: x = (B[i] + 3 * (n // 81) * rng.randrange(1, 27)) % n
        else:
            j = rng.randrange(20); x = B[j] if (B[j] - B[i]) % 3 == 0 else B[i]
        for jx in [jj for jj in range(20) if B[jj] == B[i]][:rng.choice([1, 2, 2, 2])]: B[jx] = x
    return n, B
def gen():
    n = rng.choice([135, 405, 945, 945, 2835, 2835, 315, 525, 1155]); qs = [q for p, q in lib20.ppfac(n)]; q3 = qs[0]; B = []
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, 6))) for q in qs if q % 3}
    pal3 = [3 * x for x in rng.sample(range(q3 // 3), rng.randint(1, min(q3 // 3, 6)))]
    for r, k in zip(rng.sample(range(3), 3), (12, 4, 4)):
        left = k
        while left:
            x = crt([(q3, (r + rng.choice(pal3)) % q3)] + [(q, rng.choice(pal[q]) if rng.random() < 0.9 else rng.randrange(q)) for q in pal])
            t = 2 if left >= 2 and rng.random() < 0.8 else 1
            B += [x] * t; left -= t
    return n, B
T3 = [  # 3-adic digits (after the first) of the six pairs of C: templates
    [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)],        # (6,4,2), then (2,2,2), (2,2)
    [(0, 0), (0, 1), (0, 2), (1, 0), (1, 0), (2, 0)],        # (6,4,2), then (2,2,2), (4)
    [(0, 0), (0, 0), (0, 1), (0, 2), (1, 0), (2, 0)],        # (8,2,2), then (4,2,2)
    [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)],        # (4,4,4)
    [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)],        # (6,6)
    [(0, 0), (0, 0), (0, 0), (0, 0), (1, 0), (2, 0)],        # (8,2,2), the eight in one class modulo 27
    [(0, 0), (0, 1), (0, 1), (0, 2), (1, 0), (2, 0)]]
S5 = [(4, 4, 4, 4, 4)] * 4 + [(6, 4, 4, 4, 2)] * 2 + [(6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 4, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (8, 4, 4, 4), (6, 6, 4, 4), (8, 8, 2, 2)]
S7 = [(4, 4, 4, 2, 2, 2, 2)] * 4 + [(8, 2, 2, 2, 2, 2, 2)] * 4 + [(6, 4, 2, 2, 2, 2, 2), (4, 4, 4, 4, 4), (8, 4, 4, 4), (6, 6, 2, 2, 2, 2)]
def assign(shape, q, force):
    """residues modulo q for the ten pairs (six of C, two of Y, two of Z) with the class sizes of shape; force: Y and Z
    together fill (or lie in) one class when a class of eight exists, else each of Y, Z lies in one class of four"""
    lab = [c for c, s in enumerate(shape) for _ in range(s // 2)]; rng.shuffle(lab)
    if force:
        big = [c for c, s in enumerate(shape) if s >= 8]; four = [c for c, s in enumerate(shape) if s >= 4]
        rest = list(lab)
        if big and rng.random() < 0.8:
            c = rng.choice(big); yz = [c] * 4
        elif len(four) >= 2:
            a, b = rng.sample(four, 2); yz = [a, a, b, b]
        else: return lab
        for x in yz: rest.remove(x)
        rng.shuffle(rest); lab = rest + yz
    return lab
def built():
    n = rng.choice([945, 2835, 2835, 2835, 1575, 6615]); a = p20.v3(n); m = n // 3 ** a
    tpl = [list(t) for t in rng.choice(T3)]
    if rng.random() < 0.3:
        k = rng.randrange(6); tpl[k] = (rng.randrange(3), rng.randrange(3))
    third = [rng.randrange(3) if rng.random() < 0.3 else 0 for _ in range(6)]
    if rng.random() < 0.5:                                            # split the classes of four of the template at the third digit
        seen = {}
        for k in range(6): third[k] = seen.setdefault(tuple(tpl[k]), -1) + 1; seen[tuple(tpl[k])] = third[k]
    d3 = []
    for k in range(6): d3.append(0 + 3 * tpl[k][0] + 9 * tpl[k][1] + 27 * third[k])
    for cls in (1, 2):
        dd = [rng.randrange(3), rng.randrange(3), rng.randrange(3)]; r = rng.random()
        y1 = cls + 3 * dd[0] + 9 * dd[1] + 27 * dd[2]
        y2 = y1 if r < 0.5 else (cls + 3 * dd[0] + 9 * dd[1] + 27 * ((dd[2] + 1) % 3) if r < 0.75 else cls + 3 * dd[0] + 9 * ((dd[1] + 1) % 3) + 27 * dd[2] if r < 0.9 else cls + 3 * ((dd[0] + 1) % 3))
        d3 += [y1, y2]
    force = rng.random() < 0.5
    l5 = assign(rng.choice(S5), 5, force); l7 = assign(rng.choice(S7), 7, force and rng.random() < 0.7)
    B = []
    for k in range(10):
        res = [(3 ** a, d3[k] % 3 ** a)]
        if m % 5 == 0: res.append((25 if m % 25 == 0 else 5, l5[k]))
        if m % 7 == 0: res.append((49 if m % 49 == 0 else 7, l7[k]))
        x = crt(res)
        if rng.random() < 0.04: B += [x, (x + 3 * rng.randrange(n // 3)) % n]
        else: B += [x, x]
    return n, B
t0 = time.time(); cnt = Counter(); top = {}; k = 0; skipped = 0
def note(key, val, n, B, r):
    if val > top.get(key, (-1,))[0]: top[key] = (val, n, sorted(B), {x: r[x] for x in ('out', 'E', 'S', 'N', 'III', 'III-N', 'SuN', 'Ostar', 'splitC', 'WY', 'WZ')})
kinds = ['near', 'gen', 'built'] if kind == 'all' else [kind]
while time.time() - t0 < secs:
    if k < len(NAMED): n, B = NAMED[k]; fam = 'named'
    else:
        fam = kinds[k % len(kinds)]; n, B = {'near': near, 'gen': gen, 'built': built}[fam]()
    k += 1
    j0, cls = p20.split3(B, n)
    if j0 is None or tuple(len(c) for c in cls) != (12, 4, 4): skipped += 1; continue
    r = p20.pieces(B, n, check=True); cnt[fam] += 1
    assert r['Ostar'] <= O12[tuple(sorted(r['splitC'][1], reverse=True))] <= 146, ('O12+', B, n, r['Ostar'], r['splitC'])
    assert r['III-N'] <= 36 * r['Ostar'] <= 5256, ('III12', B, n)
    assert r['WY'] <= 600 and r['WZ'] <= 600 and r['S'] <= 600, ('W20', B, n, r['WY'], r['WZ'])
    assert r['N'] <= 2178 and r['out'] <= 34368, ('row', B, n, r['N'], r['out'])
    for key in ('out', 'S', 'N', 'III', 'III-N', 'SuN', 'Ostar', 'S-N'): note(key, r[key], n, B, r)
    note('S + N', r['S'] + r['N'], n, B, r); note('min(WY, WZ)', min(r['WY'], r['WZ']), n, B, r); note('rest = |S u III u N| outside E', r['rest'], n, B, r)
print('seed %d kind %s: %s multisets with first split (12,4,4) in %.0f seconds (%d drawn with another split and skipped); no assertion failed' % (seed, kind, dict(cnt), time.time() - t0, skipped))
for key in top: print('   largest %s: %d on Z_%d %s %s' % (key, top[key][0], top[key][1], top[key][2], top[key][3]))
