"""Role R888.  A battery of multisets of the row (8,8,8), each counted EXACTLY over all signings with every clause of
Statement C, Lemma III888 and Lemma S888 asserted (pieces888.analyse).  Kinds:
  heavy   one full group at 5 with a heavy list L and a way k drawn at random (all thirteen lists in turn)
  two     a way k with at least two large unions (drawn from the ways of table (G2)), B heavy or not
  second  as 'heavy' or 'two', on a modulus with 25: the second digits of 5 drawn from a small pool
  random  residues drawn from small pools, no plan at 5
  fives   (added after the reports) a way with two unions that are one full group (5,5,2,2,2) at one level (Statement O1)
  twoclass  (added after the reports) B in two classes modulo 5: referee r888b's multisets E1 to E4 moved by a unit and a shift modulo 25
The residues modulo 7 (and 49) and the higher digits of 3 are drawn from small pools, so that pairs, fours and classes
(4,2,2) occur.  usage: battery.py seconds seed"""
import sys, time, random, itertools
from pieces888 import analyse
from s888 import HEAVY, comps, LARGE
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
PERMS = sorted({q for s in LARGE for q in itertools.permutations(s)})
ALL = list(comps(8, (8, 8, 8, 8, 8)))
def way_heavy(rng, L):
    L = list(L); rng.shuffle(L)
    while True:
        k1 = rng.choice([k for k in comps(8, tuple(L))]); r1 = tuple(a - b for a, b in zip(L, k1))
        c2 = list(comps(8, r1))
        if c2:
            k2 = rng.choice(c2); return [k1, k2, tuple(a - b for a, b in zip(r1, k2))]
def way_two(rng):
    while True:
        k1 = rng.choice(ALL); part = [tuple(a - b for a, b in zip(s, k1)) for s in PERMS if all(a >= b for a, b in zip(s, k1))]
        if part: return [k1, rng.choice(part), rng.choice(part)]
E_TEMPL = [[[0] * 7 + [1], [0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21]], [[0] * 6 + [1, 1], [0] * 6 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]],
           [[0] * 5 + [5] * 3, [0] * 5 + [5] * 3, [10, 15, 20, 1, 6, 11, 16, 21]], [[0] * 5 + [1] * 3, [0] * 5 + [1] * 3, [5, 10, 15, 20, 6, 11, 16, 21]]]
def make(rng, kind, a3, p5, p7):
    mods = (3 ** a3, p5, p7)
    if kind == 'random': fives = [[rng.randrange(p5) for i in range(8)] for j in range(3)]
    elif kind == 'fives':               # a way with two unions that are one full group (5,5,2,2,2) (Statement O1), drawn; second digits from a small pool
        P5 = sorted(set(itertools.permutations((5, 5, 2, 2, 2))))
        while True:
            k1 = rng.choice(ALL); part = [tuple(a - b for a, b in zip(s, k1)) for s in P5 if all(a >= b for a, b in zip(s, k1))]
            if part: k = [k1, rng.choice(part), rng.choice(part)]; break
        pool2 = [rng.randrange(p5 // 5) for i in range(rng.choice((1, 2, 3, 5)))] if p5 > 5 else [0]; fives = []
        for j in range(3):
            row = []
            for c in range(5): row += [c + 5 * rng.choice(pool2) for i in range(k[j][c])]
            rng.shuffle(row); fives.append(row)
        rng.shuffle(fives)
    elif kind == 'twoclass':            # referee r888b's multisets E1 to E4 (unions that are two full groups at level 2 of 5, or a full group and two outside), moved by a unit and a shift modulo 25, the classes in a drawn order
        T = rng.choice(E_TEMPL); u = rng.choice([x for x in range(1, 25) if x % 5]); t = rng.randrange(25)
        fives = [[(u * x + t) % 25 for x in row] for row in T]; rng.shuffle(fives); assert p5 == 25
        for row in fives: rng.shuffle(row)
    else:
        k = way_heavy(rng, rng.choice(HEAVY)[0]) if kind == 'heavy' else way_two(rng)
        fives = []
        pool2 = [rng.randrange(p5 // 5) for i in range(rng.choice((1, 2, 3, 5)))] if p5 > 5 else [0]
        for j in range(3):
            row = []
            for c in range(5): row += [c + 5 * rng.choice(pool2) for i in range(k[j][c])]
            rng.shuffle(row); fives.append(row)
    pool7 = [rng.randrange(p7) for i in range(rng.choice((1, 3, 5, 7, 7)))]
    B = []
    for j in range(3):
        pool3 = [rng.randrange(3 ** (a3 - 1)) for i in range(rng.choice((1, 2, 3, 3)))]
        hi = [rng.choice(pool3) for i in range(4)]; hi = hi + hi if rng.random() < 0.6 else [rng.choice(pool3) for i in range(8)]
        if rng.random() < 0.4 and a3 >= 2: hi = [pool3[0]] * 4 + [(pool3[0] + 3 ** (a3 - 2)) % 3 ** (a3 - 1)] * 2 + [(pool3[0] + 2 * 3 ** (a3 - 2)) % 3 ** (a3 - 1)] * 2   # a class (4,2,2)
        sev = [rng.choice(pool7) for i in range(4)]; sev = sev + sev if rng.random() < 0.5 else [rng.choice(pool7) for i in range(8)]
        for i in range(8): B.append(crt((j + 3 * hi[i], fives[j][i], sev[i]), mods))
    return mods[0] * mods[1] * mods[2], B
if __name__ == '__main__':
    secs = float(sys.argv[1]); seed = int(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    done = {}; mx = dict(S=0, III=0, Np=0, out=0, SNp=0, n_notlarge=0); nlarge = 0; nheavy = 0; ntable = 0; where = {}
    plan = [('heavy', 1, 5, 7), ('two', 1, 5, 7), ('heavy', 2, 5, 7), ('two', 3, 5, 7), ('second', 1, 25, 7), ('random', 3, 5, 7), ('heavy', 3, 5, 1), ('second', 2, 25, 1), ('two', 1, 5, 49), ('random', 2, 25, 7), ('twoclass', 1, 25, 7), ('twoclass', 1, 25, 1), ('twoclass', 2, 25, 7), ('twoclass', 1, 25, 7), ('fives', 1, 5, 7), ('fives', 1, 25, 7), ('fives', 2, 5, 1), ('fives', 1, 5, 49)]
    q = 0; nfv = {}
    while time.time() - t0 < secs:
        kind, a3, p5, p7 = plan[q % len(plan)]; q += 1
        k2 = kind if kind != 'second' else rng.choice(('heavy', 'two'))
        n, B = make(rng, k2, a3, p5, p7)
        r = analyse(n, B, quiet=True); done[kind] = done.get(kind, 0) + 1
        if any(r['large']): nlarge += 1
        else: mx['S_nolarge'] = max(mx.get('S_nolarge', 0), r['S'])
        if r['heavy']: nheavy += 1
        nfv[r['fives']] = nfv.get(r['fives'], 0) + 1
        if r['table']: ntable += 1
        for key in ('S', 'III', 'Np', 'out'):
            if r[key] > mx[key]: mx[key] = r[key]; where[key] = (n, sorted(B))
        mx['SNp'] = max(mx['SNp'], r['S'] + r['Np'])
        for nn, lg in zip(r['n_union'], r['large']):
            if lg is None: mx['n_notlarge'] = max(mx['n_notlarge'], nn)
    tot = sum(done.values())
    print(f'battery: seed {seed}, {tot} multisets of the row counted exactly in {round(time.time() - t0)} s, by kind {sorted(done.items())}; every clause asserted on each, no assertion failed')
    print(f'   with a large union: {nlarge}; heavy: {nheavy}; with the table\'s bounds for the pairs asserted (heavy, or two large unions at one level): {ntable}')
    print(f'   largest values met: |S\'| {mx["S"]} (bound 13824), |III \\ F_0| {mx["III"]} (bound 57248), |N\'(B)| {mx["Np"]}, |S\'| + |N\'(B)| {mx["SNp"]}, bad outside F_0 {mx["out"]}; largest |N\'| of a union that is not large {mx["n_notlarge"]} (bound 96)')
    print('   largest |S\'| of a multiset without a large union:', mx.get('S_nolarge', 0))
    print('   multisets by the number of unions that are fives (number, multisets):', sorted(nfv.items()))
    print(f'   the multiset with the largest |S\'|: Z_{where["S"][0]} {where["S"][1]}')
