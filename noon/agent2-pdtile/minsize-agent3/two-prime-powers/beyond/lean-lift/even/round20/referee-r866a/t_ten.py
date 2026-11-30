# t_ten.py SEED SECONDS -- for E: does "one level" hold beyond eight elements?  Classes of 5, 7, 9, 10, 12 elements.
# For every bad signing that is bad at NO divisor prime to 3 (so outside N; its sum may still be anything): the set of the
# exponents v_3(d) over the divisors d at which it is bad.  Counted: how many such signings have more than one exponent
# (a failure of "one level outside N"), and how many signings of N' are bad at more than one exponent.
import sys, time
import numpy as np
import exact3 as ex, gen

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
cnt = {}
multi = {}       # m -> signings outside N with more than one exponent
below = {}       # m -> signings outside N bad at an exponent below the split level
outN = {}        # m -> signings outside N that are bad
nprime_multi = {}
nprime = {}
ex_multi = {}
twolev = {}      # m -> classes whose bad signings outside N have two or more different levels, by 3-split
while time.time() - t0 < secs:
    m = [5, 7, 9, 10, 10, 10, 12][int(rng.integers(7))]
    k = int(rng.integers(1, 5))
    q = [1, 5, 7, 35][int(rng.integers(4))]
    if m == 12 and k == 4 and q == 35:
        q = 5
    P = 3 ** k
    n = P * q
    j = int(rng.integers(1, k + 1))
    sp = gen.PARTS[m][int(rng.integers(len(gen.PARTS[m])))] if rng.random() < 0.7 else None
    if sp is not None and len(sp) == 1:
        sp = None
    T3 = gen.class3(m, sp, j, k, rng)
    mode = None
    K = gen.build(T3, P, q, rng, mode)
    if q % 5 == 0 and rng.random() < 0.3:      # residues modulo 5 running through all five classes
        p5 = [int(x) for x in rng.permutation(5)]
        r5 = [p5[i % 5] for i in range(m)]
        r5 = [r5[int(i)] for i in rng.permutation(m)] if rng.random() < 0.5 else r5
        K = [gen.crt(gen.crt(t, r, P, 5), b % 7, P * 5, 7) % n if q == 35 else gen.crt(t, r, P, 5) for t, r, b in zip(T3, r5, K)]
    masks, sums, divs = ex.badmasks(K, n)
    jK, cls = ex.split3(K, n)
    split = tuple(len(c) for c in cls)
    vmask = np.zeros(len(masks), dtype=np.int64)
    low = np.zeros(len(masks), dtype=bool)
    for i, d in enumerate(divs):
        bit = ((masks >> i) & 1)
        vmask |= bit << ex.v3(d)
        if d % 3:
            low |= bit == 1
    cnt[m] = cnt.get(m, 0) + 1
    out = (masks != 0) & ~low
    levs = set()
    for s in np.nonzero(out)[0]:
        vm = int(vmask[s])
        outN[m] = outN.get(m, 0) + 1
        if vm & (vm - 1):
            multi[m] = multi.get(m, 0) + 1
            if m not in ex_multi:
                ex_multi[m] = (list(K), n, int(s), vm)
        elif jK is None or vm.bit_length() - 1 < jK:
            below[m] = below.get(m, 0) + 1
        levs.add(vm)
    if len(levs) > 1:
        twolev.setdefault(m, {})
        twolev[m][split] = twolev[m].get(split, 0) + 1
    npr = low & (sums != 0)
    for s in np.nonzero(npr)[0]:
        vm = int(vmask[s])
        nprime[m] = nprime.get(m, 0) + 1
        if vm & (vm - 1):
            nprime_multi[m] = nprime_multi.get(m, 0) + 1
print("seed", seed, "seconds %.0f" % (time.time() - t0))
print("classes by size:", sorted(cnt.items()))
print("bad signings outside N (bad at no divisor prime to 3), by size:", sorted(outN.items()))
print("  of them bad at MORE THAN ONE exponent of 3:", sorted(multi.items()), " examples:", ex_multi)
print("  of them bad at an exponent below the split level:", sorted(below.items()))
print("signings of N' (sum not 0, bad at a divisor prime to 3), by size:", sorted(nprime.items()))
print("  of them bad at more than one exponent of 3:", sorted(nprime_multi.items()))
print("classes with two or more different levels among their signings outside N, by size and 3-split:")
for m in sorted(twolev):
    print("   ", m, sorted(twolev[m].items()))
