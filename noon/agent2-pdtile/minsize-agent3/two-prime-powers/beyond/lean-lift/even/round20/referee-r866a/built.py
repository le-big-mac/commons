# built.py -- built classes that carry bad signings outside "sum 0" at the split level through a full group of 5 or 7,
# and the shapes with two levels; for the tests of Lemma L6 and Lemma L8.
import numpy as np
import gen


def built(rng, k=None, q=None, shape=None):
    """returns (K, n, m, name)"""
    if k is None:
        k = int(rng.integers(2, 6))
    P = 3 ** k
    if shape is None:
        shape = int(rng.integers(7))
    qfix = q
    j = int(rng.integers(1, k + 1))
    if shape in (3, 5, 6) and j == k:
        j = k - 1
    c = int(rng.integers(3 ** (j - 1)))
    digs = [int(x) for x in rng.permutation(3)]
    p5 = [int(x) for x in rng.permutation(5)]
    p7 = [int(x) for x in rng.permutation(7)]

    def cls(m, dg, forced=None):
        return [c + dg * 3 ** (j - 1) + x for x in gen.tree(m, j, k, rng, forced)]

    def coset3(dg, b):
        x0 = c + dg * 3 ** (j - 1) + 3 ** j * int(rng.integers(3 ** (b - 1 - j)))
        return [x0 + 3 ** (b - 1) * t + 3 ** b * int(rng.integers(3 ** (k - b))) for t in range(3)]

    def pair(dg, b):
        x0 = c + dg * 3 ** (j - 1) + 3 ** j * int(rng.integers(3 ** (b - j)))
        return [x0 + 3 ** b * int(rng.integers(3 ** (k - b))) for _ in range(2)]

    use7 = False
    if shape == 0:      # six, (4,1,1): the four and one single element are a full group of 5
        T3 = cls(4, digs[0]) + cls(1, digs[1]) + cls(1, digs[2])
        R = p5[:4] + [p5[4]] * 2
        name = 'six (4,1,1) full group of 5'
    elif shape == 1:    # eight, (6,1,1) with the structure (3,1,1,1,1) of 5 on the six and one single element
        T3 = cls(6, digs[0]) + cls(1, digs[1]) + cls(1, digs[2])
        six = [p5[0]] * 3 + p5[1:4]
        six = [six[int(i)] for i in rng.permutation(6)]
        R = six + [p5[4]] * 2
        name = 'eight (6,1,1) structure (3,1,1,1,1) of 5'
    elif shape == 2:    # eight, (4,3,1)
        T3 = cls(4, digs[0]) + cls(3, digs[1]) + cls(1, digs[2])
        u = p5[4]
        rr = int(rng.integers(5))
        R = p5[:4] + ([u, u, u] if rng.random() < 0.5 else [u, rr, rr]) + [u]
        name = 'eight (4,3,1) full group of 5'
    elif shape == 3:    # eight, (3,3,2): full group of 5 on each three with the pair; the threes cosets at one level b > j
        b = int(rng.integers(j + 1, k + 1))
        b2 = b if rng.random() < 0.8 else int(rng.integers(j + 1, k + 1))
        T3 = coset3(digs[0], b) + coset3(digs[1], b2) + pair(digs[2], b if rng.random() < 0.8 else j)
        t2 = [p5[int(i)] for i in rng.permutation(3)]
        R = p5[:3] + t2 + p5[3:5]
        if rng.random() < 0.3:
            R = [p5[0]] * 8
        name = 'eight (3,3,2) two levels'
    elif shape == 4:    # eight, (6,1,1) with seven different residues modulo 7
        T3 = cls(6, digs[0]) + cls(1, digs[1]) + cls(1, digs[2])
        R = p7[:6] + [p7[6]] * 2
        use7 = True
        name = 'eight (6,1,1) full group of 7'
    elif shape == 5:    # eight, (5,3): the three a coset at level b; the five with a split (3,1,1) or (2,2,1) or random at level b
        b = int(rng.integers(j + 1, k + 1))
        x0 = c + digs[0] * 3 ** (j - 1) + 3 ** j * int(rng.integers(3 ** (b - 1 - j)))
        f = [(3, 1, 1), (2, 2, 1), None][int(rng.integers(3))]
        five = [x0 + x for x in gen.tree(5, b - 1, k, rng, f)]
        T3 = five + coset3(digs[1], b)
        R = [p5[0]] * 8 if rng.random() < 0.6 else [p5[int(rng.integers(2))] for _ in range(8)]
        name = 'eight (5,3)'
    else:               # eight, (6,2): the six with (3,3) cosets or (2,2,2) or (4,1,1) at a level b > j, the pair equal modulo 3^b'
        b = int(rng.integers(j + 1, k + 1))
        x0 = c + digs[0] * 3 ** (j - 1) + 3 ** j * int(rng.integers(3 ** (b - 1 - j)))
        f = [(3, 3), (2, 2, 2), (4, 1, 1)][int(rng.integers(3))]
        six = [x0 + x for x in gen.tree(6, b - 1, k, rng, f)]
        T3 = six + pair(digs[1], int(rng.integers(j, k + 1)))
        if f == (4, 1, 1):
            R = p5[:4] + [p5[4]] * 2 + [int(rng.integers(5)) for _ in range(2)]
        else:
            R = [p5[0]] * 8 if rng.random() < 0.6 else [p5[int(rng.integers(2))] for _ in range(8)]
        name = 'eight (6,2)'
    m = len(T3)
    if use7:
        q = (7 if rng.random() < 0.6 else 35) if qfix is None else qfix
        assert q % 7 == 0
        R2 = [int(rng.integers(5)) for _ in range(m)] if rng.random() < 0.5 else [0] * m
        if q == 35:
            R = [gen.crt(r, s, 7, 5) for r, s in zip(R, R2)]
    else:
        q = (5 if rng.random() < 0.6 else 35) if qfix is None else qfix
        assert q % 5 == 0
        R2 = [int(rng.integers(7)) for _ in range(m)] if rng.random() < 0.5 else [0] * m
        if q == 35:
            R = [gen.crt(r, s, 5, 7) for r, s in zip(R, R2)]
    K = [gen.crt(t % P, r, P, q) for t, r in zip(T3, R)]
    return K, P * q, m, name
