# Referee: the two structures of 11 whose enumeration over all placings was stopped by the clock, on the placings
# that the proof names (the four of T on four classes of 5 other than that of the single elements; the pair outside
# congruent; the three: one with the single elements, two together): sums of the signings by least divisor.
import numpy as np
from collections import Counter as Cnt
from cyc16 import Counter, crt_combine
for name, n, mods, cases in [
    ('((4,1^10); 2) of 11', 605, [5, 121],
     [([1, 2, 3, 4] + [0] * 10 + [y, y], [0] * 4 + [11 * i for i in range(1, 11)] + [1 + 11 * r] * 2)
      for y in range(5) for r in range(11)]),
    ('((4,3,1^9); 0) of 11', 55, [5, 11],
     [([1, 2, 3, 4] + [0, x, x] + [0] * 9, [0] * 4 + [1] * 3 + list(range(2, 11))) for x in range(5)]),
]:
    C = Counter(n, 16, seed=n + 1)
    sig = C.sig.ravel()
    darr = np.array(C.divs)
    res = Cnt()
    for r5, r11 in cases:
        A = [crt_combine([r5[i], r11[i]], mods) for i in range(16)]
        bad = C.bad(A).reshape(len(C.divs), -1)
        m = bad.any(0) & (sig != 0)
        cols = np.nonzero(m)[0]
        least = darr[bad[:, cols].argmax(0)]
        for g, s in zip(least, sig[cols]):
            res[(int(g), abs(int(s)))] += 1
    print('%s on Z_%d, %d placings named by the proof: (least divisor, absolute sum): signings, half count: %s' % (
        name, n, len(cases), sorted(res.items())))
