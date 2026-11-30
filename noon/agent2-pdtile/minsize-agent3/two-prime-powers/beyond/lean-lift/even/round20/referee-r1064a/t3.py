# referee: Fact 3, exhaustively: all multisets {0, b, c} of three elements on some moduli (badness is invariant under translation).
import sys, time
import numpy as np
import rf
if __name__ == '__main__':
    t0 = time.time(); tot = 0; withbad = 0
    for n in [9, 27, 81, 243, 45, 135, 63, 189, 315, 99, 105, 225]:
        ds = rf.divisors(n); V = {d: np.array([rf.vec(r, d) for r in range(n)], dtype=np.int32) for d in ds}; S = rf.signs(3); c0 = 0; cb = 0
        for b in range(n):
            for c in range(b, n):
                T = [0, b, c]; j = rf.split3(T, n)[0]; nb = 0; c0 += 1
                for d in ds:
                    bad = ~np.any(S @ V[d][T], axis=1)
                    if bad.any():
                        nb += 1
                        assert j is not None and rf.v3(d) == j, ('FACT 3', T, n, d, j)
                        assert set(np.nonzero(bad)[0].tolist()) <= {0, 7}, ('three equal signs', T, n, d)
                cb += (nb > 0)
        tot += c0; withbad += cb
        print('Z_%d: %d multisets {0, b, c}, %d with a bad signing; Fact 3 and "three equal signs" held for every bad signing at every divisor' % (n, c0, cb), flush=True)
    print('Fact 3: %d multisets of three elements in all, %d with a bad signing, %d s' % (tot, withbad, time.time() - t0))
