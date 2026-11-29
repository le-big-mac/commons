src = open('test_l3.py').read()
planted = r'''
def lift(L, t, m, y):        # a residue modulo L that is t mod 3 and y mod m (3 does not divide m), at random above
    return crt(L, [(3, t), (m, y)])
def gen_planted():
    """decorations built so that the divisors 21, 75 (several cells) and 105 have a positive share"""
    kind = rnd.randrange(5)
    if kind == 0:            # Proposition O for q = 7 on Z_21, Z_63, Z_105, Z_147: 14 elements
        L = rnd.choice([21, 21, 63, 105, 147]); q = 7; A = rnd.randrange(1, 7)
        D = [lift(L, 1, 7, A)] * 2 + [lift(L, 2, 7, A)] * 2
        for Bc in range(1, 7):
            if Bc != A: D += [lift(L, 0, 7, Bc)] * 2
    elif kind == 1:          # d = 75, three cells: two full cells of single elements, two of them in the class 1 mod 3
        L = rnd.choice([75, 75, 225, 525]); u1, u2 = rnd.sample(range(1, 5), 2); ys = rnd.sample(range(5), 2); D = []
        for u in (u1, u2):
            for t in range(5):
                y = u + 5 * t
                if u == u1 and t in ys: D += [lift(L, 1, 25, y), lift(L, 2, 25, y)]
                else: D.append(lift(L, 0, 25, y))
    elif kind == 2:          # the overlay inside the zero cell of 75, and a pair of the class 2 in a cell of its own
        L = rnd.choice([75, 75, 225]); A = rnd.randrange(1, 5)
        D = [lift(L, 1, 25, 5 * A)] * 2 + [lift(L, 2, 25, 5 * A)] * 2 + [lift(L, 2, 25, rnd.randrange(1, 5) + 5 * rnd.randrange(5))] * 2
        for Bc in range(1, 5):
            if Bc != A: D += [lift(L, 0, 25, 5 * Bc)] * 2
    elif kind == 3:          # d = 105: the ten single elements on the two axes of Z_35, two of them in the class 1 mod 3
        L = rnd.choice([105, 105, 315]); axes = [7 * x for x in range(1, 5)] + [5 * y for y in range(1, 7)]; ys = rnd.sample(axes, 2); D = []
        for y in axes:
            if y in ys: D += [lift(L, 1, 35, y), lift(L, 2, 35, y)]
            else: D.append(lift(L, 0, 35, y))
    else:                    # the overlay for q = 5 with chains: Z_45, Z_75, Z_225, pairs or fours in the class 0
        L = rnd.choice([15, 45, 75, 225, 105]); A = rnd.randrange(1, 5); n1 = rnd.choice([2, 2, 4]); n2 = rnd.choice([2, 2, 4])
        D = [lift(L, 1, 5, A)] * n1 + [lift(L, 2, 5, A)] * n2
        for Bc in range(1, 5):
            if Bc != A: D += [lift(L, 0, 5, Bc)] * 2
    # perturbations: none, move one element of the class 0, add elements = 0 (mod 3)
    c0 = [i for i, b in enumerate(D) if b % 3 == 0]
    k = rnd.randrange(4)
    if k == 1 and c0: D[rnd.choice(c0)] = crt(L, [(3, 0)])
    if k == 2 and len(D) < 14: D.append(rnd.choice([0, crt(L, [(3, 0)])]))
    if k == 3 and len(D) < 13: x = crt(L, [(3, 0)]); D += [x, x]
    return L, D
'''
src = src.replace("stat = dict(decs=0", planted + "PLANTED = len(sys.argv) > 3 and sys.argv[3] == 'planted'\nstat = dict(decs=0", 1)
src = src.replace("    L, D = gen(); r = len(D)\n    if r > 13: continue", "    L, D = gen_planted() if PLANTED else gen(); r = len(D)\n    if r > 14: continue", 1)
src = src.replace("usage: test_l3.py seed count", "usage: test_l3.py seed count [planted]", 1)
open('test_l3.py', 'w').write(src)
