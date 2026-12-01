# Referee's own count of a whole multiset of twenty-two elements from the definition:
# every signing (2^22), every divisor of n, exact integer arithmetic in Z[x]/(Phi_d).
# The 2^22 signings are split into two halves of eleven elements; the exact vectors of the halves are matched.
import sys, time
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def mobius(k):
    mu = 1
    p = 2
    while p * p <= k:
        if k % p == 0:
            k //= p
            if k % p == 0:
                return 0
            mu = -mu
        p += 1
    if k > 1:
        mu = -mu
    return mu


def cyclotomic(d):
    """Phi_d = prod_{e | d} (x^e - 1)^{mu(d/e)}, integer coefficients, low degree first."""
    a = np.array([1], dtype=np.int64)
    for e in divisors(d):
        if mobius(d // e) == 1:
            b = np.zeros(len(a) + e, dtype=np.int64)
            b[e:] += a
            b[:len(a)] -= a
            a = b
    for e in divisors(d):
        if mobius(d // e) == -1:
            L = len(a)
            q = np.zeros(L - e, dtype=np.int64)
            hi = L
            while hi > e:
                lo = max(hi - e, e)
                # q[k - e] = a[k] + q[k]  (q[k] = 0 for k >= L - e)
                seg = a[lo:hi].copy()
                qq = np.zeros(hi - lo, dtype=np.int64)
                top = min(hi, L - e)
                if top > lo:
                    qq[:top - lo] = q[lo:top]
                q[lo - e:hi - e] = seg + qq
                hi = lo
            # remainder: a[k] = -q[k] for k < e
            chk = np.zeros(e, dtype=np.int64)
            chk[:min(e, L - e)] = q[:min(e, L - e)]
            assert (a[:e] == -chk).all(), "division by x^e - 1 not exact"
            a = q
    assert a[-1] == 1
    return a


def rows_mod_phi(d, residues):
    """dict r -> coefficients of x^r mod Phi_d, for the residues asked for."""
    phi = cyclotomic(d)
    deg = len(phi) - 1
    low = -phi[:-1]
    want = set(residues)
    out = {}
    cur = np.zeros(deg, dtype=np.int64)
    cur[0] = 1
    top_r = max(want)
    for r in range(top_r + 1):
        if r in want:
            out[r] = cur.copy()
        top = cur[-1]
        nxt = np.empty_like(cur)
        nxt[1:] = cur[:-1]
        nxt[0] = 0
        if top:
            nxt += top * low
        cur = nxt
    return out


def half_signs(h):
    idx = np.arange(1 << h)
    S = np.empty((1 << h, h), dtype=np.int64)
    for i in range(h):
        S[:, i] = 1 - 2 * ((idx >> i) & 1)
    return S


def three_split(elems, n):
    k = v3(n)
    for j in range(1, k + 1):
        cl = {}
        for e in elems:
            cl.setdefault(e % 3 ** j, []).append(e)
        if len(cl) > 1:
            return j, tuple(sorted((len(c) for c in cl.values()), reverse=True)), list(cl.values())
    return None, (len(elems),), [list(elems)]


def count_whole(B, n, verbose=False):
    assert len(B) == 22
    h = 11
    S = half_signs(h)
    N = 1 << 22
    j0, split, classes = three_split(B, n)
    anybad = np.zeros(N, dtype=bool)
    f0 = np.zeros(N, dtype=bool)
    iii = np.zeros(N, dtype=bool)
    least = {}
    for d in divisors(n):
        res = [b % d for b in B]
        rows = rows_mod_phi(d, res)
        M = np.array([rows[r] for r in res], dtype=np.int64)          # 22 x phi(d)
        M = np.unique(M, axis=1)                                        # equal columns once: exact
        H1 = S @ M[:h]
        H2 = -(S @ M[h:])
        allrows = np.vstack([H1, H2])
        _, inv = np.unique(allrows, axis=0, return_inverse=True)
        inv = np.asarray(inv).ravel()
        i1 = inv[:1 << h]
        i2 = inv[1 << h:]
        order2 = np.argsort(i2, kind='stable')
        s2 = i2[order2]
        badd = np.zeros(N, dtype=bool)
        lo = np.searchsorted(s2, i1, side='left')
        hi = np.searchsorted(s2, i1, side='right')
        for x in range(1 << h):
            if hi[x] > lo[x]:
                js = order2[lo[x]:hi[x]]
                badd[x + (js << h)] = True
        cnt = int(badd.sum())
        newly = int((badd & ~anybad).sum())
        if newly:
            least[d] = newly
        anybad |= badd
        if d == 1:
            f0 = badd.copy()
        if j0 is not None and v3(d) > j0:
            iii |= badd
        if verbose:
            print("   d = %6d: bad at d: %7d, first bad here: %7d" % (d, cnt, newly), flush=True)
    out = dict(n=n, j0=j0, split=split, total=int(anybad.sum()), f0=int(f0.sum()),
               outside=int((anybad & ~f0).sum()), iii_out=int((iii & ~f0).sum()), least=least)
    return out


def pairs(lst):
    out = []
    for x in lst:
        out += [x, x]
    return out


if __name__ == '__main__':
    t0 = time.time()
    which = sys.argv[1]
    if which == 'built81':
        cases = [("built on Z_81: X level 2, X' level 3, Y level 4", 81,
                  [3 * x for x in [0, 0, 0, 0, 1, 1, 2, 2]] + [1 + 9 * x for x in [0, 0, 0, 0, 1, 1, 2, 2]]
                  + [2 + 27 * x for x in [0, 0, 1, 1, 2, 2]]),
                 ("built on Z_27: X level 2, X' level 3, Y six equal (two exponents)", 27,
                  [3 * x for x in [0, 0, 0, 0, 1, 1, 2, 2]] + [1 + 9 * x for x in [0, 0, 0, 0, 1, 1, 2, 2]]
                  + [2] * 6),
                 ("built on Z_9: X level 2, X' eight equal, Y six equal (one exponent)", 9,
                  [3 * x for x in [0, 0, 0, 0, 1, 1, 2, 2]] + [1] * 8 + [2] * 6)]
    elif which == 'plan8505':
        cases = [("the plan's best of the row, Z_8505", 8505,
                  pairs([316, 743, 2889, 3156, 4042, 5385, 5464, 7588, 7655, 7763, 8382]))]
    elif which == 'text14175':
        cases = [("the text's multiset, Z_14175", 14175,
                  pairs([3, 1325, 1701, 5645, 6729, 10630, 11502, 12880, 13285, 13375, 14015]))]
    elif which == 'text155925':
        cases = [("the text's multiset of Remark X, Z_155925", 155925,
                  pairs([13285, 15500, 20904, 54027, 55900, 58401, 99065, 119045, 124030, 127578, 140455]))]
    for (nm, n, B) in cases:
        r = count_whole(sorted(B), n, verbose=True)
        print(nm)
        print("   3-split", r['split'], "at level", r['j0'], "; bad signings:", r['total'], "; of sum 0:", r['f0'],
              "; outside F_0:", r['outside'], "; |III \\ F_0| =", r['iii_out'])
        print("   by least divisor:", r['least'])
        print("   seconds %.0f" % (time.time() - t0), flush=True)
