# ex12.py -- for E: "one level" beyond eight elements.  Two built multisets, counted from the definition.
import numpy as np
import exact3 as ex


def show(K, n, name):
    masks, sums, divs = ex.badmasks(K, n)
    j, cls = ex.split3(K, n)
    print(name, K, "on Z_%d" % n, " 3-split", tuple(len(c) for c in cls), " split level", j)
    low = np.zeros(len(masks), dtype=bool)
    for i, d in enumerate(divs):
        if d % 3:
            low |= ((masks >> i) & 1) == 1
    nout = 0
    multi = 0
    for s in np.nonzero((masks != 0) & ~low)[0]:
        ds = [d for i, d in enumerate(divs) if (int(masks[s]) >> i) & 1]
        vs = sorted(set(ex.v3(d) for d in ds))
        nout += 1
        if len(vs) > 1:
            multi += 1
            if multi <= 2:
                signs = [1 - 2 * ((int(s) >> i) & 1) for i in range(len(K))]
                print("   signing", signs, "sum", int(sums[s]), "bad exactly at the divisors", ds, ": exponents of 3:", vs)
    print("   bad signings outside N (bad at no divisor prime to 3):", nout, "; of them bad at more than one exponent of 3:", multi)


show([0, 9, 18, 1, 10, 19, 2, 11, 20], 27, "nine elements")
show([36, 27, 18, 9, 30, 15, 10, 40, 25, 20, 5, 35], 45, "twelve elements")
