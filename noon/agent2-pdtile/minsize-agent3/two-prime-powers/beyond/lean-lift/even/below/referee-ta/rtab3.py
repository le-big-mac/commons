# Referee ta, the table to 200: the program of the smaller table (rtab.py, rtab2.py: R's rules, written from R's words) carried on.
# New here: U(r) by a grouped count of the patterns (the listing of rtab.U_of is held against it up to 41),
# sa's two rows read from np-star.tsv, a table of binomials.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import math
import rtab
import rtab2
from rtab import *
from rtab2 import run_I

NMAX = 420
_C = [[1]]
for n in range(1, NMAX + 1):
    row = [1] * (n + 1)
    prev = _C[-1]
    for k in range(1, n):
        row[k] = prev[k - 1] + prev[k]
    _C.append(row)


def comb_t(n, k):
    if 0 <= k <= n <= NMAX:
        return _C[n][k]
    return math.comb(n, k)


rtab.comb = comb_t          # the rules of rtab.py now read binomials from the table (same values)

SA = '/home/agent3/lean/lift-check/even/below/sa/np-star.tsv'
SA_RET = '/home/agent3/lean/lift-check/even/below/sa/np-star.as-returned.tsv'


def read_sa(path=SA):
    lines = open(path, encoding='utf-8').read().split('\n')
    head = lines[0].split('\t')
    assert head[0] == 'm' and head[1] == 'NP*(m)', head[:2]
    ic = [i for i, h in enumerate(head) if h == 'NP° (without Lemma J, J′)']
    if path == SA:
        assert len(ic) == 1 and ic[0] == 18, ic      # the nineteenth column
    else:
        assert ic == [] and len(head) == 18, (ic, len(head))   # the table as returned has no column NP°
    star, circ = {}, {}
    for l in lines[1:]:
        if not l.strip():
            continue
        c = l.split('\t')
        m = int(c[0])
        star[m] = int(c[1])
        if ic:
            circ[m] = int(c[ic[0]])
    assert sorted(star) == list(range(10, 201, 2)), (min(star), max(star), len(star))
    return star, circ


def primes5(n):
    return [p for p in range(5, n + 1) if all(p % q for q in range(2, math.isqrt(p) + 1))]


_UF = {}


def U_fast(m):
    """U(m) of R's Statement 3: sum over the patterns prime to 3 with need(e) <= m of 2^m * T3(e, m), the patterns
    grouped by their largest prime q, by s(e) and by 'one prime' / 'two or more'. Returns (U, number of patterns)."""
    if m in _UF:
        return _UF[m]
    ps = primes5(m)
    total = 0
    count = 0

    def term(kp):
        k = m - 2 * kp + 2
        if k >= 1:
            return 2 ** (kp - 1) * M(k)      # 2^m * 2^(1-kp) * M(k)/2^k
        assert m - kp >= 1
        return 2 ** (m - kp)                 # 2^m * 2^(1-kp) * 1/2

    for i, q in enumerate(ps):
        smaller = ps[:i]
        prevF = 0
        s = 0
        while q + 2 * s <= m or s == 0:
            F = 1 + s // (q - 1)
            for p in smaller:
                F *= 2 + s // (p - 1)
            exact = F - prevF                 # patterns with largest prime q and s(e) = s exactly
            prevF = F
            single = 1 if s % (q - 1) == 0 else 0
            multi = exact - single
            assert multi >= 0
            if single and q + 2 * s <= m:
                total += term(s + q - 1)
                count += 1
            need_multi = q + 2 * s if s > 0 else q + 1
            if multi and need_multi <= m:
                total += multi * term(s + q)
                count += multi
            s += 1
    _UF[m] = (total, count)
    return _UF[m]


def Ufast_val(m):
    return U_fast(m)[0]


rtab2.Ucache = Ufast_val     # the recursion of rtab2.run_I takes U(r) from the grouped count


def summary(S, R, lo=26, hi=200):
    EV = list(range(lo, hi + 1, 2))
    X = {m: R[m]['X'] for m in EV}
    fail = [m for m in EV if not closes(X[m], m)]
    return X, fail


def share_frac_cmp(X1, m1, X2, m2):
    # sign of X1*sqrt(m1)/2^m1 - X2*sqrt(m2)/2^m2, exactly
    a = X1 * X1 * m1 * 4 ** m2
    b = X2 * X2 * m2 * 4 ** m1
    return (a > b) - (a < b)
