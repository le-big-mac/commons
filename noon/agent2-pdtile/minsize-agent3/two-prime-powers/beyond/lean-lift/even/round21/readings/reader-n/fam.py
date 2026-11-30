"""Reader, second look: one multiset of each of the families (a), (b), (c) of T21's Proposition T2, built on Z_4849845:
exact bad set, its least overlap with a twist (own transform), and so its best lift, against the three bounds told."""
import random
import numpy as np
from exactn import count
from words21 import layout, bigs_of, build, conditions, N, M
def fwht(a):
    a = a.astype(np.int64).copy(); h = 1
    while h < a.size:
        v = a.reshape(-1, 2 * h); x = v[:, :h].copy(); y = v[:, h:].copy(); v[:, :h] = x + y; v[:, h:] = x - y; h *= 2
    return a
rng = random.Random(41)
def look(name, B, n, bound):
    c, s, j, h = conditions(B, n)
    cnt, first, bad = count(B, n)
    F = fwht(bad); A = fwht(F * F) // N; m = int(A[1:N - 1].min())
    print('%s: count %d modulo %d; (i) to (vi): %s; j = %s; least overlap of the exact bad set with a twist %d; best lift %d; bound told %d: %s'
          % (name, cnt, n, all(c[k] for k in ('i', 'ii', 'iii', 'iv', 'v', 'vi')), j, m, 2 * cnt - m, bound, 'within' if 2 * cnt - m <= bound else 'ABOVE'), flush=True)
for (a, b) in ((3, 3), (4, 2)):
    L = layout(rng, a, b, j=0, h=1); B, n = build(rng, bigs_of(L)); look('family (b), type (%d, %d)' % (a, b), B, n, 496904)
    L = layout(rng, a, b); bg = bigs_of(L)
    def seventeen(rg):
        six = rg.sample(range(M), 6); cls = list(range(17)); rg.shuffle(cls); rr = [None] * M
        for t in six[:3]: rr[t] = cls[0]
        for t in six[3:]: rr[t] = cls[1]
        rest = [t for t in range(M) if t not in six]
        for t, c_ in zip(rest, cls[2:]): rr[t] = c_
        return rr
    B, n = build(rng, bg, extra={17: seventeen}); look('family (c), type (%d, %d)' % (a, b), B, n, 496904)
for (a, b) in ((4, 3), (5, 2), (3, 3)):
    L = layout(rng, a, b, j=1, h=0); B, n = build(rng, bigs_of(L)); look('family (a), %d of Y and %d of Z in S7' % (a, b), B, n, 496868)
