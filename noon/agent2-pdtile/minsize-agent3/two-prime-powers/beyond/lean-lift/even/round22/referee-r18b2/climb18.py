# climb18.py SEED SECONDS -- a search (hill climbing with restarts) among multisets of eighteen elements ALONE in the
# four rows for a large |Z(C)| and a large |Y(C)|; every multiset met is held against Lemma W22 (2).
import sys, time, random
from rlib import Count
from gen import crt, tree3

SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
rng = random.Random(SEED)
FOUR = {(6, 6, 6): (8432, 96), (8, 6, 4): (8400, 178), (10, 4, 4): (8400, 204), (14, 2, 2): (8390, 136)}
K = 5
R = 35
N = 3 ** K * R
RECC = [38207, 44540, 60401, 65930, 67814, 70931, 73805, 91979, 93047]   # the nine pairs of the record's class of eighteen
best = {}
fails = 0
count = 0


def elems(units):
    out = []
    for mult, a3, r in units:
        out += [crt(a3, 3 ** K, r, R)] * mult
    return out


def start(row):
    if row == (6, 6, 6) and rng.random() < 0.7:
        return [[2, p % 243, p % 35] for p in RECC]
    units = []
    order = [0, 1, 2]
    rng.shuffle(order)
    for t, size in enumerate(row):
        us = [2] * (size // 2)
        res3 = tree3(len(us), 1, K, rng, base=order[t], stay=0.3)
        for u, a in zip(us, res3):
            units.append([u, a, rng.randrange(R)])
    return units


def mutate(units):
    new = [u[:] for u in units]
    j = rng.randrange(len(new))
    kind = rng.random()
    if kind < 0.35:
        new[j][2] = crt(rng.randrange(5), 5, new[j][2] % 7, 7)
    elif kind < 0.7:
        new[j][2] = crt(new[j][2] % 5, 5, rng.randrange(7), 7)
    elif kind < 0.8:
        i = rng.randrange(len(new))
        new[j][2], new[i][2] = new[i][2], new[j][2]
    elif kind < 0.9:
        # a new residue modulo 3^K in the same class modulo 3
        new[j][1] = new[j][1] % 3 + 3 * rng.randrange(3 ** (K - 1))
    else:
        # copy the residue of another unit of the same class up to one digit
        same = [i for i in range(len(new)) if i != j and new[i][1] % 3 == new[j][1] % 3]
        if same:
            i = rng.choice(same)
            lv = rng.randrange(1, K)
            d = (new[i][1] // 3 ** lv) % 3
            new[j][1] = new[i][1] + ((rng.randrange(1, 3) + d) % 3 - d) * 3 ** lv
    return new


def value(units, row, target):
    global fails, count
    C = elems(units)
    ct = Count(C, N)
    sizes = tuple(sorted((len(c) for c in ct.classes), reverse=True))
    if ct.j0 != 1 or sizes != row:
        return None
    count += 1
    Z = int(ct.Z().sum()); Y = int(ct.Y().sum())
    base, cap = FOUR[row]
    if Z - Y > base or Y > cap or Z > 8604:
        fails += 1
        print('FAIL W22 (2)', row, N, sorted(C), Z, Y, flush=True)
    for key, val in (('Z', Z), ('Y', Y), ('Z-Y', Z - Y)):
        if (row, key) not in best or val > best[(row, key)][0]:
            best[(row, key)] = (val, sorted(C), Z, Y)
    return (Z if target == 'Z' else 4 * Y + Z // 64)


t0 = time.time()
rows = list(FOUR)
while time.time() - t0 < SECONDS:
    row = rng.choice(rows)
    target = rng.choice(['Z', 'Y', 'Y'])
    cur = start(row)
    v = value(cur, row, target)
    if v is None:
        continue
    stall = 0
    while stall < 120 and time.time() - t0 < SECONDS:
        cand = mutate(cur)
        w = value(cand, row, target)
        if w is not None and w >= v:
            if w > v:
                stall = 0
            cur, v = cand, w
        stall += 1
print('SUMMARY climb18 seed %d seconds %d: multisets %d, failures %d' % (SEED, SECONDS, count, fails))
for key in sorted(best):
    val, C, Z, Y = best[key]
    print('largest', key[1], 'in the row', key[0], ':', val, '(Z', Z, 'Y', Y, ') on Z_%d' % N, C)
