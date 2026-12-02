# The definition itself, with complex numbers, over ALL 16777216 signings and every divisor (a check that shares
# neither code nor criterion with the exact counters): a signing is called bad at d if |sum_b eps_b z^b| < 1e-9
# for z = exp(2 pi i / d). The sum is split into the first twelve and the last twelve elements.
import sys, time
import numpy as np
from rfb import divisors, signs
C = {
 'c3 (the text\'s best, Z_8505)': (8505, [54, 54, 731, 731, 1468, 1468, 1540, 1540, 3322, 3322, 3404, 3404, 3429, 3429, 4620, 4620, 4636, 4636, 4861, 4861, 6318, 6318, 6567, 6567], 3182924),
 'new on Z_8505': (8505, [1464, 1464, 1540, 1540, 2935, 2935, 3160, 3160, 3456, 3456, 4870, 4870, 5105, 5105, 6318, 6318, 6831, 6831, 7535, 7535, 8022, 8022, 8425, 8425], 3183700),
 'new on Z_42525': (42525, [13610, 13610, 16040, 16040, 16527, 16527, 18550, 18550, 21880, 21880, 23328, 23328, 26979, 26979, 28450, 28450, 37180, 37180, 37476, 37476, 40851, 40851, 42445, 42445], 3185236),
 'new on Z_467775': (467775, [101090, 101090, 103600, 103600, 112029, 112029, 122526, 122526, 141185, 141185, 186627, 186627, 193428, 193428, 207280, 207280, 382645, 382645, 404605, 404605, 411175, 411175, 466101, 466101], 3185244),
}
S = signs(12).astype(np.float64)
for name, (n, B, exact) in C.items():
    t0 = time.time()
    bad = np.zeros((4096, 4096), dtype=bool)   # [right, left]
    smallest_nonzero = 1e9
    for d in divisors(n):
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        L = S @ z[:12]; R = S @ z[12:]
        A = np.abs(R[:, None] + L[None, :])
        hit = A < 1e-9
        bad |= hit
        A[hit] = 9.0
        smallest_nonzero = min(smallest_nonzero, float(A.min()))
    cnt = int(bad.sum())
    print('%s: %d signings with a sum below 1e-9 in absolute value at some divisor; the exact count is %d: %s; the smallest absolute value above 1e-9: %.3g  [%.0f s]'
          % (name, cnt, exact, 'EQUAL' if cnt == exact else 'DIFFERENT', smallest_nonzero, time.time() - t0), flush=True)
    assert cnt == exact
