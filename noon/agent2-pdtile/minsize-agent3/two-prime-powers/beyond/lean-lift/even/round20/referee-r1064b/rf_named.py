import sys, time
import rfcount as rc, rfan
fails = []
named = [
 ("Remark L, Z_14175", [891, 891, 1299, 1299, 1302, 1302, 3160, 3160, 3573, 3573, 4149, 4149, 6320, 6320, 7750, 7750, 9505, 9505, 14015, 14015], 14175, (10,6,4)),
 ("s1 best, Z_525", [10, 10, 20, 20, 55, 55, 249, 249, 252, 252, 365, 365, 366, 366, 400, 400, 423, 423, 474, 474], 525, (10,6,4)),
]
for name, B, n, want in named:
    t0 = time.time()
    r = rfan.analyse(B, n, want, fails, name)
    print(name, r, "seconds %.1f" % (time.time() - t0), flush=True)
    # by least divisor
    total, bs = rc.count_total(B, n)
    import numpy as np
    seen = np.zeros(1 << 20, dtype=bool); least = {}
    for d in sorted(bs):
        new = bs[d] & ~seen; c = int(new.sum())
        if c: least[d] = c
        seen |= bs[d]
    print("  by least divisor:", least, "total", total, flush=True)
print("FAILS:", fails)
