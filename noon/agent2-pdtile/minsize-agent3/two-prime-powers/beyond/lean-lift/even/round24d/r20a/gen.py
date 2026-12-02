"""R20a: the families of multisets of twenty-four elements for frame24.py.  Every multiset is written by residues
(the record's residues modulo 243 are kept: its 3-tree), so that each case of the text is met on purpose.
usage: gen.py     (writes fam-a.txt, fam-b.txt, fam-c.txt)"""
import random
import rlib

REC = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579,
       237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
NREC = 467775
REC, _ = rlib.order_row(REC, NREC)          # C at 0..19, P at 20, 21, P' at 22, 23
K8 = [4, 5, 11, 13, 16, 17, 18, 19]; K6 = [0, 1, 2, 6, 14, 15]; K6b = [3, 7, 8, 9, 10, 12]
UNITS = [[0], [1, 2], [3], [4], [5], [6], [7, 8], [9, 10], [11], [12], [13], [14, 15], [16], [17], [18], [19]]   # equal elements of C


def crt(rs, ms):
    x, M = 0, 1
    for r, m in zip(rs, ms):
        # solve x' = x (mod M), x' = r (mod m)
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t
        M *= m
    return x


def build(r243, r25, r7, r11, m7=7):
    n = 243 * 25 * m7 * 11
    return n, [crt([r243[k], r25[k], r7[k], r11[k]], [243, 25, m7, 11]) for k in range(24)]


R243 = [x % 243 for x in REC]; R25 = [x % 25 for x in REC]; R7 = [x % 7 for x in REC]; R11 = [x % 11 for x in REC]
lines_a, lines_b, lines_c = [], [], []


def add(lines, label, n, B):
    assert len(B) == 24
    lines.append('%s | %d | %s' % (label, n, ' '.join(str(x) for x in B)))


rnd = random.Random(20261202)

# ---- family A: case (alpha) ----
n, B = build(R243, R25, R7, R11)
assert sorted(B) == sorted(REC)
add(lines_a, 'A1 record rebuilt', n, B)
# A2: the record with the pairs moved modulo 7
pairs7 = [(a, a) for a in range(7) if a != 4] + [(4, 0), (4, 1), (0, 3), (1, 2), (1, 5), (0, 1), (5, 6), (3, 6)]
for a, b in pairs7:
    r7 = R7[:20] + [a, a, b, b]
    n, B = build(R243, R25, r7, R11)
    add(lines_a, 'A2 record, pairs at %d, %d modulo 7' % (a, b), n, B)
# A3: FORM(1), shape (A), n_q = (2,2,2,2,0,0,0)
r7c = [None] * 20
for k, c in zip(K8, [0, 0, 1, 1, 2, 2, 3, 3]): r7c[k] = c
for k, c in zip(K6, [4, 5, 5, 4, 6, 6]): r7c[k] = c
for k, c in zip(K6b, [4, 5, 5, 6, 6, 4]): r7c[k] = c
for a, b in [(0, 1), (2, 3), (1, 3), (0, 2)] + [(a, a) for a in range(7)] + [(0, 4), (1, 5), (3, 6), (4, 5), (5, 6)]:
    n, B = build(R243, R25, r7c + [a, a, b, b], R11)
    add(lines_a, 'A3 FORM(1) (4,4,4,2,2,2,2), pairs at %d, %d modulo 7' % (a, b), n, B)
# A4: FORM(1), shape (A), n_q = (2,2,2,1,1,0,0)
r7d = [None] * 20
for k, c in zip(K8, [0, 0, 1, 1, 2, 2, 3, 4]): r7d[k] = c
for k, c in zip(K6, [3, 5, 5, 4, 6, 6]): r7d[k] = c
for k, c in zip(K6b, [3, 5, 5, 6, 6, 4]): r7d[k] = c
for a, b in [(0, 1), (3, 4), (0, 0), (3, 3), (5, 5), (0, 5)]:
    n, B = build(R243, R25, r7d + [a, a, b, b], R11)
    add(lines_a, 'A4 FORM(1) (4,4,3,3,2,2,2), pairs at %d, %d modulo 7' % (a, b), n, B)
# A5: a pair with its two elements in two classes modulo 7 (Lemma P7)
for pa, pb in [((0, 1), (2, 2)), ((0, 1), (0, 1)), ((0, 1), (2, 3)), ((0, 4), (1, 1)), ((0, 1), (1, 0))]:
    n, B = build(R243, R25, r7c + list(pa) + list(pb), R11)
    add(lines_a, 'A5 FORM(1) (4,4,4,2,2,2,2), P at %s, P\' at %s modulo 7' % (pa, pb), n, B)
# A6: 49 in the modulus, no 11: shape (B) at level 2, and shape (A) at level 2
def build49(r243, r25, r49):
    n = 243 * 25 * 49
    return n, [crt([r243[k], r25[k], r49[k]], [243, 25, 49]) for k in range(24)]
r49 = [None] * 20
for k, c in zip([4, 5, 11, 13], [0, 7, 14, 21]): r49[k] = c
for k, c in zip([0, 1, 2], [28, 35, 42]): r49[k] = c
for k, c in zip([3, 7, 8], [28, 35, 42]): r49[k] = c
for k, c in zip([16, 17, 18, 19], [1, 8, 15, 22]): r49[k] = c
for k, c in zip([6, 14, 15], [29, 36, 43]): r49[k] = c
for k, c in zip([9, 10, 12], [29, 36, 43]): r49[k] = c
for a, b in [(0, 0), (0, 1), (28, 28), (28, 29), (2, 2), (0, 7)]:
    n, B = build49(R243, R25, r49 + [a, a, b, b])
    add(lines_a, 'A6 FORM(2) shape (B) on Z_297675, pairs at %d, %d modulo 49' % (a, b), n, B)
r49a = [7 * c + 3 for c in r7c]
for a, b in [(3, 10), (3, 3), (31, 31), (0, 0), (3, 31)]:
    n, B = build49(R243, R25, r49a + [a, a, b, b])
    add(lines_a, 'A6 FORM(2) shape (A) on Z_297675, pairs at %d, %d modulo 49' % (a, b), n, B)

# ---- family B: the other cases, by dealing the classes modulo 5 again ----
def deal(sizes_c, rnd):
    """classes modulo 5 for the sixteen units of C with the sizes sizes_c (a dict class -> number of elements of C)"""
    while True:
        units = UNITS[:]
        rnd.shuffle(units)
        left = dict(sizes_c); r5 = [None] * 20; ok = True
        for u in sorted(units, key=lambda u: -len(u)):
            cands = [c for c in left if left[c] >= len(u)]
            if not cands:
                ok = False; break
            c = rnd.choice(cands)
            for k in u: r5[k] = c
            left[c] -= len(u)
        if ok and all(x == 0 for x in left.values()):
            return r5


def r25_of(r5, rnd, plain):
    t = {}
    out = []
    for k in range(24):
        key = (REC[k], r5[k])
        if key not in t:
            t[key] = 0 if plain else rnd.randrange(5)
        out.append(r5[k] + 5 * t[key])
    return out


def shuffled(R, rnd):
    """the residues of the units permuted among the units of the same size"""
    out = R[:]
    for size in (1, 2):
        us = [u for u in UNITS if len(u) == size]
        vals = [R[u[0]] for u in us]
        rnd.shuffle(vals)
        for u, x in zip(us, vals):
            for k in u: out[k] = x
    return out


CASES = [
    ('beta', {0: 2, 1: 6, 2: 4, 3: 4, 4: 4}, [0, 0], [0, 0]),
    ("beta'", {0: 4, 1: 6, 2: 2, 3: 4, 4: 4}, [0, 0], [2, 2]),
    ('gamma fours', {0: 6, 1: 6, 2: 2, 3: 2, 4: 4}, [2, 2], [3, 3]),
    ('gamma sixes', {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}, [0, 0], [1, 1]),
    ('delta one pair', {0: 5, 1: 5, 2: 2, 3: 4, 4: 4}, [0, 1], [2, 2]),
    ('delta one pair b', {0: 6, 1: 5, 2: 3, 3: 2, 4: 4}, [1, 2], [3, 3]),
    ('delta two pairs', {0: 5, 1: 5, 2: 3, 3: 3, 4: 4}, [0, 1], [2, 3]),
    ('delta two pairs b', {0: 6, 1: 4, 2: 3, 3: 4, 4: 3}, [1, 2], [1, 4]),
    ('delta= sixes', {0: 4, 1: 4, 2: 4, 3: 4, 4: 4}, [0, 1], [0, 1]),
    ('delta= six four', {0: 4, 1: 6, 2: 2, 3: 4, 4: 4}, [0, 2], [0, 2]),
    ('delta= fours', {0: 6, 1: 6, 2: 2, 3: 2, 4: 4}, [2, 3], [2, 3]),
    ('alpha dealt', {0: 6, 1: 6, 2: 0, 3: 4, 4: 4}, [2, 2], [2, 2]),
]
for name, sizes_c, cp, cq in CASES:
    reps = 4 if name in ('beta', 'delta= sixes', 'delta= six four', 'delta= fours') else 3
    for rep in range(reps):
        r5 = deal(sizes_c, rnd) + cp + cq
        r25 = r25_of(r5, rnd, plain=(rep == 0))
        r7 = R7 if rep < 2 else shuffled(R7, rnd)
        r11 = R11 if rep < 2 else shuffled(R11, rnd)
        r243 = R243[:]
        n, B = build(r243, r25, r7, r11)
        add(lines_b, 'B %s, deal %d' % (name, rep), n, B)

# ---- family C: Lemma I24 (a) where eta is not one-to-one; small moduli ----
add(lines_c, 'C1 referee u22a\'s multiset on Z_1785 (from U22\'s text)', 1785,
    [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816, 85, 49, 1715, 1394])
# the recipe: A has the kind 17 (sixteen single classes of 17 in one class modulo 7; six in one class modulo 17 in the six
# other classes modulo 7), five equal sums 2 on the classes modulo 5; P = one of the six and one of the sixteen;
# P' = P with the residues modulo 5 and modulo 119 crossed.
def kind17(sizes, rnd, cross=True, mod3=(1, 2)):
    n = 3 * 5 * 7 * 17
    six = []; sixteen = []
    cls5 = []
    for c, s in enumerate(sizes):
        cls5 += [c] * s
    # every class of s elements holds (s - 2) / 2 of the six
    six5 = []; rest5 = []
    for c, s in enumerate(sizes):
        six5 += [c] * ((s - 2) // 2); rest5 += [c] * (s - (s - 2) // 2)
    assert len(six5) == 6 and len(rest5) == 16
    r17_six = rnd.randrange(17)
    r17_rest = [x for x in range(17) if x != r17_six]
    r7_rest = rnd.randrange(7)
    r7_six = [x for x in range(7) if x != r7_rest]
    rnd.shuffle(r17_rest); rnd.shuffle(r7_six); rnd.shuffle(six5); rnd.shuffle(rest5)
    six = [(six5[k], r7_six[k], r17_six) for k in range(6)]
    sixteen = [(rest5[k], r7_rest, r17_rest[k]) for k in range(16)]
    # P: one of the six and one of the sixteen, in two classes modulo 5
    for a in range(6):
        for b in range(16):
            if six[a][0] != sixteen[b][0]:
                break
        else:
            continue
        break
    p1, p2 = six[a], sixteen[b]
    Cel = [x for k, x in enumerate(six) if k != a] + [x for k, x in enumerate(sixteen) if k != b]
    if cross:
        q, q2 = (p1[0], p2[1], p2[2]), (p2[0], p1[1], p1[2])
    else:
        q, q2 = (p1[0], p1[1], p1[2]), (p2[0], p2[1], p2[2])
    B = [crt([0, x[0], x[1], x[2]], [3, 5, 7, 17]) for x in Cel] + [crt([mod3[0], x[0], x[1], x[2]], [3, 5, 7, 17]) for x in (p1, p2)] + \
        [crt([mod3[1], x[0], x[1], x[2]], [3, 5, 7, 17]) for x in (q, q2)]
    return n, B
for sizes in ([6, 6, 4, 4, 2], [8, 4, 4, 4, 2], [6, 6, 6, 2, 2], [8, 6, 4, 2, 2], [8, 8, 2, 2, 2], [6, 4, 4, 4, 4], [10, 4, 4, 2, 2]):
    for cross in (True, False):
        n, B = kind17(sizes, rnd, cross)
        add(lines_c, 'C2 kind 17, A of list %s, P\' %s' % (sizes, 'crossed' if cross else 'equal to P'), n, B)
# random multisets on small moduli with much structure: C in class 0 modulo 3, the pairs in classes 1 and 2
def small(n, rnd, style):
    k3 = rlib.v(3, n); m3 = 3 ** k3
    mods = [p ** k for p, k in rlib.factor(n // m3).items()]
    pool3 = sorted(rnd.sample(range(m3 // 3), min(m3 // 3, 2)))
    pool = [sorted(rnd.sample(range(m), min(m, rnd.choice([2, 3, 5, 7])))) for m in mods]
    def el(c3, res=None):
        res = [rnd.choice(pl) for pl in pool] if res is None else res
        return crt([c3 + 3 * rnd.choice(pool3)] + res, [m3] + mods), res
    C = [el(0)[0] for _ in range(10)]
    C = C + C if style % 2 == 0 else C + [el(0)[0] for _ in range(10)]
    p, rp = el(1); q, rq = el(2)
    if style % 3 == 0:
        P = [p, p]; Q = [q, q]
    elif style % 3 == 1:
        P = [p, el(1)[0]]; Q = [q, el(2)[0]]
    else:
        p2, rp2 = el(1)
        P = [p, p2]; Q = [el(2, rp)[0], el(2, rp2)[0]]        # P' has the residues of P at every e prime to 3
    return C + P + Q
for n in (315, 1155, 3465, 2205, 15015, 525):
    for style in range(6):
        for rep in range(2):
            add(lines_c, 'C3 random on Z_%d, style %d' % (n, style), n, small(n, rnd, style))

for fn, lines in (('fam-a.txt', lines_a), ('fam-b.txt', lines_b), ('fam-c.txt', lines_c)):
    with open(fn, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    print('RESULT: %s written with %d multisets' % (fn, len(lines)))
