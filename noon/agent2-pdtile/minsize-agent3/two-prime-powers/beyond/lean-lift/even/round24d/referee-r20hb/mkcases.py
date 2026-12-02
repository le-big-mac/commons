"""Builds the referee's multisets: the record's twelve pairs on Z_93555 (the planner's sp24.py has them as data) keep
their residues modulo 243, 7 and 11; the residues modulo 5 are mine, for each list and each placement of the two
small pairs.  Elements of a pair may get different residues modulo 5 (a split pair; a broken pair of C).
Writes a python literal for cntref.py.   usage: mkcases.py OUT [which]"""
import sys, random
CP = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; PP, PP2 = 45826, 65846; n = 93555
REC = 501954; TT = 335920

def crt(res, mods):
    x, m = 0, 1
    for r, q in zip(res, mods):
        t = ((r - x) * pow(m, -1, q)) % q; x += m * t; m *= q
    return x % m

def el(base, r5):
    x = crt([base % 243, r5, base % 7, base % 11], [243, 5, 7, 11])
    assert x % 243 == base % 243 and x % 5 == r5 and x % 77 == base % 77
    return x

def build(cres, pres, p2res, order=None):
    """cres: twenty residues modulo 5 for the elements of C (two for each pair, in the order of the pairs)"""
    order = order or list(range(10))
    assert len(cres) == 20
    Cl = [el(CP[order[k // 2]], cres[k]) for k in range(20)]
    return Cl, [el(PP, pres[0]), el(PP, pres[1])], [el(PP2, p2res[0]), el(PP2, p2res[1])]

def fill(counts):
    """counts: how many elements of C in each class modulo 5; pairs first, a broken pair where two counts are odd"""
    assert sum(counts) == 20
    odd = [c for c in range(5) if counts[c] % 2]
    assert len(odd) in (0, 2)
    res = []
    for c in range(5): res += [c] * (counts[c] - counts[c] % 2)
    if odd: res += odd
    return res

N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056}
cases = []
def add(name, lst, counts, pres, p2res, S, z, extra=None, order=None):
    Cl, P, P2 = build(fill(counts), pres, p2res, order)
    exp = {'list': lst, 'S<=': S, 'N<=': N24[tuple(lst)], 'out<=': min(REC, TT + 4 * z + S + N24[tuple(lst)])}
    exp.update(extra or {})
    cases.append((name, n, Cl, P, P2, exp))

rng = random.Random(20261202)
def shuf():
    o = list(range(10)); rng.shuffle(o); return o

Z1 = 32428
# ---- (8,4,4,4,4): class 0 has eight
L = [8, 4, 4, 4, 4]
add('(8,4,4,4,4) pi1: P u P2 the class 1 of four (the planner\'s A1 order)', L, [8, 0, 4, 4, 4], [1, 1], [1, 1], 7682, 31892, {'listA': [8, 4, 4, 4, 2], 'Z<=': 31778, 'total=': 3205646, 'S=': 7682})
add('(8,4,4,4,4) pi1: P u P2 the class 1 of four (shuffled pairs)', L, [8, 0, 4, 4, 4], [1, 1], [1, 1], 7682, 31892, {'listA': [8, 4, 4, 4, 2], 'Z<=': 31778}, shuf())
add('(8,4,4,4,4) pi2: both pairs inside the class of eight', L, [4, 4, 4, 4, 4], [0, 0], [0, 0], 4106, Z1, {'listA': [6, 4, 4, 4, 4], 'total=': 3202070, 'S=': 4106})
add('(8,4,4,4,4) pi3: P inside the eight, P2 inside a four', L, [6, 2, 4, 4, 4], [0, 0], [1, 1], 514, Z1)
add('(8,4,4,4,4) pi3: P split over the eight and a four, P2 inside another four', L, [7, 3, 2, 4, 4], [0, 1], [2, 2], 514, Z1)
add('(8,4,4,4,4) pi3: both pairs split, P over classes 0, 1 and P2 over classes 0, 2', L, [6, 3, 3, 4, 4], [0, 1], [0, 2], 514, Z1)
add('(8,4,4,4,4) pi4: both pairs split over the eight and one four', L, [6, 2, 4, 4, 4], [0, 1], [0, 1], 5174, Z1, {'NA<=': 4614})
add('(8,4,4,4,4) pi4: both pairs split over two fours', L, [8, 2, 2, 4, 4], [1, 2], [1, 2], 5174, Z1, {'NA<=': 4614})
# ---- (10,4,4,4,2): class 0 has ten, class 4 has two
L = [10, 4, 4, 4, 2]
add('(10,4,4,4,2) pi1: P u P2 the class 1 of four', L, [10, 0, 4, 4, 2], [1, 1], [1, 1], 7522, 32178, {'listA': [10, 4, 4, 2, 2], 'Z<=': 31792})
add('(10,4,4,4,2) pi1: P u P2 the class 1 of four (shuffled pairs)', L, [10, 0, 4, 4, 2], [1, 1], [1, 1], 7522, 32178, {'listA': [10, 4, 4, 2, 2], 'Z<=': 31792}, shuf())
add('(10,4,4,4,2) pi2: both pairs inside the class of ten', L, [6, 4, 4, 4, 2], [0, 0], [0, 0], 3842, Z1, {'listA': [8, 4, 4, 4, 2]})
add('(10,4,4,4,2) pi3: P the whole class of two, P2 inside the ten', L, [8, 4, 4, 4, 0], [4, 4], [0, 0], 514, Z1)
add('(10,4,4,4,2) pi3: P inside one four, P2 inside another', L, [10, 2, 2, 4, 2], [1, 1], [2, 2], 514, Z1)
add('(10,4,4,4,2) pi4: both pairs split over the ten and the class of two (C misses that class)', L, [8, 4, 4, 4, 0], [0, 4], [0, 4], 5174, Z1, {'NA<=': 4614})
add('(10,4,4,4,2) pi4: both pairs split over two fours', L, [10, 2, 2, 4, 2], [1, 2], [1, 2], 5174, Z1, {'NA<=': 4614})
# ---- (6,6,6,4,2): classes 0, 1, 2 have six, class 3 four, class 4 two
L = [6, 6, 6, 4, 2]
add('(6,6,6,4,2) pi1: P u P2 the class of four', L, [6, 6, 6, 0, 2], [3, 3], [3, 3], 7264, Z1, {'listA': [6, 6, 6, 2, 2]})
add('(6,6,6,4,2) pi2: both pairs inside one six', L, [2, 6, 6, 4, 2], [0, 0], [0, 0], 4114, Z1, {'listA': [6, 6, 4, 4, 2]})
add('(6,6,6,4,2) pi3: P the whole class of two, P2 inside the four', L, [6, 6, 6, 2, 0], [4, 4], [3, 3], 514, Z1)
add('(6,6,6,4,2) pi3: P split over a six and the four, P2 inside another six', L, [5, 4, 6, 3, 2], [0, 3], [1, 1], 514, Z1)
add('(6,6,6,4,2) pi4: both pairs split over two sixes', L, [4, 4, 6, 4, 2], [0, 1], [0, 1], 5174, Z1, {'NA<=': 4614})
# ---- the record's list, case (alpha), on this modulus (a calibration against the text's part 3: 501666)
L = [6, 6, 4, 4, 4]
add('(6,6,4,4,4) case alpha (calibration)', L, [6, 6, 0, 4, 4], [2, 2], [2, 2], 7714, 31848, {'listA': [6, 6, 4, 4, 2]})
add('(6,6,4,4,4) pi4: both pairs split over the two sixes', L, [4, 4, 4, 4, 4], [0, 1], [0, 1], 5174, Z1, {'NA<=': 4614})
# ---- not heavy
def addnh(name, counts, pres, p2res, order=None):
    Cl, P, P2 = build(fill(counts), pres, p2res, order)
    cases.append((name, n, Cl, P, P2, {'S<=': 8206, 'N<=': 17440, 'out<=': 493054}))
addnh('not heavy: four classes (8,8,4,4), P u P2 a class of four', [8, 8, 0, 4, 0], [2, 2], [2, 2])
addnh('not heavy: (7,5,4,4,4), P u P2 a class of four, a broken pair of C', [7, 5, 0, 4, 4], [2, 2], [2, 2])
addnh('not heavy: (6,4,4,4,4) with two more in... (7,7,4,4,2), pairs split', [6, 6, 4, 4, 0], [0, 4], [1, 4])

which = sys.argv[2] if len(sys.argv) > 2 else 'all'
if which == 'first': cases = cases[:1]
open(sys.argv[1], 'w').write(repr(cases))
print('%d cases written' % len(cases))
