# Referee: (1) validation of rlib against a direct floating-point evaluation and against the known count 15218;
# (2) the lists of Lemma N16 made by program from the definitions; (3) the named and built multisets.
import itertools, math, cmath, random
import numpy as np
import rlib, rcheck

print('== 1. validation of the instrument')
rng = random.Random(5)
for n, m in ((35, 10), (175, 10), (45, 10), (105, 12), (385, 12)):
    worst = 0
    for t in range(6):
        pool = [rng.randrange(n) for _ in range(4 + t)]
        B = [rng.choice(pool) for _ in range(m)]
        bad = rlib.badsets(B, n)
        E = rlib.signs(m)[0]
        for d in rlib.divisors(n):
            z = np.exp(2j * np.pi * (np.array(B) % d) / d)
            val = np.abs(E @ z)
            direct = val < 1e-9
            assert (direct == bad[d]).all(), (n, B, d)
            if (~direct).any():
                worst = max(worst, 0)
    print('  Z_%d, %d elements: 6 multisets, every divisor: exact sets equal to the floating-point sets' % (n, m))
B945 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
bad = rlib.badsets(B945, 945)
allbad = np.zeros_like(bad[1])
for d in bad:
    allbad |= bad[d]
N = np.zeros_like(allbad)
for d in bad:
    if d % 3:
        N |= bad[d]
print('  the multiset on Z_945: bad signings %d (sum 0: %d); bad at a divisor prime to 3 outside sum 0: %d; false positives of the modular filter so far: %d'
      % (2 * int(allbad.sum()), 2 * int(bad[1].sum()), 2 * int((N & ~bad[1]).sum()), rlib.FALSEPOS[0]))

print('== 2. the list (a) by program: structures (full groups; R) of sixteen elements at a level of 5 and the largest number of')
print('   signings outside F_0 with five equal sums in every full group and sum 0 in every subclass outside')
def parts5(total):  # partitions of total into exactly 5 positive parts
    out = []
    def rec(rem, k, mx, cur):
        if k == 0:
            if rem == 0: out.append(tuple(cur))
            return
        for x in range(min(mx, rem - (k - 1)), 0, -1):
            rec(rem - x, k - 1, x, cur + [x])
    rec(total, 5, total, [])
    return out
allgroups = [s for t in range(5, 17) for s in parts5(t)]
def ways(s, c):  # signings of a group with sizes s and all five sums c
    w = 1
    for x in s:
        if (x + c) % 2 or abs(c) > x: return 0
        w *= math.comb(x, (x + c) // 2)
    return w
found = {}
def rec(start, groups, total):
    if groups:
        R = 16 - total
        out_ways = math.comb(R, R // 2) if R % 2 == 0 else 0   # one subclass of R elements is the best split
        if R == 0: out_ways = 1
        cnt = 0
        for cs in itertools.product(range(-8, 9), repeat=len(groups)):
            if sum(5 * c for c in cs) == 0: continue
            w = out_ways
            for s, c in zip(groups, cs): w *= ways(s, c)
            cnt += w
        if cnt: found[(tuple(sorted(groups, reverse=True)), R)] = cnt
    for i in range(start, len(allgroups)):
        s = allgroups[i]
        if total + sum(s) <= 16: rec(i, groups + [s], total + sum(s))
rec(0, [], 0)
print('  structures with a signing: %d; the lemma lists %d' % (len(found), len(rcheck.LIST_A)))
for k in sorted(found, key=lambda k: -found[k]):
    print('   %s: by program %d, the lemma %s%s' % (k, found[k], rcheck.LIST_A.get(k), '' if rcheck.LIST_A.get(k) == found[k] else '   <== DIFFERS'))
for k in rcheck.LIST_A:
    if k not in found: print('   in the lemma, not found by program:', k)
print('  largest class of a listed structure: full groups at most %d, outside at most %d' % (max(max(g) for k in found for g in k[0]), max(k[1] for k in found)))

print('== 3. the numbers of (C), case by case, by program (tau and rho as the text defines them)')
tau = {3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 10: 46}
NU = {2: 2, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26}   # signings of one subclass of that size lying in N (the text's numbers)
def rho(R):
    if R == 0: return 1
    best = 0
    def rec(rem, mx, prod):
        nonlocal best
        if rem == 0:
            best = max(best, prod); return
        for x in range(min(mx, rem), 1, -1):
            if x in NU: rec(rem - x, x, prod * NU[x])
    rec(R, R, 1)
    return best
print('  rho:', {R: rho(R) for R in range(0, 10)})
rows = []
for j in range(0, 6):
    for rs in itertools.combinations_with_replacement(range(3, 14), j):
        rs = tuple(sorted(rs, reverse=True))
        G = 7 - j + sum(rs)
        if G > 16: continue
        R = 16 - G
        if R in (1, 3) or any(r not in tau for r in rs):
            rows.append((j, rs, R, None)); continue
        num = 2 * rho(R)
        for r in rs: num *= tau[r]
        rows.append((j, rs, R, num))
for j, rs, R, num in rows:
    print('   j = %d, sizes %s, R = %d: %s' % (j, rs, R, num if num is not None else 'impossible (R = 1 or 3, or r = 9 with R = 1)'))
print('  largest: %d' % max(num for _, _, _, num in rows if num))
# with tau for e'' a power of 5 only (the eleven, nine, seven elements T + b_0 bad at a power of 5)
tau5 = dict(tau); tau5[10] = 35; tau5[8] = 10; tau5[6] = 3
best = 0
for j, rs, R, num in rows:
    if num is None: continue
    x = 2 * rho(R)
    for r in rs: x *= tau5[r]
    best = max(best, x)
print('  with tau(10) = 35, tau(8) = 10, tau(6) = 3 (T and b_0 bad at a power of 5 only: see the report) the largest is %d' % best)

print('== 4. named and built multisets')
def show(name, B, n):
    fails, fo, fr, info = rcheck.analyse(B, n)
    keys = ('Np', 'N5', 'E5', 'N7c', 'N7x', 'N7x_out', 'N11', 'N13', 'o5', 'o7', 's5', 's7', 's11', 'live')
    print('  %s: %s on Z_%d: %s; failures N16 %s, other text %s, R16 %s' % (name, sorted(B), n, {k: info[k] for k in keys}, fails, fo, fr))
    return info
show("the author's 'largest N'' on Z_385", [77, 77, 121, 121, 132, 193, 200, 209, 264, 278, 297, 308, 330, 336, 358, 381], 385)
show('the multiset of Z_945 reduced modulo 35', [b % 35 for b in B945], 35)
B = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]
show('R16 on Z_25', B, 25)
r5 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4]
rng = random.Random(11)
for t in range(3):
    rng.shuffle(r5)
    Bn = [rlib.crt((r5[i], 0, i + 1), (5, 7, 11)) for i in range(10)] + [rlib.crt((r5[10 + j], j + 1, 0), (5, 7, 11)) for j in range(6)]
    show('N_11 beside N_5 (my placement %d)' % t, Bn, 385)
# N_7x = 70 by my construction: at 7 (10,1^6); the ten T and b_0 have classes (7,1,1,1,1) modulo 5; the six other single elements in the class of b_0
# variant 1: b_0 in the class of seven: classes modulo 5: (12,1,1,1,1)
T5 = [0] * 6 + [1, 2, 3, 4]
Bx = [rlib.crt((T5[i], 0), (5, 7)) for i in range(10)] + [rlib.crt((0, j), (5, 7)) for j in range(1, 7)]
show('my (10,1^6) at 7 with (12,1,1,1,1) at 5', Bx, 35)
# variant 2: b_0 a single element modulo 5: classes (7,6,1,1,1)
T5 = [0] * 7 + [2, 3, 4]
Bx = [rlib.crt((T5[i], 0), (5, 7)) for i in range(10)] + [rlib.crt((1, j), (5, 7)) for j in range(1, 7)]
show('my (10,1^6) at 7 with (7,6,1,1,1) at 5', Bx, 35)
print('false positives of the modular filter in this whole run:', rlib.FALSEPOS[0])
