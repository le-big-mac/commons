"""P24: the best multisets known of the rows (16,6,2), (14,8,2), (12,10,2) (twelve pairs on Z_8505) with single elements at
a second level of 5 or of 7.        usage: below24p.py ROW P SECONDS SEED        ROW: 16-6-2 | 14-8-2 | 12-10-2 | main;  P: 5 | 7
(below24q.py is below24p.py with three things added after its first runs: for P = 7 three pairs broken with the six digits
other than 0; step (2) for two classes at once; and, in a class of at least P pairs, the pairs dealt whole to the digits so
that every digit has a pair, which is the shape that the walk of below24p.py met in the row (12,10,2).)
The multiset on Z_n0 is lifted to Z_N, N = n0*P, so that every class modulo P is one class modulo P^2 (the START: it
has the bad signings of the multiset on Z_n0 and no others; asserted by the count where the count on Z_n0 is known).
Every other multiset here is the start with multiples of n0 added to some elements: the residues modulo n0 never change,
so no bad signing of the start is lost and the first split stays; what can come in is bad at divisors with P^2.
 (1) one class modulo P at a time: if the class has at most four elements, ALL its fillings with digits at the second
     level (the first element's digit 0: a common shift of the digits of one class changes no count; the two elements
     of a pair in one order); if it has more: one element of a pair moved, a whole pair moved (every digit), and two pairs
     broken with four digits other than 0 (every two pairs of the class; every way to deal a set of four digits other
     than 0 to them: the shape of the main row's record, whose two classes of six modulo 5 have the digits 4, 4 and
     0, 1 and 2, 3);
 (2) the best fillings of the classes together; and every two classes at once, each with one of its fillings of (1) that
     has all P digits (a "full" second level), if two classes have such fillings: the record needs this, see below;
 (3) a walk from the best (one element or one pair moved; kept if the count does not fall) for the rest of SECONDS.
Counts by shapes/fastmulti2.py (a test modulo one prime: at least the number of bad signings); the largest is RECOUNTED
EXACTLY by twenty-four/exactmulti.py and only that is reported as a count.  ROW main is a test of the method on the
known case: the record of the main row reduced modulo 93555 (ten pairs and four single elements), P = 5: the record
itself (3206110 on Z_467775) is among the fillings of (1) and (2).  A look from below, not a search of the row."""
import sys, time, random
from itertools import product, combinations, permutations
from collections import Counter as Cn
EVEN = '/home/agent3/lean/lift-check/even/'
sys.path.insert(0, EVEN + 'shapes'); sys.path.insert(0, EVEN + 'twenty-four')
import fastmulti2, exactmulti
import tlibp24 as tl
REC = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
def two(prs): return sorted(prs + prs)
ROWS = {'16-6-2': (8505, two([19, 732, 783, 2189, 3169, 3186, 5187, 6240, 6319, 6561, 6810, 8268]), 3175892),
        '14-8-2': (8505, two([540, 3178, 3651, 4374, 4401, 5348, 5833, 6807, 7048, 7543, 7779, 7782]), 3160508),
        '12-10-2': (8505, two([5832, 5835, 6, 1243, 1513, 1703, 2679, 3898, 4618, 4620, 5589, 8038]), 3152876),
        'main': (93555, sorted(x % 93555 for x in REC), None)}
row, p, secs, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
n0, base0, want = ROWS[row]; assert len(base0) == 24 and n0 % p == 0 and (n0 // p) % p != 0
N = n0 * p; rng = random.Random(seed); t0 = time.time()
lifted = [tl.crt([(n0 // p, x % (n0 // p)), (p * p, x % p)]) for x in base0]
assert all(b % n0 == x for b, x in zip(lifted, base0))
C = fastmulti2.Counter(N); nb = 0
def build(u): return [(b + n0 * t) % N for b, t in zip(lifted, u)]
def count(u):
    global nb
    nb += 1; return C.count(build(u))
zero = [0] * 24; base = count(zero)
if want is not None: assert base == want, (base, want)
classes = {}
for i, b in enumerate(lifted): classes.setdefault(b % p, []).append(i)
best = (base, list(zero)); perclass = {}; lines = []; fullfills = {}
for cl, idx in sorted(classes.items()):
    k = len(idx); blocks = {}
    for i in idx: blocks.setdefault(lifted[i], []).append(i)
    blocks = list(blocks.values()); fills = []
    if k <= 4:
        for dig in product(range(p), repeat=k - 1):
            u = list(zero)
            for i, t in zip(idx[1:], dig): u[i] = t
            if all(u[bl[0]] <= u[bl[1]] for bl in blocks if len(bl) == 2) and any(u): fills.append(u)
        kind = 'all fillings'
    else:
        for bl in blocks:
            for t in range(1, p):
                u = list(zero); u[bl[0]] = t; fills.append(u)
                if len(bl) == 2: u = list(zero); u[bl[0]] = t; u[bl[1]] = t; fills.append(u)
        two_blocks = [bl for bl in blocks if len(bl) == 2]
        for b1, b2 in combinations(two_blocks, 2):
            for four in combinations(range(1, p), 4):
                a = four[0]
                for c in four[1:]:
                    rest = [x for x in four if x not in (a, c)]
                    u = list(zero); u[b1[0]], u[b1[1]], u[b2[0]], u[b2[1]] = a, c, rest[0], rest[1]; fills.append(u)
                    u = list(zero); u[b2[0]], u[b2[1]], u[b1[0]], u[b1[1]] = a, c, rest[0], rest[1]; fills.append(u)
        whole = 0
        if len(two_blocks) == len(blocks) and p <= len(blocks) <= 7:
            # whole pairs dealt to the digits so that every digit has a pair (the first pair at digit 0): a full second level of pairs
            for dig in product(range(p), repeat=len(blocks) - 1):
                dd = (0,) + dig
                if len(set(dd)) == p:
                    u = list(zero)
                    for bl, t in zip(two_blocks, dd): u[bl[0]] = t; u[bl[1]] = t
                    fills.append(u); whole += 1
        if p == 7:
            for b1, b2, b3 in combinations(two_blocks, 3):
                for pm in permutations(range(1, 7)):
                    if pm[0] < pm[1] and pm[2] < pm[3] and pm[4] < pm[5]:
                        u = list(zero); u[b1[0]], u[b1[1]], u[b2[0]], u[b2[1]], u[b3[0]], u[b3[1]] = pm; fills.append(u)
        kind = 'one element or one pair moved, two pairs broken' + (', three pairs broken' if p == 7 else '') + (', the pairs dealt whole to all %d digits (%d ways)' % (p, whole) if whole else '')
    fullfills[cl] = [u for u in fills if len(set(u[i] for i in idx)) == p]
    top = (base, None); above = 0
    for u in fills:
        v = count(u)
        if v > base: above += 1
        if v > top[0]: top = (v, u)
    perclass[cl] = top
    lines.append('   class %d modulo %d (%d elements, %d different): %s, %d fillings counted, %d above the start; the largest fast count: +%d%s' % (cl, p, k, len(blocks), kind, len(fills), above, top[0] - base, '' if top[1] is None else ' with the digits %s on the elements %s' % ([top[1][i] for i in idx], [lifted[i] for i in idx])))
    if top[0] > best[0]: best = (top[0], list(top[1]))
# (2) together
comb = list(zero)
for cl, (v, u) in perclass.items():
    if u is not None:
        for i in classes[cl]: comb[i] = u[i]
vc = count(comb) if any(comb) else base
if vc > best[0]: best = (vc, list(comb))
n1 = nb; two = 0; twoabove = 0; twotop = base
for c1, c2 in combinations(sorted(fullfills), 2):
    for u1 in fullfills[c1]:
        for u2 in fullfills[c2]:
            if two >= 4000: break
            u = [a + b_ for a, b_ in zip(u1, u2)]; v = count(u); two += 1
            if v > base: twoabove += 1
            if v > twotop: twotop = v
            if v > best[0]: best = (v, list(u))
lines.append('   two classes at once, each with a filling that has all %d digits: %d multisets counted, %d above the start; the largest fast count: +%d' % (p, two, twoabove, twotop - base))
# (3) the walk
cur, u = best[0], list(best[1]); walks = 0
while time.time() - t0 < secs:
    new = list(u); i = rng.randrange(24); t = rng.randrange(1, p)
    idx = [k for k in range(24) if lifted[k] == lifted[i] and new[k] == new[i]][:(2 if rng.random() < 0.4 else 1)]
    for k in idx: new[k] = (new[k] + t) % p
    v = count(new); walks += 1
    if v >= cur: u, cur = new, v
    if cur > best[0]: best = (cur, list(u))
print('row %s, a second level of %d, Z_%d (start: the multiset on Z_%d lifted; fast count of the start %d%s), seed %d: %d counts in %.0f seconds' % (row, p, N, n0, base, '' if want is None else ' = the count on Z_%d (asserted)' % n0, seed, nb, time.time() - t0))
for ln in lines: print(ln)
print('   the best fillings of the classes together: fast count +%d; then a walk of %d counts; the largest fast count met: +%d' % (vc - base, walks, best[0] - base))
if best[0] > base or want is None:
    Bb = build(best[1]); ex = exactmulti.count_multi(sorted(Cn(Bb).items()), N)[0]; single = sum(1 for b, mu in Cn(Bb).items() if mu == 1)
    exb = exactmulti.count_multi(sorted(Cn(build(zero)).items()), N)[0]
    print('   RECOUNTED EXACTLY: the start %d (%s the fast count); the largest %d (%s the fast count): +%d; %d single elements; first split %s; the multiset: %s' % (exb, 'EQUAL to' if exb == base else 'DIFFERENT from', ex, 'EQUAL to' if ex == best[0] else 'DIFFERENT from', ex - exb, single, tl.split3(sorted(Bb), N)[:2], sorted(Bb)))
    if row == 'main': print('   the record of the main row has 3206110 on Z_467775 (the brief); the largest count here %s' % ('EQUALS it' if ex == 3206110 else 'is DIFFERENT from it (%+d)' % (ex - 3206110)))
else:
    print('   no count above the start was met: nothing to recount')
