# host3.py SEED SECONDS -- second look: a built family for Lemma S22+ (III+) with POSITIVE cases.  B of the row, one
# full group s at level 1 of 5 on Z_(27*25); P and P' each over the same two classes a, b of six or eight elements,
# P' congruent to P modulo 25; inside A = B less P' the classes a, b (five or seven elements) are full groups (1^5)
# or (3,1^4) at level 2 of 5.  Asserted: |S| <= 152, 128, 480, 508, 528, 644; the numbers of Theorem R22 (iii) as it
# reads now; |N'(A)| <= Li(u) + Lh1(u) (no divisor prime to 15 here, so E(A) is empty: Lemma F22 (F.4) (ii) with
# (F.1+)); |S| <= |N'(A)| + (the number of eta with two preimages).
import sys, time, random
import numpy as np
from rlib import Count
from row22 import pieces, list5
from gen import crt, tree3

SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
rng = random.Random(SEED)
SIX = [(6, 4, 4, 4, 4), (8, 4, 4, 4, 2), (6, 6, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
SIII = dict(zip(SIX, [152, 128, 480, 508, 528, 644]))
BOUND = dict(zip(SIX, [131498, 130846, 130886, 130224, 130974, 129630]))
LL = {(5, 5, 4, 4, 2): 32 + 144, (6, 5, 5, 2, 2): 30 + 160, (7, 5, 4, 2, 2): 56 + 144, (7, 7, 2, 2, 2): 114 + 144}
K = 3
n = 3 ** K * 25
stats = {}
fails = 0
count = 0


def mx(key, val):
    if key not in stats or val > stats[key]:
        stats[key] = val


def check(name, ok, info):
    global fails
    stats['asserted ' + name] = stats.get('asserted ' + name, 0) + 1
    if not ok:
        fails += 1
        print('FAIL', name, info, flush=True)


t0 = time.time()
while time.time() - t0 < SECONDS:
    s = rng.choice([(6, 6, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)])
    labs = list(range(5))
    rng.shuffle(labs)
    size = dict(zip(labs, s))
    big = [l for l in labs if size[l] >= 6]
    a, b = rng.sample(big, 2)
    units = []          # of C: [mult, residue modulo 25]
    pres = {}
    for l in labs:
        z = size[l]
        if l in (a, b):
            digs = list(range(5))
            rng.shuffle(digs)
            if z == 6:
                units += [[1, l + 5 * d] for d in digs[:4]]
            else:
                units += [[2, l + 5 * digs[0]], [1, l + 5 * digs[0]]] if rng.random() < 0.6 else [[1, l + 5 * digs[0]]] * 3
                units += [[1, l + 5 * d] for d in digs[1:4]]
            pres[l] = l + 5 * (digs[4] if rng.random() < 0.9 else rng.randrange(5))
        else:
            for _ in range(z // 2):
                units.append([2, l + 5 * (0 if rng.random() < 0.7 else rng.randrange(5))])
    units = [list(u) for u in units]
    res3 = tree3(len(units), 1, K, rng, base=0, stay=0.3)
    B = []
    for (mult, r25), a3 in zip(units, res3):
        B += [crt(a3, 3 ** K, r25, 25)] * mult
    h = 3 * rng.randrange(3 ** (K - 1)); h2 = h if rng.random() < 0.6 else 3 * rng.randrange(3 ** (K - 1))
    g = 3 * rng.randrange(3 ** (K - 1)); g2 = g if rng.random() < 0.6 else 3 * rng.randrange(3 ** (K - 1))
    B += [crt(1 + h, 3 ** K, pres[a], 25), crt(1 + h2, 3 ** K, pres[b], 25)]
    B += [crt(2 + g, 3 ** K, pres[a], 25), crt(2 + g2, 3 ** K, pres[b], 25)]
    if len(B) != 22:
        continue
    try:
        res = pieces(B, n, want_sets=True)
    except AssertionError:
        continue
    i, s5 = list5(B, n)
    if s5 not in SIII:
        continue
    count += 1
    S = res['S']; bad = res['BAD']
    info = (s5, n, sorted(B))
    Sset = res['sets']['S']
    per_eta = Sset.reshape(1 << 11, 4, 512).sum(axis=1)
    two = int((per_eta >= 2).sum())
    images = int((per_eta >= 1).sum())
    A = res['C'] + res['P']
    ca = Count(A, n)
    NA = int(ca.Nprime().sum())
    EA = int(ca.E().sum())
    u = tuple(sorted([sum(1 for x in A if x % 5 == t) for t in range(5)], reverse=True))
    check('S22+ (III+) |S| <= 152, 128, 480, 508, 528, 644', S <= SIII[s5], info + (S,))
    check('R22 (iii) as it reads now', bad <= BOUND[s5], info + (bad,))
    check('eta maps S into N\'(A), at most two-to-one; |S| <= |N\'(A)| + (eta with two preimages)', images <= NA and S <= NA + two and int(per_eta.max()) <= 2, info + (S, NA, two))
    if u in LL:
        check('F22 (F.4) (ii) with (F.1+): |N\'(A) minus E(A)| <= Li + Lh1', NA - EA <= LL[u], info + (NA, EA, u))
        mx('N\'(A) minus E(A) for u = %s (Li + Lh1 = %d)' % (u, LL[u]), NA - EA)
    mx('S under %s (III+ has %d)' % (s5, SIII[s5]), S)
    mx('eta with two preimages under %s' % (s5,), two)
    mx('BAD under %s' % (s5,), bad)
    if S > 0:
        stats['multisets with S > 0 under %s' % (s5,)] = stats.get('multisets with S > 0 under %s' % (s5,), 0) + 1
    stats['multisets %s' % (s5,)] = stats.get('multisets %s' % (s5,), 0) + 1

print('SUMMARY host3 seed %d seconds %d: multisets %d, failures %d' % (SEED, SECONDS, count, fails))
for key in sorted(stats):
    print(key, stats[key])
