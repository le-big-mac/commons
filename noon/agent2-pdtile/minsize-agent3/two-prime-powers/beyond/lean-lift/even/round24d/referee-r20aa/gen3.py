# Referee r20aa: structured multisets of twenty-four elements, first split (20,2,2).  My own builder.
import random, sys, itertools
def crt(res, mods):
    x, M = 0, 1
    for r, m in zip(res, mods):
        inv = pow(M, -1, m)
        x = x + M * (((r - x) * inv) % m)
        M *= m
    return x % M

def out(label, n, B):
    print('%s | %d | %s' % (label, n, ' '.join(str(b % n) for b in B)))

# ---------- (1) the multiset of U22's referee with every crossing of P' against P at 5, 7, 17
def fam_u22():
    n = 1785
    C = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816]
    p1, p2 = 85, 49
    for pat in itertools.product([0, 1], repeat=3):
        q = crt([2] + [(p1 if a == 0 else p2) % m for a, m in zip(pat, (5, 7, 17))], [3, 5, 7, 17])
        q2 = crt([2] + [(p2 if a == 0 else p1) % m for a, m in zip(pat, (5, 7, 17))], [3, 5, 7, 17])
        out("U22's referee's multiset, P' crossed by pattern %s at (5,7,17)" % (pat,), n, C + [p1, p2, q, q2])

# ---------- (2) R16a's A_X (eighteen elements on Z_5005 with two signings without a least divisor), two doubled
# elements added, P two elements with opposite signs under such a signing, P' crossed at the two coprime divisors
def fam_x(rng, count):
    AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
    n = 15015
    made = 0
    tries = 0
    while made < count and tries < 1000:
        tries += 1
        kind = rng.choice(['sum6', 'sum6', 'equal'])
        a, b = rng.randrange(5005), rng.randrange(5005)
        if kind == 'sum6':
            e1, e2 = 55, 91
            i1 = rng.randrange(12); i2 = 12 + rng.randrange(6)
            p1, p2 = AX[i1], AX[i2]
            Cc = [x for k, x in enumerate(AX) if k not in (i1, i2)] + [a, a, b, b]
        else:
            e1, e2 = 65, 77
            i1 = rng.randrange(18)
            p1, p2 = AX[i1], a
            Cc = [x for k, x in enumerate(AX) if k != i1] + [a, b, b]
        if (p1 - p2) % e1 == 0 or (p1 - p2) % e2 == 0:
            continue
        # q = p1 mod e1, p2 mod e2 ; q' = p2 mod e1, p1 mod e2   (e1 * e2 = 5005)
        q = crt([p1 % e1, p2 % e2], [e1, e2])
        q2 = crt([p2 % e1, p1 % e2], [e1, e2])
        lift = lambda x, c: crt([c, x % 5005], [3, 5005])
        B = [lift(x, 0) for x in Cc] + [lift(p1, 1), lift(p2, 1), lift(q, 2), lift(q2, 2)]
        out("X%d: R16a's A_X with doubled elements, kind %s, P = (%d, %d), P' crossed at %d and %d" % (made, kind, p1, p2, e1, e2), n, B)
        made += 1

# ---------- (3) one full group (6,6,4,4,4) at 5 in each case, with structure at 7 and 11
CASES = ['alpha', 'beta', "beta'", 'gamma66', 'gamma44', 'delta=66', 'delta=64', 'delta=44', 'delta!=a', 'delta!=b', 'delta!=c']

def deal5(case, rng):
    lab = list(range(5)); rng.shuffle(lab)
    c1, c2, c3, c4, c5 = lab
    pl = {'alpha': (c3, c3, c3, c3), 'beta': (c1, c1, c1, c1), "beta'": (c1, c1, c3, c3), 'gamma66': (c1, c1, c2, c2),
          'gamma44': (c3, c3, c4, c4), 'delta=66': (c1, c2, c2, c1), 'delta=64': (c1, c3, c1, c3), 'delta=44': (c3, c4, c3, c4),
          'delta!=a': (c1, c2, c3, c3), 'delta!=b': (c1, c2, c1, c3), 'delta!=c': (c3, c3, c4, c5)}[case]
    left = {c1: 6, c2: 6, c3: 4, c4: 4, c5: 4}
    for c in pl:
        left[c] -= 1
    Cc = []
    for c, k in left.items():
        Cc += [c] * k
    rng.shuffle(Cc)
    return Cc + list(pl)

def pairs_like(cl, rng, mode):
    # P' against P at one prime: 'same' (q = p1, q' = p2), 'cross', 'free'
    if mode == 'same':
        cl[22], cl[23] = cl[20], cl[21]
    elif mode == 'cross':
        cl[22], cl[23] = cl[21], cl[20]
    return cl

def deal7(rng):
    kind = rng.choice(['A4444222', 'A4444222', 'B4444422', 'rand3', 'one'])
    if kind == 'one':
        return [0] * 24
    if kind == 'rand3':
        return [rng.choice([0, 1, 3]) for _ in range(24)]
    lab = list(range(7)); rng.shuffle(lab)
    if kind == 'A4444222':
        # A = C u P is (4,4,4,4,2,2,2); P inside a class of four or a class of two; P' like P
        sizes = [4, 4, 4, 4, 2, 2, 2]
        slot = rng.choice([0, 4])
        sizes[slot] -= 2
        Cc = []
        for c, k in zip(lab, sizes):
            Cc += [c] * k
        rng.shuffle(Cc)
        cl = Cc + [lab[slot]] * 2 + [0, 0]
        return pairs_like(cl, rng, rng.choice(['same', 'same', 'free']))
    # B is (4,4,4,4,4,2,2), P u P' one class of four or P, P' in two classes
    sizes = [4, 4, 4, 4, 4, 2, 2]
    if rng.random() < 0.5:
        sizes[0] -= 4; pl = [lab[0]] * 4
    else:
        sizes[0] -= 2; sizes[1] -= 2; pl = [lab[0], lab[0], lab[1], lab[1]]
    Cc = []
    for c, k in zip(lab, sizes):
        Cc += [c] * k
    rng.shuffle(Cc)
    return Cc + pl

def deal11(rng):
    kind = rng.choice(['one', 'one', 'A2^11', 'rand2'])
    if kind == 'one':
        return [0] * 24
    if kind == 'rand2':
        return [rng.choice([0, 1]) for _ in range(24)]
    lab = list(range(11)); rng.shuffle(lab)
    Cc = []
    for c in lab[:10]:
        Cc += [c] * 2
    rng.shuffle(Cc)
    return Cc + [lab[10]] * 4

def fam_list(rng, count, specs):
    for t in range(count):
        a3, j0, b5 = specs[t % len(specs)]
        case = CASES[t % len(CASES)]
        mods = [3 ** a3, 5 ** b5, 7, 11]
        n = mods[0] * mods[1] * 77
        base = 3 ** (j0 - 1)
        hi = 3 ** a3 // 3 ** j0
        pool = [rng.randrange(hi) for _ in range(rng.choice([1, 2, 3]))]
        r3 = [(base * (0 if k < 20 else (1 if k < 22 else 2)) + 3 ** j0 * rng.choice(pool)) % 3 ** a3 for k in range(24)]
        r5 = deal5(case, rng)
        if b5 == 2:
            mode = rng.choice(['flat', 'deep', 'rand'])
            if mode == 'flat':
                dig = [0] * 24
            elif mode == 'rand':
                dig = [rng.choice([0, 1]) for _ in range(24)]
            else:
                # the elements of each class modulo 5 get the digits 0,1,2,3,4,... in turn (classes of five as (1^5))
                seen = {}
                dig = []
                for k in range(22):
                    c = r5[k]
                    dig.append(seen.get(c, 0) % 5 if len([x for x in r5[:22] if x == c]) in (5, 6) else (seen.get(c, 0) // 2) % 5)
                    seen[c] = seen.get(c, 0) + 1
                dig += [0, 0]
            # P' gets the digits of P where the classes agree (so that the pairs can have the same residues modulo 25)
            if rng.random() < 0.8:
                for a, b in ((22, 20), (23, 21)) if r5[22] == r5[20] else ((22, 21), (23, 20)):
                    if r5[a] == r5[b]:
                        dig[a] = dig[b]
            r5 = [c + 5 * d for c, d in zip(r5, dig)]
        r7 = deal7(rng)
        r11 = deal11(rng)
        if rng.random() < 0.3:
            # pairs of unequal elements at 7 or 11: move one element of P and the like element of P'
            pass
        B = [crt([r3[k], r5[k], r7[k], r11[k]], mods) for k in range(24)]
        out('L%d case %s on Z_%d (3^%d j0=%d, 5^%d)' % (t, case, n, a3, j0, b5), n, B)

# ---------- (4) the record on Z_467775 with its classes modulo 5 dealt again, case by case; pairs equal or not
REC = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579,
       237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]

def fam_rec(rng, cases, unequal):
    n = 467775
    C = [x for x in REC if x % 3 == 0]
    P = [x for x in REC if x % 3 == 1]
    Pp = [x for x in REC if x % 3 == 2]
    assert len(C) == 20 and len(P) == 2 and len(Pp) == 2
    els = C + P + Pp
    for t, case in enumerate(cases):
        r5 = deal5(case, rng)
        B = []
        for k, x in enumerate(els):
            old2 = (x % 25) // 5
            B.append(crt([x % 243, r5[k] + 5 * old2, x % 7, x % 11], [243, 25, 7, 11]))
        lab = 'R%d record dealt again at 5, case %s' % (t, case)
        if unequal:
            # make the second element of each pair differ from the first modulo 25 only (same residue modulo 5)
            step = 5 * 243 * 7 * 11
            B[21] = (B[21] + step * rng.choice([1, 2, 3, 4])) % n
            B[23] = (B[23] + step * rng.choice([1, 2, 3, 4])) % n
            lab += ', pairs unequal modulo 25'
        out(lab, n, B)

def main():
    what = sys.argv[1]
    rng = random.Random(int(sys.argv[2]))
    if what == 'u22':
        fam_u22()
    elif what == 'x':
        fam_x(rng, int(sys.argv[3]))
    elif what == 'list':
        fam_list(rng, int(sys.argv[3]), [(1, 1, 1), (2, 1, 1), (2, 2, 1), (1, 1, 2), (1, 1, 1), (2, 1, 2)])
    elif what == 'rec':
        fam_rec(rng, ['alpha', 'beta', "beta'", 'gamma66', 'gamma44', 'delta=66', 'delta=64', 'delta=44', 'delta!=a', 'delta!=b', 'delta!=c'], sys.argv[3] == 'unequal')
    elif what == 'rec0':
        out('R record itself', 467775, REC)
main()
