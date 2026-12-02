"""Referee's builder of multisets of the row (20,2,2) that are one full group (6,6,4,4,4) at a level of 5.
Slots 0..19 = C, 20, 21 = P, 22, 23 = P'."""
import numpy as np
import refcount as rc

PLACE = {
    'alpha': [(2, 2, 2, 2)],
    'beta': [(0, 0, 0, 0)],
    "beta'": [(0, 0, 2, 2), (2, 2, 0, 0)],
    'gamma': [(0, 0, 1, 1), (2, 2, 3, 3)],
    'delta1': [(0, 1, 2, 2), (0, 2, 1, 1), (0, 2, 0, 0), (2, 3, 2, 2), (2, 3, 4, 4), (0, 1, 0, 2), (0, 2, 3, 4), (2, 3, 2, 4), (0, 0, 1, 2), (2, 2, 0, 3)],
    'delta2': [(0, 1, 0, 1), (0, 2, 0, 2), (2, 3, 2, 3), (0, 1, 1, 0)],
}
SIZES5 = [6, 6, 4, 4, 4]


def spread(rng, sizes, fixed):
    """class labels for the 24 slots: slots 20..23 get the labels fixed (a 4-tuple); C gets the rest of the sizes, shuffled"""
    rest = list(sizes)
    for f in fixed:
        rest[f] -= 1
    assert min(rest) >= 0, (sizes, fixed)
    lab = [k for k, s in enumerate(rest) for _ in range(s)]
    assert len(lab) == 20
    lab = [int(x) for x in rng.permutation(lab)]
    return lab + list(fixed)


def make(rng, place, k3=1, j0=1, a5=1, i5=1, mode7='rand', b7=1, mode11=None, mode25='rand', eqpair=True, pairsC=False):
    """returns C, P, P', n.  3-part: modulus 3^k3, split level j0.  5-part: modulus 5^a5, B one full group at level i5.
    mode7: rand | rec (P u P' one class of four of (4,4,4,4,4,2,2)) | rec2 (the pairs on two classes of four) |
           recsplit (both pairs over the same two classes of four) | li.   mode11: None | rand | rec.
    mode25 (when a5 > i5): rand | host | same."""
    fixed = PLACE[place][int(rng.integers(len(PLACE[place])))]
    perm5 = [int(x) for x in rng.permutation(5)]
    lab5 = spread(rng, SIZES5, fixed)
    # the 3-part
    q3 = 3 ** k3
    r3 = []
    low = int(rng.integers(3 ** (j0 - 1)))
    for s in range(24):
        d = 0 if s < 20 else (1 if s < 22 else 2)
        hi = int(rng.integers(3 ** (k3 - j0))) if k3 > j0 else 0
        r3.append(low + 3 ** (j0 - 1) * d + 3 ** j0 * hi)
    if pairsC and k3 > j0:
        for s in range(0, 20, 2):
            r3[s + 1] = r3[s]
    if eqpair:
        r3[21] = r3[20]; r3[23] = r3[22]
    # the 5-part
    q5 = 5 ** a5
    base = int(rng.integers(5 ** (i5 - 1)))
    r5 = [base + 5 ** (i5 - 1) * perm5[l] for l in lab5]
    if a5 > i5:
        step = 5 ** i5
        top = 5 ** (a5 - i5)
        for s in range(24):
            r5[s] += step * int(rng.integers(top))
        if mode25 in ('host', 'same'):
            # for each class: host: a class of six in delta2 (0,1,0,1): four of C on four digits, p and q on the fifth
            for cl in range(5):
                mem = [s for s in range(24) if lab5[s] == cl]
                if mode25 == 'host' and len(mem) == 6 and sum(1 for s in mem if s >= 20) == 2:
                    cs = [s for s in mem if s < 20]; ps = [s for s in mem if s >= 20]
                    digs = [int(x) for x in rng.permutation(5)]
                    for s, dg in zip(cs, digs[:4]):
                        r5[s] = r5[s] % step + step * dg
                    for s in ps:
                        r5[s] = r5[s] % step + step * digs[4]
                else:
                    dg = int(rng.integers(top))
                    for s in mem:
                        r5[s] = r5[s] % step + step * dg
    # the 7-part
    q7 = 7 ** b7
    perm7 = [int(x) for x in rng.permutation(7)]
    if mode7 == 'rand':
        r7 = [int(rng.integers(q7)) for _ in range(24)]
    else:
        if mode7 == 'rec':
            lab7 = spread(rng, [4, 4, 4, 4, 4, 2, 2], (0, 0, 0, 0))
        elif mode7 == 'rec2':
            lab7 = spread(rng, [4, 4, 4, 4, 4, 2, 2], (0, 0, 1, 1))
        elif mode7 == 'recsplit':
            lab7 = spread(rng, [4, 4, 4, 4, 4, 2, 2], (0, 1, 0, 1))
        elif mode7 == 'rec62':
            lab7 = spread(rng, [6, 4, 4, 4, 2, 2, 2], (0, 0, 0, 0))
        elif mode7 == 'li':
            # A = C u P: the two classes of five of A modulo 5 are the residues 0..4 modulo 7, each class of four 5, 6, r, r
            lab7 = [None] * 24
            for cl in range(5):
                memA = [s for s in range(22) if lab5[s] == cl]
                if len(memA) == 5:
                    for s, v in zip(memA, rng.permutation(5)):
                        lab7[s] = int(v)
                elif len(memA) == 4:
                    r = int(rng.integers(7))
                    for s, v in zip(memA, rng.permutation([5, 6, r, r])):
                        lab7[s] = int(v)
                else:
                    for s in memA:
                        lab7[s] = int(rng.integers(7))
            lab7[22] = lab7[20]; lab7[23] = lab7[21]
            perm7 = list(range(7))
        r7 = [perm7[l] for l in lab7]
        if b7 > 1:
            r7 = [x + 7 * int(rng.integers(7 ** (b7 - 1))) for x in r7]
    if eqpair and mode7 != 'recsplit' and mode7 != 'li':
        r7[21] = r7[20]; r7[23] = r7[22]
    mods = [q3, q5, q7]
    res = [r3, r5, r7]
    if mode11:
        if mode11 == 'rand':
            r11 = [int(rng.integers(11)) for _ in range(24)]
        else:
            perm11 = [int(x) for x in rng.permutation(11)]
            r11 = [perm11[l] for l in spread(rng, [4] + [2] * 10, (0, 0, 0, 0))]
        mods.append(11); res.append(r11)
    n = 1
    for m in mods:
        n *= m
    B = [rc.crt([r[s] for r in res], mods) for s in range(24)]
    return B[:20], B[20:22], B[22:], n
