# rf_rows.py SEED SECONDS : the case (O1) on Z_4849845 and on Z_(4849845*3) (the split at level 1 or 2):
# the brief's multiset, Proposition X's and near ones, with the residues modulo 3 dealt again to another first split;
# asserted in each: count <= the row of its 3-split, the rows READ FROM THE TEXT's table.
import sys, time, random, re
from rf_cnt import *
from rf_lib2 import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
rows = {}
for line in open('/home/agent3/lean/lift-check/even/round21/o21/result.as-returned.md'):
    m = re.match(r'\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if m: rows[tuple(int(x) for x in m.group(1).split(','))] = int(m.group(5))
assert len(rows) == 47 and max(rows.values()) == 215998, len(rows)
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
X = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
mods = [3, 5, 7, 11, 13, 17, 19]; C = Counter(21)
splits = [s for s in rows if len(s) > 1]
met = {}; ratio = (0, None); nall = 0
while time.time() - t0 < secs:
    R = [[b % q for q in mods] for b in rng.choice([PIC, PIC, X])]
    for _ in range(rng.choice([0, 0, 1, 2])):
        i = rng.randrange(21); k = rng.randrange(1, 7); R[i][k] = R[rng.randrange(21)][k]
    s = rng.choice(splits + [(17, 3, 1), (15, 3, 3), (13, 5, 3), (19, 2), (16, 5), (11, 5, 5), (9, 7, 5)] * 3 + [(21,)] * 2)
    order = list(range(21)); rng.shuffle(order); lab = []
    for t, c in enumerate(s): lab += [t] * c
    perm = rng.sample(range(3), 3)
    lvl = rng.choice([1, 1, 2])
    if lvl == 1:
        n = 4849845; m3 = 3
        for j, i in enumerate(order): R[i][0] = perm[lab[j]]
    else:
        n = 4849845 * 3; m3 = 9; low = rng.randrange(3)
        for j, i in enumerate(order): R[i][0] = low + 3 * perm[lab[j]]
    B = [crt(r, [m3] + mods[1:]) for r in R]
    j0 = first_split(B, 3, n); sp = (21,) if j0 is None else classes(B, 3, j0)
    assert sp == s, (sp, s)
    c, least, _ = count(B, n, C=C); nall += 1
    assert c <= rows[sp], ("ABOVE ITS ROW", sp, c, rows[sp], n, B)
    assert c <= 215998
    met[sp] = max(met.get(sp, 0), c)
    if c / rows[sp] > ratio[0]: ratio = (c / rows[sp], sp, c, rows[sp])
print("seed %d, %d s: multisets counted exactly: %d; rows met: %d of 47; asserted in each: count <= the row of its 3-split as the text's table has it" % (seed, int(time.time() - t0), nall, len(met)))
print("  the largest count met:", max(met.values()), "; the largest quotient count/row: %.4f at %s (%d of %d)" % ratio)
print("  the five rows closest:", sorted(((met[s] / rows[s], s, met[s], rows[s]) for s in met), reverse=True)[:5])
