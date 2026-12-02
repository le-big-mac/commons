# Referee's test of Lemma S1266 (b) and of x_A, n_A of (c): |N'| of multisets of eighteen elements, exactly,
# by rblib (every divisor e > 1 of the modulus, which is prime to 3; all 2^18 signings).
import sys, random, time
import numpy as np
from rblib import *
LIST5 = {(4,4,4,4,2): (544, 32), (6,4,4,2,2): (512, 32), (6,6,2,2,2): (482, 32), (8,4,2,2,2): (480, 32), (10,2,2,2,2): (484, 64)}
def large_level(A, pmax=6):
    # the level i at which A is one full group with one of the five lists, else None
    for i in range(1, pmax):
        cl = {}
        for a in A: cl[a % 5**i] = cl.get(a % 5**i, 0) + 1
        if len(cl) == 1: continue
        l = tuple(sorted(cl.values(), reverse=True))
        return (i, l) if (len(cl) == 5 and l in LIST5) else None
    return None
def nprime(A, n, want_pure=None):
    h = len(A) // 2
    sA = sums(h)[:, None] + sums(len(A) - h)[None, :]
    notF0 = sA != 0
    U = np.zeros_like(notF0)
    pure = None
    for e in divisors(n):
        if e == 1 or e % 3 == 0: continue
        M = bad_at(A, e) & notF0
        U |= M
        if want_pure is not None and e == 5**want_pure: pure = M
    return U, pure
def rand_comp(r, k, rng, even=False):
    # random sizes of r elements over k classes
    if even:
        c = [0] * k
        for _ in range(r // 2): c[rng.randrange(k)] += 2
        if r % 2: c[rng.randrange(k)] += 1
        return c
    c = [0] * k
    for _ in range(r): c[rng.randrange(k)] += 1
    return c
MENU5 = [  # (level-1 sizes, then for each class its level-2 sizes or None = one subclass)
    ([16, 2], [[4,4,4,2,2], None]), ([13, 5], [[9,1,1,1,1], [1,1,1,1,1]]), ([16, 2], [[6,4,2,2,2], None]),
    ([16, 2], [[8,2,2,2,2], None]), ([13, 5], [[3,3,3,3,1], [1,1,1,1,1]]), ([10, 8], [[2,2,2,2,2], [4,1,1,1,1]]),
    ([10, 8], [[2,2,2,2,2], None]), ([10, 8], [[1,1,1,1,1,1,1,1,1,1], None]), ([10, 4, 4], [[2,2,2,2,2], None, None]),
    ([10, 4, 2, 2], [[2,2,2,2,2], None, None, None]), ([10, 6, 2], [[2,2,2,2,2], None, None]),
    ([10, 6, 2], [[6,1,1,1,1], None, None]), ([5, 5, 8], [[1,1,1,1,1], [1,1,1,1,1], None]),
    ([5, 5, 4, 4], [[1,1,1,1,1], [1,1,1,1,1], None, None]), ([5, 5, 5, 3], [[1,1,1,1,1], [1,1,1,1,1], [1,1,1,1,1], None]),
    ([9, 9], [[5,1,1,1,1], [5,1,1,1,1]]), ([9, 9], [[3,3,1,1,1], [3,3,1,1,1]]), ([14, 4], [[6,2,2,2,2], None]),
    ([14, 4], [[4,4,2,2,2], None]), ([12, 6], [[4,2,2,2,2], None]), ([12, 6], [[4,2,2,2,2], [2,1,1,1,1]]),
    ([15, 3], [[3,3,3,3,3], None]), ([15, 3], [[7,5,1,1,1], None]), ([17, 1], [[5,3,3,3,3], None]),
    ([17, 1], [[5,5,3,3,1], None]), ([11, 7], [[7,1,1,1,1], [3,1,1,1,1]]), ([18], [[10, 8]]), ([18], [[6,6,6]]),
    ([8, 4, 4, 2], [None, None, None, None]), ([6, 6, 6], [None, None, None]), ([10, 8], [[5, 5], [4, 4]]),
    ([12, 2, 2, 2], [[4,2,2,2,2], None, None, None]), ([10, 2, 2, 4], [[1,1,1,1,1,5], None, None, None]),
]
MENU7 = [[4,4,2,2,2,2,2], [6,2,2,2,2,2,2], [9,4,1,1,1,1,1], [11,2,1,1,1,1,1], [7,6,1,1,1,1,1], [12,1,1,1,1,1,1],
         [3,3,3,3,3,1,1,1], [9,1,1,1,1,1,1,3], [5,5,1,1,1,1,1,3], [18], [9, 9], [4,4,4,2,2,2], [5,3,3,3,1,1,1,1], [10,2,1,1,1,1,1,1]]
MENU11 = [[4,2,2,2,2,2,2,2], [8,1,1,1,1,1,1,1,1,1,1], [2,2,2,2,2,2,2,2,2], [18], [7,1,1,1,1,1,1,1,1,1,1,1], [6,2,1,1,1,1,1,1,1,1,1,1]]
MENU13 = [[6,1,1,1,1,1,1,1,1,1,1,1,1], [18], [5,1,1,1,1,1,1,1,1,1,1,1,1,1], [4,2,1,1,1,1,1,1,1,1,1,1,1,1]]
def digits(sizes, q, rng, order):
    # one digit modulo q per element, classes of the given sizes (more than q classes: the rest shares digits)
    d = []
    vals = list(range(q)); rng.shuffle(vals)
    for t, s in enumerate(sizes): d += [vals[t % q]] * s
    return [d[i] for i in order]
def build(rng, pp):   # pp: dict prime -> exponent of the modulus
    kind = rng.random()
    idx = list(range(18))
    # 5: two digits
    if kind < 0.6:
        l1, l2 = rng.choice(MENU5)
    elif kind < 0.8:
        k = rng.choice([1, 2, 2, 3, 3, 4, 5]); l1 = [x for x in rand_comp(18, k, rng, even=rng.random() < 0.6) if x]
        l2 = []
        for s in l1:
            r = rng.random()
            l2.append(None if r < 0.4 else [x for x in rand_comp(s, 5, rng, even=rng.random() < 0.5) if x])
    else:
        l1 = [x for x in rand_comp(18, 5, rng, even=rng.random() < 0.7) if x]; l2 = [None] * len(l1)
    d1 = []; d2 = []
    v1 = list(range(5)); rng.shuffle(v1)
    for t, s in enumerate(l1):
        d1 += [v1[t]] * s
        sub = l2[t] if l2[t] is not None else [s]
        v2 = list(range(5)); rng.shuffle(v2)
        for u, ss in enumerate(sub): d2 += [v2[u % 5]] * ss
    r5 = [a + 5 * b for a, b in zip(d1, d2)]
    spec = False
    if pp[5] >= 2 and rng.random() < 0.15:
        # the large list (10,2,2,2,2) with a second (third) level inside the class of ten: the sets T, T' of T18
        spec = True
        w = rng.choice(['2^5', '6,1^4', '1^5+1^5'] if pp[5] >= 3 else ['2^5', '6,1^4'])
        d1 = [0] * 10 + [1, 1, 2, 2, 3, 3, 4, 4]
        if w == '2^5': d2 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * 8; d3 = [0] * 18
        elif w == '6,1^4': d2 = [0] * 6 + [1, 2, 3, 4] + [0] * 8; d3 = [0] * 18
        else: d2 = [0] * 5 + [1] * 5 + [0] * 8; d3 = [0, 1, 2, 3, 4] * 2 + [0] * 8
        r5 = [a + 5 * b + 25 * c for a, b, c in zip(d1, d2, d3)]
    if pp.get(5, 0) >= 3 and not spec:   # a third digit: mostly whole, sometimes a random split
        r5 = [x + 25 * (rng.randrange(5) if rng.random() < 0.15 else 0) for x in r5]
    mods = [5 ** pp[5]]; res = [[x % 5 ** pp[5] for x in r5]]
    for q, menu in ((7, MENU7), (11, MENU11), (13, MENU13)):
        if q not in pp: continue
        if rng.random() < 0.75: sizes = rng.choice(menu)
        else: sizes = [x for x in rand_comp(18, q, rng, even=rng.random() < 0.5) if x]
        r = rng.random()
        if r < 0.4: order = idx[:]                       # aligned with the order of the 5-structure
        elif r < 0.7:                                    # pairs of neighbours kept together
            pr = [idx[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pr); flat = [x for p in pr for x in p]
            order = [0] * 18
            for pos, el in enumerate(flat): order[el] = pos
        else:
            order = idx[:]; rng.shuffle(order)
        dq = digits(sizes, q, rng, order)
        if pp[q] == 2: dq = [x + q * (rng.randrange(q) if rng.random() < 0.2 else 0) for x in dq]
        mods.append(q ** pp[q]); res.append(dq)
    return [crt([res[t][i] for t in range(len(mods))], mods) for i in range(18)]
def main():
    n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
    pp = dict(factor(n)); assert n % 3 and 5 in pp
    rng = random.Random(seed); t0 = time.time()
    cnt = dict(large=0, notlarge=0); best = (-1, None); hist = {}; maxout = 0; bylist = {}
    while time.time() - t0 < secs:
        A = build(rng, pp)
        ll = large_level(A, pp[5] + 1)
        U, pure = nprime(A, n, want_pure=ll[0] if ll else None)
        v = int(U.sum())
        if ll:
            cnt['large'] += 1
            nA, xA = LIST5[ll[1]]
            out = int((U & ~pure).sum())
            assert v <= nA, ("n_A", A, v, ll)
            assert out <= xA, ("x_A", A, out, ll)
            maxout = max(maxout, out)
            b = bylist.setdefault(ll[1], [0, 0, 0]); b[0] += 1; b[1] = max(b[1], v); b[2] = max(b[2], out)
        else:
            cnt['notlarge'] += 1
            assert v <= 456, ("456", A, v)
            hist[v] = hist.get(v, 0) + 1
            if v > best[0]: best = (v, sorted(A))
    print("eighteen elements on Z_%d, seed %d: %d multisets: %d large (n_A <= number of the list, at most x_A outside Pure_i: ASSERTED), %d not large (|N'| <= 456: ASSERTED)" % (n, seed, cnt['large'] + cnt['notlarge'], cnt['large'], cnt['notlarge']))
    print("   largest |N'| of a multiset that is not large: %d at %s" % best)
    print("   largest values among those not large (value: how often):", ", ".join("%d: %d" % (v, hist[v]) for v in sorted(hist, reverse=True)[:10]))
    print("   large, by list: multisets, largest |N'|, most signings of N' outside Pure_i:", {k: tuple(v) for k, v in bylist.items()})
    print("   %.0f s" % (time.time() - t0))
if __name__ == "__main__": main()
