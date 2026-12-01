# Referee (second look): Remark M (M4).  Classes of eight elements with 3-split (5,3): the signings of sum 0 that are
# bad at some d with v_3(d) >= j_C; asserted: at most 10, each with three equal signs on the class of three.
# usage: rm4.py SECONDS SEED
import sys, time, random
import numpy as np
import rlib
from runion import crt_value
from rtrip import profile, lay3, other

if __name__ == "__main__":
    seconds, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    s8 = rlib.sum_of(8)
    hist = {}
    k = 0
    while time.time() - t0 < seconds:
        L = rng.choice([2, 3, 3, 4, 5])
        m5 = rng.choice([1, 1, 5, 25])
        n = 3 ** L * m5
        lev = rng.randrange(1, L)
        # the class of five and the class of three at level lev; the three often (1,1,1) at a deeper level
        prefix = [rng.randrange(3) for _ in range(lev - 1)]
        dg = rng.sample([0, 1, 2], 2)
        r3 = []
        for t in range(5):
            mode = rng.random()
            tail = [rng.randrange(3) for _ in range(L - lev)] if mode < 0.5 else [t % 3] + [0] * (L - lev - 1)
            ds = prefix + [dg[0]] + tail
            r3.append(sum(ds[i] * 3 ** i for i in range(L)))
        b = rng.randrange(lev + 1, L + 1)
        mid = [rng.randrange(3) for _ in range(b - lev - 1)]
        for t in range(3):
            tt = t if rng.random() < 0.9 else rng.randrange(3)
            ds = prefix + [dg[1]] + mid + [tt] + [rng.randrange(3) for _ in range(L - b)]
            r3.append(sum(ds[i] * 3 ** i for i in range(L)))
        r5 = other(rng, 8, m5, rng.choice(["same", "few", "rand"]))
        C = [crt_value([r3[t], r5[t]], [3 ** L, m5]) if m5 > 1 else r3[t] for t in range(8)]
        jC = None
        for j in range(1, L + 1):
            if len(set(x % 3 ** j for x in C)) > 1:
                jC = j
                break
        sizes = sorted(list({x % 3 ** jC: 0 for x in C}.keys()))
        cls = {}
        for i, x in enumerate(C):
            cls.setdefault(x % 3 ** jC, []).append(i)
        if sorted(len(v) for v in cls.values()) != [3, 5]:
            continue
        three = [v for v in cls.values() if len(v) == 3][0]
        divs = rlib.divisors(n)
        p = profile(C, divs)
        hi = 0
        for kk, d in enumerate(divs):
            if rlib.v_p(d, 3) >= jC:
                hi |= (1 << kk)
        sel = np.flatnonzero(((p & hi) != 0) & (s8 == 0))
        z = len(sel)
        assert z <= 10, ("(M4) FAILS", z, C, n)
        for s in sel.tolist():
            signs = [(s >> t) & 1 for t in three]
            assert len(set(signs)) == 1, ("not three equal signs", C, n)
        hist[z] = hist.get(z, 0) + 1
        k += 1
    print("classes of eight with 3-split (5,3):", k, "; number of signings of sum 0 bad at some d with v_3(d) >= j_C -> classes:", sorted(hist.items()))
