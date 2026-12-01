# hosttest.py SEED SECONDS -- eighteen elements ALONE that are B less a class of four, B one full group (6,6,4,4,2)
# at level 1 of 5: classes modulo 5 of sizes (6,6,4,2) and one class missed; a second level of 5 inside the classes of
# six laid so that unions of two 3-classes hold full groups (1^5).  Held against Lemma H22 (b) (|Y| <= 84, |Z| <= 8484
# in the row (10,4,4); x_C <= 96, 146, 52, 94) and against the referee's own claim (E1): Y = 0, <= 24, <= 22, <= 32 and
# |Z(C)| <= 8432 in every row.
import sys, time, random
from rlib import Count
from gen import crt, tree3

SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
rng = random.Random(SEED)
ROWS = [(10, 4, 4), (8, 6, 4), (14, 2, 2), (6, 6, 6)]
TEXTCAP = {(6, 6, 6): 8432 + 96, (8, 6, 4): 8432 + 146, (10, 4, 4): 8484, (14, 2, 2): 8432 + 94}
MINEY = {(6, 6, 6): 0, (8, 6, 4): 24, (10, 4, 4): 22, (14, 2, 2): 32}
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


def design(row):
    """list of (class3, residue modulo 25) for the eighteen elements."""
    out = []
    big = 0
    designed = rng.random() < 0.7
    if designed and row != (6, 6, 6):
        small = [1, 2]
        for c5 in (0, 1):
            digs = list(range(5))
            rng.shuffle(digs)
            for d in digs[:4]:
                out.append((big, c5 + 5 * d))
            for t in small:
                out.append((t, c5 + 5 * (digs[4] if rng.random() < 0.85 else rng.randrange(5))))
        room = [row[0] - 8, row[1] - 2, row[2] - 2]
        pairs = [(2, 0), (2, 0), (3, 0)]          # c_4 as two pairs, c_2 as one pair, all with second digit 0
        if rng.random() < 0.3:
            pairs = [(2, rng.randrange(5)), (2, rng.randrange(5)), (3, rng.randrange(5))]
        rng.shuffle(pairs)
        for c5, d in pairs:
            cand = [t for t in range(3) if room[t] >= 2]
            if not cand:
                return None
            t = rng.choice(cand)
            room[t] -= 2
            out += [(t, c5 + 5 * d)] * 2
        return out
    # random lay: the classes modulo 5 (6,6,4,2) over the three 3-classes, second digits at random or full
    elems = []
    for c5, size in ((0, 6), (1, 6), (2, 4), (3, 2)):
        if size == 6 and rng.random() < 0.7:
            digs = [0, 1, 2, 3, 4, rng.randrange(5)]
        else:
            dd = rng.randrange(5)
            digs = [dd] * size if rng.random() < 0.6 else [rng.randrange(5) for _ in range(size)]
        elems += [c5 + 5 * d for d in digs]
    rng.shuffle(elems)
    k = 0
    for t, size in enumerate(row):
        for _ in range(size):
            out.append((t, elems[k]))
            k += 1
    return out


t0 = time.time()
while time.time() - t0 < SECONDS:
    row = rng.choice(ROWS)
    d = design(row)
    if d is None:
        continue
    k = rng.choice([3, 3, 4])
    with7 = rng.random() < 0.3
    n = 3 ** k * 25 * (7 if with7 else 1)
    C = []
    for t in range(3):
        mem = sorted(r for (tt, r) in d if tt == t)
        # units: equal residues modulo 25 inside one 3-class stay together with probability 0.8
        units = []
        for r in mem:
            if units and units[-1][0] == r and rng.random() < 0.8:
                units[-1][1] += 1
            else:
                units.append([r, 1])
        res3 = tree3(len(units), 1, k, rng, base=t, stay=0.4)
        for (r, mult), a3 in zip(units, res3):
            x = crt(a3, 3 ** k, r, 25)
            if with7:
                x = crt(x, 3 ** k * 25, rng.choice([0, 0, 0, 1, 2]), 7)
            C += [x] * mult
    ct = Count(C, n)
    sizes = tuple(sorted((len(c) for c in ct.classes), reverse=True))
    if ct.j0 is None or sizes != row:
        continue
    count += 1
    Z = int(ct.Z().sum()); Y = int(ct.Y().sum())
    info = (row, n, sorted(C), Z, Y)
    check('H22 (b): |Z(C)| <= the number of its row (8528, 8578, 8484, 8526)', Z <= TEXTCAP[row], info)
    if row == (10, 4, 4):
        check('H22 (b): |Y(C)| <= 84 in the row (10,4,4)', Y <= 84, info)
    check('MINE (E1): |Y(C)| <= 0, 24, 22, 32 by row', Y <= MINEY[row], info)
    check('MINE (E1): |Z(C)| <= 8432', Z <= 8432, info)
    mx('Y %s' % (row,), Y); mx('Z %s' % (row,), Z)
    if Y:
        stats['multisets with Y > 0 %s' % (row,)] = stats.get('multisets with Y > 0 %s' % (row,), 0) + 1
    stats['multisets %s' % (row,)] = stats.get('multisets %s' % (row,), 0) + 1

print('SUMMARY hosttest seed %d seconds %d: multisets %d, failures %d' % (SEED, SECONDS, count, fails))
for key in sorted(stats):
    print(key, stats[key])
