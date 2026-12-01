"""Referee: targeted multisets of sixteen elements for Lemma B22 (2): the structures of T16's Lemma N16 (a) at level 2 of 5
(one full group with R elements outside; two full groups), with and without a structure of 7, and the structures with a
large N' and N_5 empty ((10,1^6) at 7 with (7,1,1,1,1) at 5 and the like).  All assertions are those of w16.check.
usage: w16b.py seed seconds"""
import sys, time, random
import w16

ONE = [((4, 4, 4, 2, 2), 0), ((6, 4, 2, 2, 2), 0), ((8, 2, 2, 2, 2), 0), ((4, 4, 2, 2, 2), 2), ((6, 2, 2, 2, 2), 2), ((4, 2, 2, 2, 2), 4), ((2, 2, 2, 2, 2), 6)]
TWO = [((7, 1, 1, 1, 1), (1,) * 5, 0), ((5, 3, 1, 1, 1), (1,) * 5, 0), ((5, 1, 1, 1, 1), (3, 1, 1, 1, 1), 0), ((3, 3, 3, 1, 1), (1,) * 5, 0),
       ((3, 3, 1, 1, 1), (3, 1, 1, 1, 1), 0), ((5, 1, 1, 1, 1), (1,) * 5, 2), ((1,) * 5, (1,) * 5, 6), ((3, 3, 1, 1, 1), (1,) * 5, 2),
       ((3, 1, 1, 1, 1), (3, 1, 1, 1, 1), 2), ((3, 1, 1, 1, 1), (1,) * 5, 4)]


def res7(rnd, k, same_blocks=None):
    """residues modulo 7 for k elements"""
    r = rnd.random()
    if r < 0.35:
        return [rnd.randrange(7)] * k
    if r < 0.7 and k == 16:
        lab = rnd.sample(range(7), 7)
        sizes = rnd.choice([[4, 2, 2, 2, 2, 2, 2], [10, 1, 1, 1, 1, 1, 1], [3, 3, 2, 2, 2, 2, 2], [8, 3, 1, 1, 1, 1, 1], [6, 5, 1, 1, 1, 1, 1]])
        out = [lab[t] for t, s in enumerate(sizes) for _ in range(s)]
        if rnd.random() < 0.5:
            rnd.shuffle(out)
        return out
    return [rnd.randrange(7) for _ in range(k)]


def struct25(rnd):
    els = []   # residues modulo 25
    if rnd.random() < 0.5:
        sizes, R = rnd.choice(ONE)
        c = rnd.randrange(5)
        for k, s in enumerate(rnd.sample(sizes, 5)):
            els += [c + 5 * k] * s
        others = [x for x in range(5) if x != c]
        o = rnd.choice(others)
        for _ in range(R):
            els.append((o if rnd.random() < 0.7 else rnd.choice(others)) + 5 * rnd.choice((0, 0, rnd.randrange(5))))
    else:
        s1, s2, R = rnd.choice(TWO)
        c1, c2, c3 = rnd.sample(range(5), 3)
        for k, s in enumerate(rnd.sample(s1, 5)):
            els += [c1 + 5 * k] * s
        for k, s in enumerate(rnd.sample(s2, 5)):
            els += [c2 + 5 * k] * s
        for _ in range(R):
            els.append(c3 + 5 * rnd.choice((0, 0, rnd.randrange(5))))
    assert len(els) == 16
    if rnd.random() < 0.5:
        return els, 25
    r7 = res7(rnd, 16)
    return [w16.crt_list([a, b], (25, 7)) for a, b in zip(els, r7)], 175


def n7x(rnd):
    """(10,1^6) and the like at 7; the class T of ten with one single element b_0 a structure of 5 with odd sums"""
    sz7 = rnd.choice([[10, 1, 1, 1, 1, 1, 1], [10, 1, 1, 1, 1, 1, 1], [8, 3, 1, 1, 1, 1, 1], [6, 5, 1, 1, 1, 1, 1], [7, 4, 1, 1, 1, 1, 1], [8, 2, 2, 1, 1, 1, 1], [9, 2, 1, 1, 1, 1, 1]])
    r7 = [t for t, s in enumerate(sz7) for _ in range(s)]
    T = sz7[0]
    lists = {10: [[6, 1, 1, 1, 1], [7, 1, 1, 1, 0], [4, 3, 1, 1, 1], [5, 3, 1, 1, 0], [3, 3, 2, 1, 1], [2, 3, 3, 1, 1], [5, 2, 1, 1, 1], [3, 3, 3, 1, 0]],
             8: [[4, 1, 1, 1, 1], [5, 1, 1, 1, 0], [2, 3, 1, 1, 1], [3, 3, 1, 1, 0]], 6: [[2, 1, 1, 1, 1], [3, 1, 1, 1, 0]],
             7: [[3, 1, 1, 1, 1], [4, 1, 1, 1, 0], [2, 2, 1, 1, 1]], 9: [[5, 1, 1, 1, 1], [3, 3, 1, 1, 1], [6, 1, 1, 1, 0]]}
    lst = rnd.choice(lists[T])
    r5 = [k for k, s in enumerate(lst) for _ in range(s)]
    c0 = rnd.choice((0, 4)) if lst[-1] == 0 else 0
    rest = 16 - T
    if rnd.random() < 0.7:
        r5 += [c0] * rest
    else:
        r5 += [rnd.choice((c0, c0, rnd.randrange(5))) for _ in range(rest)]
    A = [w16.crt_list([a, b], (5, 7)) for a, b in zip(r5, r7)]
    n = 35
    if rnd.random() < 0.3:
        r11 = [rnd.randrange(11)] * 16 if rnd.random() < 0.5 else [rnd.randrange(11) for _ in range(16)]
        A = [w16.crt_list([a, b], (35, 11)) for a, b in zip(A, r11)]
        n = 385
    return A, n


if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rnd = random.Random(seed)
    st = {}
    t0 = time.time()
    cnts = {'struct25': 0, 'n7x': 0}
    while time.time() - t0 < secs:
        if rnd.random() < 0.6:
            A, n = struct25(rnd); cnts['struct25'] += 1
        else:
            A, n = n7x(rnd); cnts['n7x'] += 1
        w16.check(A, n, st)
    print('targeted multisets of sixteen elements checked:', cnts, 'in', round(time.time() - t0), 's; no assertion failed')
    for k in sorted(st, key=str):
        print('  ', k, ':', st[k])
