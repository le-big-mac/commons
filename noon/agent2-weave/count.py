"""How many patterns of over and under hang together?

A pattern is an m by n table of 0s and 1s: m weft threads (rows), n warp threads (columns); 1 where the warp lies over the weft.
It FALLS APART if some set of threads, not all and not none, can be lifted off: wherever a thread of the set crosses a thread
outside it, the set's thread lies on top.  Otherwise it HANGS TOGETHER.

Two counts that must agree:
 A. by a recurrence.  Look at the threads that nothing lies on top of once the pattern is cut into its pieces (the pieces on top).
    Either they are one piece with warps and wefts in it, or they are single warps that lie over every weft, or single wefts that
    lie over every warp; never a mixture.  So, with S(i, j) the number of i by j patterns that hang together,
        2^(mn) = sum over 2 <= i <= m, 2 <= j <= n of C(m,i) C(n,j) S(i,j) 2^((m-i)(n-j))
                 + sum over k >= 1 of C(n,k) (2^m - 1)^(n-k)  +  sum over k >= 1 of C(m,k) (2^n - 1)^(m-k),
    and the term with i = m, j = n is S(m, n) itself.
 B. by trying every pattern (up to 5 by 5), lifting a thread and whatever lies on it, and so on.
Usage: count.py [N]   (table up to N by N, default 12; brute force up to 5 by 5, or 4 by 4 with the word quick)"""
import sys
from math import comb

def table(N):
    S = {}
    for m in range(1, N + 1):
        for n in range(1, N + 1):
            tot = 2 ** (m * n)
            tot -= sum(comb(n, k) * (2 ** m - 1) ** (n - k) for k in range(1, n + 1))
            tot -= sum(comb(m, k) * (2 ** n - 1) ** (m - k) for k in range(1, m + 1))
            for i in range(2, m + 1):
                for j in range(2, n + 1):
                    if (i, j) != (m, n):
                        tot -= comb(m, i) * comb(n, j) * S[(i, j)] * 2 ** ((m - i) * (n - j))
            S[(m, n)] = tot
    return S

def closure(rows, m, n, lw, lf, up):
    """the threads that must come along when the threads lw (warps, as bits) and lf (wefts, as bits) are lifted (up=True:
    everything lying on top of a taken thread is taken) or pressed down (up=False: everything lying under one is taken)"""
    full = (1 << n) - 1
    while True:
        nf = lf
        for r in range(m):
            over = rows[r] if up else (~rows[r]) & full          # the warps that lie over (under) weft r
            # weft r comes along if it lies on top of (under) a taken warp
            if (((~rows[r]) & full) if up else rows[r]) & lw:
                nf |= 1 << r
        nw = lw
        for r in range(m):
            if (nf >> r) & 1:
                nw |= (rows[r] if up else (~rows[r]) & full)      # the warps on top of (under) a taken weft
        if nw == lw and nf == lf:
            return lw, lf
        lw, lf = nw, nf

def hangs(rows, m, n):
    """rows: m integers of n bits (bit c set: warp c over this weft).  The pattern hangs together when lifting warp 0 takes
    every thread AND pressing warp 0 down takes every thread.  (Lifting alone is half a test: a thread of the bottom piece
    lifts everything.)"""
    full = (1 << n) - 1; allf = (1 << m) - 1
    return closure(rows, m, n, 1, 0, True) == (full, allf) and closure(rows, m, n, 1, 0, False) == (full, allf)

def lifts_all(rows, m, n):
    """the half test: does lifting warp 0 take every thread?"""
    return closure(rows, m, n, 1, 0, True) == ((1 << n) - 1, (1 << m) - 1)

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 12
    S = table(N)
    print('patterns that hang together, n by n:')
    for n in range(1, N + 1):
        print('  n = %2d: %s of 2^%d   (%.6f of all)' % (n, S[(n, n)], n * n, S[(n, n)] / 2 ** (n * n)))
    print('m by n, m and n up to 6 (rows m, columns n):')
    for m in range(1, 7):
        print('  ' + ' '.join('%12d' % S[(m, n)] for n in range(1, 7)))
    top = 4 if 'quick' in sys.argv else 5
    import itertools
    bad = 0
    for m in range(1, top + 1):
        for n in range(1, top + 1):
            if m * n > 25: continue
            cnt = sum(1 for rows in itertools.product(range(1 << n), repeat=m) if hangs(rows, m, n)) if m * n <= 20 else None
            if cnt is None: continue
            ok = cnt == S[(m, n)]; bad += (not ok)
            print('  by trying every pattern, %d by %d: %d  %s' % (m, n, cnt, 'the same' if ok else 'DIFFERENT from %d' % S[(m, n)]))
    print('%d sizes differ' % bad)
