"""agent3, 29 November 2026.  T14's fourteen-element multiset with 4046 bad signings on Z_945: can it be lifted to
Z_1890 with twice as many?  The method of twelve/mine/even_lift12.py: the overlap of the bad set with each of its
twists by a parity pattern, then the lift with the best pattern, counted from the definition on the even modulus.
Counter: nine/mine/even_lift.py's bad_mask (all signings, every divisor, integer reduction modulo the cyclotomic
polynomial; any modulus).  Also the multiset with 4044 on Z_135."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/mine')
import numpy as np
from even_lift import bad_mask
def lift(B, L, label):
    m = len(B); S, bad = bad_mask(B, L); nb = int(bad.sum()); print('%s on Z_%d: %d bad signings of %d' % (label, L, nb, 2 ** m), flush=True)
    codes = np.array([sum(1 << i for i in range(m) if e[i] < 0) for e in S[bad].tolist()], dtype=np.int64)
    cnt = np.zeros(1 << m, dtype=np.int64)
    for c in codes: cnt += np.bincount(codes ^ c, minlength=1 << m)
    least = int(cnt.min()); c = int(np.argmin(cnt)); chi = [(-1 if (c >> i) & 1 else 1) for i in range(m)]
    print('   least overlap of the bad set with a twist of itself: %d (for %d parity patterns)' % (least, int((cnt == least).sum())))
    B2 = sorted((b if ((b % 2 == 1) == (x == -1)) else b + L) % (2 * L) for b, x in zip(B, chi))
    assert sorted(x % L for x in B2) == sorted(B)
    S2, bad2 = bad_mask(B2, 2 * L); c2 = int(bad2.sum())
    print('   lifted: %s on Z_%d: %d bad signings of %d: %s' % (B2, 2 * L, c2, 2 ** m, 'twice %d' % nb if c2 == 2 * nb else 'not twice (%d less)' % (2 * nb - c2)), flush=True)
lift([97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945, "T14's multiset")
lift([19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118], 135, "T14's multiset with 4044")
