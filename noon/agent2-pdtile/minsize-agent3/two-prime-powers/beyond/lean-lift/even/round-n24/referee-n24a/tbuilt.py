"""Referee n24a, 1 December 2026: built multisets for the numbers of my part, each count from the definition (cntref.py), each
expectation ASSERTED; and a family of eighteen elements for Remark R18 (40) against T18's Lemma N18 (a) (32)."""
import sys, time, random
import numpy as np
from cntref import factor, divisors, bad_set, analyse, union, kinds, crt, structure, live_levels

def build(parts):
    mods = list(parts); m = len(parts[mods[0]])
    n = 1
    for q in mods: n *= q
    return [crt([parts[q][j] for q in mods], mods) for j in range(m)], n

def count(B, n):
    res, live = analyse(B, n, with5=(n % 5 == 0))
    A = union([s for d, s in res.items() if d % 5]); kq = kinds(res, live, True)
    out = {'A': len(A)}
    for q, s in kq.items(): out['A_%d' % q] = len(s)
    if n % 5 == 0:
        for q, s in kinds(res, live, False).items(): out['N_%d' % q] = len(s)
    return out, res, live

rnd = random.Random(77)
print('built multisets (each expectation asserted)')
# 1. 2056 on Z_77, random alignments
for t in range(5):
    o7 = list(range(24)); o11 = list(range(24)); rnd.shuffle(o7); rnd.shuffle(o11)
    r7 = [None] * 24; r11 = [None] * 24
    for j, c in zip(o7, [c for c, s in enumerate((4, 4, 4, 4, 4, 2, 2)) for _ in range(s)]): r7[j] = c
    for j, c in zip(o11, [c for c, s in enumerate((4,) + (2,) * 10) for _ in range(s)]): r11[j] = c
    B, n = build({7: r7, 11: r11}); o, res, live = count(B, n)
    assert o['A'] == 2056 and o['A_7'] == 2048 and o['A_11'] == 8, o
print('  Z_77, (4^5,2,2) at 7 with (4,2^10) at 11, five random alignments: |A| = 2056 = 2048 + 8 each')
# 2. the kind 13 with 76: 13 = (12,1^12); the twelve single elements 0 modulo 7 and 11; T with one of them: (7,1^6) at 7, (3,1^10) at 11
r13 = list(range(1, 13)) + [0] * 12; r7 = [0] * 12 + [0] * 6 + [1, 2, 3, 4, 5, 6]; r11 = [0] * 12 + [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 0, 0]
B, n = build({7: r7, 11: r11, 13: r13}); o, res, live = count(B, n)
print('  Z_1001, kind 13 built:', o, sorted(B)); assert o['A_13'] == 76
# 3. the kind 11 with 252: 11 = (14,1^10), singles 0 modulo 7, T with one of them (9,1^6) at 7
r11 = list(range(1, 11)) + [0] * 14; r7 = [0] * 10 + [0] * 8 + [1, 2, 3, 4, 5, 6]
B, n = build({7: r7, 11: r11}); o, res, live = count(B, n)
print('  Z_77, kind 11 built (14,1^10):', o); assert o['A_11'] == 252
# 3b. (9,6,1^9): nine singles 0 mod 7; T9 with one single: ten elements, sum 0 (252 patterns /2 = 126); T6 with one single: (1^7)
r11 = list(range(2, 11)) + [0] * 9 + [1] * 6; r7 = [0] * 9 + [0] * 9 + [1, 2, 3, 4, 5, 6]
B, n = build({7: r7, 11: r11}); o, res, live = count(B, n)
print('  Z_77, kind 11 built (9,6,1^9):', o)
# 4. kinds 17 and 19
r17 = list(range(1, 17)) + [0] * 8; r7 = [0] * 16 + [0, 0, 1, 2, 3, 4, 5, 6]
B, n = build({7: r7, 17: r17}); o, res, live = count(B, n); print('  Z_119, kind 17 built (8,1^16):', o); assert o['A_17'] == 6
r19 = list(range(1, 19)) + [0] * 6; r7 = [0] * 18 + [1, 2, 3, 4, 5, 6]
B, n = build({7: r7, 19: r19}); o, res, live = count(B, n); print('  Z_133, kind 19 built (6,1^18):', o); assert o['A_19'] == 2
# 5. N_17 = 26 and N_19 = 8 with 5
r17 = list(range(1, 17)) + [0] * 8; r7 = [0] * 16 + [0, 0, 1, 2, 3, 4, 5, 6]; r5 = [0] * 16 + [1, 2, 3, 4, 0, 0, 0, 0]
B, n = build({5: r5, 7: r7, 17: r17}); o, res, live = count(B, n); print('  Z_595, 17 built:', o); assert o['N_17'] == 26
r19 = list(range(1, 19)) + [0] * 6; r7 = [0] * 18 + [1, 2, 3, 4, 5, 6]; r5 = [0] * 18 + [1, 2, 3, 4, 0, 0]
B, n = build({5: r5, 7: r7, 19: r19}); o, res, live = count(B, n); print('  Z_665, 19 built:', o); assert o['N_19'] == 8
# 6. Lemma F24 (b): (7,7,2^5) with two groups (1^7) at level 2 (Z_49) and at level 3 (Z_343), pairs congruent
for a, lev in ((2, 2), (3, 3), (3, 2)):
    q = 7 ** a; r = []
    for c in range(2):
        for d in range(7): r.append(c + 7 ** (lev - 1) * d + (49 * rnd.randrange(7) if (a == 3 and lev == 2) else 0))
    for c in range(2, 7):
        x = c + 7 * rnd.randrange(q // 7); r += [x, x]
    B = r; n = q
    res, live = analyse(B, n); A = union(list(res.values()))
    allb = bad_set(B, 7 ** lev, outside_f0=False)
    print('  Z_%d, (7,7,2^5) with two groups (1^7) at level %d: live levels %s, outside sum 0: %d (by divisor %s); all signings bad at 7^%d: %d'
          % (n, lev, live[7], len(A), {d: len(s) for d, s in res.items()}, lev, len(allb)))
    assert len(A) == 64 and len(allb) == 128 and len(res[7]) == 0
# 6b. the same with one pair NOT congruent modulo 49: no signing
r = [c + 7 * d for c in range(2) for d in range(7)]
for c in range(2, 7): r += [c, c + (7 if c == 2 else 0)]
res, live = analyse(r, 49); print('  Z_49, the same with one pair not congruent modulo 49: outside sum 0:', len(union(list(res.values())))); assert len(union(list(res.values()))) == 0
# 7. the form ((3,2^10); 1) at the second level of 11 (not in the list of Lemma S24 (iii)), with (4^5,2,2) at 7: Z_847
r7 = [c for c, s in enumerate((4, 4, 4, 4, 4, 2, 2)) for _ in range(s)]; rnd.shuffle(r7)
r121 = [3 + 11 * c for c, s in enumerate((3,) + (2,) * 10) for _ in range(s)] + [5]
B, n = build({7: r7, 121: r121}); o, res, live = count(B, n)
print('  Z_847, level 2 of 11 = ((3,2^10); 1), live levels of 11:', live[11], 'structure', structure(B, 11, 2), o); assert o.get('A_11', 0) == 0 and live[11] == [2]

# Remark R18: eighteen elements at divisors prime to 15
print('eighteen elements (Remark R18: at most 40; T18 Lemma N18 (a): at most 32)')
def comp(total, parts, least):
    s = [least] * parts
    for _ in range(total - least * parts): s[rnd.randrange(parts)] += 1
    return sorted(s, reverse=True)
def lay1(p, sizes, order):
    digs = rnd.sample(range(p), len(sizes)); r = [None] * len(order); pos = 0
    for s, d in zip(sizes, digs):
        for _ in range(s): r[order[pos]] = d; pos += 1
    return r
def big_first(r):
    cnt = {}
    for x in r: cnt[x] = cnt.get(x, 0) + 1
    idx = list(range(len(r))); rnd.shuffle(idx); idx.sort(key=lambda j: (cnt[r[j]], r[j]), reverse=True); return idx
B = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]; res, live = analyse(B, 7); print('  (4,4,2^5) on Z_7:', len(res[7])); assert len(res[7]) == 32
r11 = list(range(1, 11)) + [0] * 8; r7 = [0] * 10 + [0, 0, 1, 2, 3, 4, 5, 6]; B, n = build({7: r7, 11: r11}); o, res, live = count(B, n); print('  kind 11 (8,1^10) on Z_77:', o); assert o['A_11'] == 6
r13 = list(range(1, 13)) + [0] * 6; r7 = [0] * 12 + [1, 2, 3, 4, 5, 6]; B, n = build({7: r7, 13: r13}); o, res, live = count(B, n); print('  kind 13 (6,1^12) on Z_91:', o); assert o['A_13'] == 2
T0 = time.time(); SEC = float(sys.argv[1]) if len(sys.argv) > 1 else 60; top = 0; nn = 0; hist = {}
LIST7 = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (12, 1, 1, 1, 1, 1, 1), (10, 3, 1, 1, 1, 1, 1), (8, 5, 1, 1, 1, 1, 1), (11, 2, 1, 1, 1, 1, 1), (9, 4, 1, 1, 1, 1, 1), (10, 2, 2, 1, 1, 1, 1)]
while time.time() - T0 < SEC:
    n = rnd.choice([77, 91, 1001, 1001]); f = factor(n); parts = {}
    L = rnd.choice(LIST7) if rnd.random() < 0.8 else tuple(comp(18, 7, 1))
    parts[7] = lay1(7, L, list(range(18)))
    for p in (11, 13):
        if p not in f: continue
        order = big_first(parts[7]) if rnd.random() < 0.8 else rnd.sample(range(18), 18)
        t = rnd.random()
        if t < 0.75:
            k = rnd.randint(6 if p == 11 else 9, p - 1); rest = 18 - k
            if rest < 2 * (p - k): k = p - 1; rest = 18 - k
            sizes = [1] * k + comp(rest, p - k, 2 if rest < 3 * (p - k) else rnd.choice([2, 3]))
        else: sizes = comp(18, rnd.choice([1, 2, 3]), 1)
        parts[p] = lay1(p, sizes, order)
    B, n = build(parts); o, res, live = count(B, n); nn += 1; top = max(top, o['A']); hist[o['A']] = hist.get(o['A'], 0) + 1
    assert o['A'] <= 40, (o, B, n)
    if o['A'] > 32: print('  ABOVE 32:', o, sorted(B), n)
print('  %d multisets of eighteen elements on Z_77, Z_91, Z_1001: |A| at most 40 asserted; the largest value met: %d; values met: %s' % (nn, top, sorted(hist)))
print('all assertions hold')
