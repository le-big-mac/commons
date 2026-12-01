"""R1444: test of the row (14,4,4) by exact counts over all 2^22 signings (p22.pieces with check=True, which ASSERTS,
signing by signing: the cover; E inside II and |E| = 100100; Lemma III14 with Statement Z14; Lemma W18 (1)), and
p22.assert_row, which ASSERTS for every multiset: W(C u Y), W(C u Z) <= 2400 and so |S'| <= 2400; N22's number for
|N'(B)| by the structure of 5; |S'| <= 1728 under (6,4,4,4,4); |S'| + |N'(B)| and the row at most the numbers of Theorem R1444.
usage: t_row22.py SEED SECONDS KIND      KIND: near | built | all"""
import sys, time, random
import numpy as np
from collections import Counter
import lib22, p22
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed)
NAMED = [(8505, [15, 873, 2967, 3873, 5701, 5701, 6279, 6549, 7512, 8291, 8291]), (8505, [1206, 1953, 4779, 6387, 6429, 6483, 8196, 8320, 8320, 8390, 8390]),
         (8505, [540, 1271, 1271, 1917, 2592, 4224, 5523, 7425, 7479, 8131, 8131])]
NAMED = [(n, sorted(P + P)) for n, P in NAMED]
T14X = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]      # T14's multiset on Z_945 with 4046 bad signings, 3-split (10,2,2)
NAMED.append((2835, sorted([3 * x for x in T14X] + [1] * 4 + [2] * 4)))             # tripled, with two classes of four equal elements
NAMED.append((2835, sorted([3 * x for x in T14X] + [1891] * 4 + [1892] * 4)))
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def near():
    n, B = rng.choice(NAMED); B = list(B)
    for _ in range(rng.randint(1, 3)):
        i = rng.randrange(22); r = rng.random()
        if r < 0.3: x = 3 * rng.randrange(n // 3) + B[i] % 3
        elif r < 0.7:
            p = rng.choice([3, 3, 5, 7]); x = (B[i] + (n // p) * rng.randrange(1, p)) % n
            if (x - B[i]) % 3: x = (B[i] + 3 * (n // 243) * rng.randrange(1, 81)) % n
        else:
            j = rng.randrange(22); x = B[j] if (B[j] - B[i]) % 3 == 0 else B[i]
        for jx in [jj for jj in range(22) if B[jj] == B[i]][:rng.choice([1, 2, 2, 2, 4])]: B[jx] = x
    return n, B
T3 = [  # 3-adic digits (after the first) of the seven pairs of C
    [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, 0), (0, 2, 0), (1, 0, 0), (2, 0, 0)],   # (10,2,2), the ten (6,2,2), the six (2,2,2)
    [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, 0), (0, 2, 0), (1, 0, 0), (2, 0, 0)],
    [(0, 0, 0), (0, 0, 0), (0, 1, 0), (0, 1, 0), (0, 2, 0), (1, 0, 0), (2, 0, 0)],   # (10,2,2), the ten (4,4,2)
    [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, 0), (0, 1, 1), (1, 0, 0), (2, 0, 0)],   # (10,2,2), the ten (6,4)
    [(0, 0, 0), (0, 1, 0), (0, 2, 0), (1, 0, 0), (1, 1, 0), (1, 2, 0), (2, 0, 0)],   # (6,6,2)
    [(0, 0, 0), (0, 1, 0), (0, 2, 0), (1, 0, 0), (1, 0, 1), (2, 0, 0), (2, 0, 1)],   # (6,4,4) as the planner's best
    [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 2, 0), (1, 0, 0), (1, 0, 1), (2, 0, 0)],   # (8,4,2)
    [(0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (1, 0, 0), (2, 0, 0)]]   # (10,2,2), the ten in one class
S5 = [(8, 4, 4, 4, 2)] * 4 + [(6, 4, 4, 4, 4)] * 5 + [(10, 4, 4, 2, 2)] * 2 + [(6, 6, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2), (8, 6, 4, 4), (12, 4, 4, 2), (10, 4, 4, 4)]
S7 = [(4, 4, 4, 4, 2, 2, 2)] * 4 + [(8, 4, 2, 2, 2, 2, 2)] * 4 + [(6, 4, 4, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2), (8, 8, 2, 2, 2), (12, 4, 2, 2, 2), (8, 6, 4, 4)]
def assign(shape, force):
    """labels for the eleven pairs (seven of C, two of Y, two of Z)"""
    lab = [c for c, s in enumerate(shape) for _ in range(s // 2)]; rng.shuffle(lab)
    if force:
        big = [c for c, s in enumerate(shape) if s >= 8]; four = [c for c, s in enumerate(shape) if s >= 4]; six = [c for c, s in enumerate(shape) if s >= 6]
        rest = list(lab); r = rng.random()
        if big and r < 0.5:
            c = rng.choice(big); yz = [c] * 4
        elif six and four and r < 0.75:
            c = rng.choice(six); d = rng.choice([x for x in four if x != c] or four); yz = [c, c, d, d] if rng.random() < 0.5 else [c, d, c, d]
        elif len(four) >= 2:
            a, b = rng.sample(four, 2); yz = [a, a, b, b] if rng.random() < 0.6 else [a, b, a, b]
        else: return lab
        for x in yz:
            if x not in rest: return lab
            rest.remove(x)
        rng.shuffle(rest); lab = rest + yz
    return lab
def built():
    n = rng.choice([2835, 2835, 8505, 8505, 14175, 19845, 31185, 4725]); a = lib22.v3(n); m = n // 3 ** a
    tpl = [list(t) for t in rng.choice(T3)]
    if rng.random() < 0.3:
        k = rng.randrange(7); tpl[k] = [rng.randrange(3), rng.randrange(3), rng.randrange(3)]
    if rng.random() < 0.4:                      # separate equal pairs of C at a later digit
        seen = {}
        for k in range(7):
            key = tuple(tpl[k]); t = seen.get(key, 0); seen[key] = t + 1; tpl[k] = tpl[k] + [t % 3]
    d3 = []
    for k in range(7): d3.append(sum(dg * 3 ** (e + 1) for e, dg in enumerate(tpl[k])))
    for cls in (1, 2):
        dd = [rng.randrange(3) for _ in range(4)]; r = rng.random(); y1 = cls + sum(dg * 3 ** (e + 1) for e, dg in enumerate(dd))
        if r < 0.55: y2 = y1
        else:
            e = rng.choice([1, 2, 3, 3, 4]); y2 = y1 + 3 ** e
        d3 += [y1, y2]
    force = rng.random() < 0.6
    l5 = assign(rng.choice(S5), force); l7 = assign(rng.choice(S7), force and rng.random() < 0.7)
    B = []
    for k in range(11):
        res = [(3 ** a, d3[k] % 3 ** a)]
        if m % 5 == 0:
            q = 25 if m % 25 == 0 else 5; res.append((q, (l5[k] + (5 * rng.randrange(5) if q == 25 and rng.random() < 0.15 else 0)) % q))
        if m % 7 == 0:
            q = 49 if m % 49 == 0 else 7; res.append((q, (l7[k] + (7 * rng.randrange(7) if q == 49 and rng.random() < 0.15 else 0)) % q))
        if m % 11 == 0: res.append((11, k if rng.random() < 0.8 else rng.randrange(11)))
        x = crt(res)
        if rng.random() < 0.04: B += [x, (x + 3 ** rng.randint(1, a) * (n // 3 ** a) * rng.randrange(1, 3)) % n]
        else: B += [x, x]
    return n, B
KINDS64 = [(4, 0, 0, 0, 0), (2, 2, 0, 0, 0), (2, 0, 2, 0, 0), (0, 2, 2, 0, 0), (0, 2, 0, 2, 0), (0, 0, 0, 2, 2), (2, 0, 0, 0, 2)]
def s64():
    """B one full group (6,4,4,4,4) at 5 with Y and Z of the three kinds of Lemma S64 (both sides full), mostly; pairs"""
    n = rng.choice([2835, 2835, 8505, 14175, 31185]); a = lib22.v3(n); m = n // 3 ** a
    while True:
        y = rng.choice(KINDS64); z = rng.choice(KINDS64)
        if rng.random() < 0.15: z = rng.choice([(0, 4, 0, 0, 0), (0, 0, 4, 0, 0), (2, 0, 0, 2, 0)])       # sometimes a position that is not of the three kinds
        if all(y[t] + z[t] <= (6, 4, 4, 4, 4)[t] for t in range(5)): break
    c = [(6, 4, 4, 4, 4)[t] - y[t] - z[t] for t in range(5)]
    l5 = [t for t in range(5) for _ in range(c[t] // 2)]; rng.shuffle(l5)
    l5 += [t for t in range(5) for _ in range(y[t] // 2)] + [t for t in range(5) for _ in range(z[t] // 2)]
    assert len(l5) == 11
    tpl = [list(t) for t in rng.choice(T3)]
    if rng.random() < 0.4:
        seen = {}
        for k in range(7):
            key = tuple(tpl[k]); t = seen.get(key, 0); seen[key] = t + 1; tpl[k] = tpl[k] + [t % 3]
    d3 = [sum(dg * 3 ** (e + 1) for e, dg in enumerate(tpl[k])) for k in range(7)]
    for cls in (1, 2):
        dd = [rng.randrange(3) for _ in range(4)]; y1 = cls + sum(dg * 3 ** (e + 1) for e, dg in enumerate(dd))
        d3 += [y1, y1 if rng.random() < 0.7 else y1 + 3 ** rng.choice([1, 2, 3])]
    l7 = assign(rng.choice(S7), rng.random() < 0.5); B = []
    for k in range(11):
        res = [(3 ** a, d3[k] % 3 ** a)]
        if m % 5 == 0: res.append((25 if m % 25 == 0 else 5, l5[k]))
        if m % 7 == 0: res.append((7, l7[k] % 7))
        if m % 11 == 0: res.append((11, k))
        x = crt(res); B += [x, x]
    return n, B
t0 = time.time(); cnt = Counter(); top = {}; k = 0; skipped = 0; byfive = {}
def note(key, val, n, B, r):
    if val > top.get(key, (-1,))[0]: top[key] = (val, n, sorted(B), {x: r[x] for x in ('out', 'E', 'S', 'N', 'III-N', 'SuN', 'ZC', 'Ostar', 'splitC', 'WY', 'WZ', 'five')})
kinds = ['near', 'built', 'built'] if kind == 'all' else ['s64', 's64', 'built'] if kind == 'mix' else [kind]
while time.time() - t0 < secs:
    if k < len(NAMED) and kind != 'built': n, B = NAMED[k]; fam = 'named'
    else:
        fam = kinds[k % len(kinds)]; n, B = {'near': near, 'built': built, 's64': s64}[fam]()
    k += 1
    j0, cls = lib22.split3(B, n)
    if j0 is None or tuple(len(c) for c in cls) != (14, 4, 4): skipped += 1; continue
    r = p22.pieces(B, n, check=True); p22.assert_row(r, B, n); cnt[fam] += 1
    for key in ('out', 'S', 'N', 'III-N', 'SuN', 'ZC', 'Ostar', 'S-N'): note(key, r[key], n, B, r)
    note('S + N', r['S'] + r['N'], n, B, r); note('min(WY, WZ)', min(r['WY'], r['WZ']), n, B, r); note('max(WY, WZ)', max(r['WY'], r['WZ']), n, B, r)
    f = r['five']; o = byfive.setdefault(f, [0, 0, 0, 0, 0]); o[0] += 1; o[1] = max(o[1], r['out']); o[2] = max(o[2], r['S']); o[3] = max(o[3], r['N']); o[4] = max(o[4], r['S'] + r['N'])
    if f == (6, 4, 4, 4, 4):
        o = byfive.setdefault('(6,4,4,4,4), Y and Z %s of the three kinds' % r['s64'], [0, 0, 0, 0, 0]); o[0] += 1; o[1] = max(o[1], r['out']); o[2] = max(o[2], r['S']); o[3] = max(o[3], r['N']); o[4] = max(o[4], r['S'] + r['N'])
    if r['out'] > 131498 - 1: print('ABOVE OR AT THE RECORD: %d outside F_0 on Z_%d %s' % (r['out'], n, sorted(B)), flush=True)
print('seed %d kind %s: %s multisets with first split (14,4,4) in %.0f seconds (%d drawn with another split and skipped); no assertion failed' % (seed, kind, dict(cnt), time.time() - t0, skipped))
for key in top: print('   largest %s: %d on Z_%d %s %s' % (key, top[key][0], top[key][1], top[key][2], top[key][3]))
print('   by the structure of 5 (None = not one full group of five classes at the first level with two classes): number of multisets, largest out, |S\'|, |N\'|, |S\'| + |N\'|:')
for f in sorted(byfive, key=str): print('      %s: %s' % (f, byfive[f]))
