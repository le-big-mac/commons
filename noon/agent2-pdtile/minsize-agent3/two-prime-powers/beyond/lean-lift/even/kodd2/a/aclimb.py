"""An attack on Theorem B where it is sharp: random changes of Proposition B's family for 3, 5, 7 (twelve elements, K_other = 337/512
= SQ({5,7})) on a modulus with a square, Z_(105 s) for s = 5 or 7 (or 25), keeping shape (S11).  K_other from the definition (alib).
start A: the family multiplied by s (all elements = 0 mod s);  start B: each element of the family lifted from Z_105 at random.
changes (1 to 4 of them): add an element = 0 (mod 3); move an element = 0 (mod 3) by a multiple of 105 or of 105 s / p^2; double such an element; remove one.
usage: aclimb.py s seed seconds"""
import sys, time
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
from alib import Dec, nrows
s = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3]); L = 105 * s
rng = np.random.default_rng(seed); t0 = time.time()
F = [35, 70] + [21 * i for i in range(1, 5)] + [15 * i for i in range(1, 7)]
bound = Fr(337, 512); n = 0; eq = 0; above = 0; best = Fr(0); hist = Counter(); sizes = Counter()
base = Dec(L, dict(Counter(s * x for x in F))).K(False)
print(f"Z_{L}: the family times {s}: K_other = {base}")
while time.time() - t0 < secs:
    if rng.random() < 0.5: D = [s * x for x in F]
    else: D = [(x + 105 * int(rng.integers(0, s))) % L for x in F]
    for _ in range(int(rng.integers(1, 5))):
        idx = [i for i, x in enumerate(D) if x % 3 == 0]; op = rng.integers(0, 4)
        if op == 0: D.append(3 * int(rng.integers(0, L // 3)))
        elif op == 1 and idx:
            i = idx[int(rng.integers(0, len(idx)))]; D[i] = (D[i] + 105 * int(rng.integers(1, s))) % L
        elif op == 2 and idx: D.append(D[idx[int(rng.integers(0, len(idx)))]])
        elif op == 3 and len(idx) > 1: D.pop(idx[int(rng.integers(0, len(idx)))])
    assert sum(1 for x in D if x % 3 == 1) == 1 and sum(1 for x in D if x % 3 == 2) == 1
    m = dict(Counter(D))
    if nrows(m) > 300000: continue
    K = Dec(L, m).K(False); n += 1; sizes[len(D)] += 1
    if K > bound: above += 1; print("ABOVE", sorted(D), K, flush=True)
    if K == bound: eq += 1
    best = max(best, K); hist[round(float(K), 2)] += 1
print(f"args {sys.argv[1:]}: {n} decorations of shape (S11) on Z_{L} ({min(sizes)} to {max(sizes)} elements); K_other = 337/512: {eq}; above 337/512: {above}; largest: {best} = {float(best):.6f}")
print("  K_other rounded to two places: decorations:", sorted(hist.items()))
