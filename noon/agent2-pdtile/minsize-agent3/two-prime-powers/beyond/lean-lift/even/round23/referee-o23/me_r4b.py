# Second look, the main referee: Proposition R4 (b) of O23 as revised on exact counts (counter cb_lib.Count).
# D: twenty-two elements on Z_25, Z_125, Z_175 (two or three levels of 5). i := the lowest live level of 5 with a signing outside
# sum 0 bad at 5^i. T(D,i) := signings outside sum 0 whose restriction to each class c modulo 5^i is bad at some power of 5
# (1 included) as a signing of c.  ASSERT: if T(D,i) is not empty, every class modulo 5^i has even size, and |T(D,i)| <= 544.
import sys, random, time
from collections import defaultdict
import numpy as np
from cb_lib import Count, cnt, level_groups, is_live

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rnd = random.Random(seed)
t0 = time.time()
LISTS_ODD = [(8, 5, 5, 2, 2), (11, 5, 2, 2, 2), (9, 7, 2, 2, 2), (5, 5, 4, 4, 4), (7, 5, 4, 4, 2), (9, 5, 4, 2, 2), (7, 7, 4, 2, 2),
             (6, 5, 5, 4, 2), (7, 5, 6, 2, 2), (5, 5, 5, 5, 2)]
LISTS_EVEN = [(14, 2, 2, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (10, 4, 4, 2, 2), (8, 6, 4, 2, 2), (6, 4, 4, 4, 4), (8, 8, 2, 2, 2)]
nm = 0; nT_pos = 0; nlow = 0; mxT = 0; mxwho = None; bylist = defaultdict(int); Tlists = defaultdict(int)
while time.time() - t0 < secs:
    n = rnd.choice([25, 125, 175])
    k5 = 2 if n in (25, 175) else 3
    kind = rnd.choice(['odd', 'odd', 'even', 'rand'])
    if kind == 'rand':
        parts = None
        res5 = [rnd.randrange(5) for _ in range(22)]
    else:
        parts = rnd.choice(LISTS_ODD if kind == 'odd' else LISTS_EVEN)
        res5 = []
        perm = rnd.sample(range(5), 5)
        for r, s in zip(perm, parts):
            res5 += [r] * s
    D = []
    for r in res5:
        # second (and third) digit of 5: few values, so that the class is bad at 25 in many ways
        pool = rnd.choice([[0], [0, 1], [0, 1, 2, 3, 4], [0, 0, 0, 1, 2, 3, 4], [rnd.randrange(5)]])
        x = r + 5 * rnd.choice(pool)
        if k5 == 3:
            x += 25 * rnd.choice([0, 0, rnd.randrange(5)])
        if n == 175:
            # CRT with a residue modulo 7 from a small pool
            r7 = rnd.choice([0, 0, 1, 2])
            x = next(y for y in range(x, 175, 25) if y % 7 == r7)
        D.append(x)
    # digits per class: force full splitting chances: redraw second digits class by class into equal-size subclasses at times
    C = Count(D, n)
    F0 = C.bad_items(C.all_items, 1)
    outs = {}
    live = [k for k in range(1, k5 + 1) if is_live(C.B, 5, k)]
    for k in range(1, k5 + 1):
        outs[k] = C.bad(5 ** k) & ~F0
    lows = [k for k in live if outs[k].any()]
    nm += 1
    if not lows:
        continue
    nlow += 1
    i = lows[0]
    classes = defaultdict(list)
    for j, b in enumerate(C.B):
        classes[b % 5 ** i].append(j)
    T = ~F0
    for c in classes.values():
        items = tuple((j, 1) for j in c)
        Pc = C.zeros.copy()
        for k in range(0, k5 + 1):
            Pc |= C.bad_items(items, 5 ** k)
        T = T & Pc
    sz = tuple(sorted((len(c) for c in classes.values()), reverse=True))
    bylist[sz] += 1
    nT = cnt(T)
    higher = C.zeros.copy()
    for k in range(i + 1, k5 + 1):
        higher |= outs[k]
    assert not (higher & ~T).any(), ('higher levels outside T', n, D)
    if nT:
        nT_pos += 1; Tlists[sz] += 1
        assert all(s % 2 == 0 for s in sz), ('T(D,i) not empty with a class of odd size', n, D, sz, nT)
        assert nT <= 544, ('T above 544', n, D, sz, nT)
        if nT > mxT:
            mxT = nT; mxwho = (n, D, sz)
odd_lists = sum(v for s, v in bylist.items() if any(x % 2 for x in s))
print('R4 (b), seed %d, %.0f s: multisets D %d; with a lowest live level i of 5 that has a signing outside sum 0: %d; of these with a class of odd '
      'size modulo 5^i: %d; with T(D,i) not empty: %d, by classes %s; largest |T(D,i)| %d at %s. ASSERTED: signings outside sum 0 at higher '
      'levels lie in T(D,i); T(D,i) not empty => every class modulo 5^i has even size and |T(D,i)| <= 544. No assertion failed.' % (
          seed, time.time() - t0, nm, nlow, odd_lists, nT_pos, dict(Tlists), mxT, mxwho), flush=True)
