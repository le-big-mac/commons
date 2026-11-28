# Brute force by all signings, exact (integer remainders modulo cyclotomic polynomials), from the page's definitions only.
import numpy as np, itertools, sys, time
from math import comb, gcd
from fractions import Fraction as F
T0 = time.time()

def pdiv(num, den):  # exact division of integer polynomials (lists, low degree first), den monic
    num = num[:]; q = [0]*(len(num)-len(den)+1)
    for i in range(len(q)-1, -1, -1):
        q[i] = num[i+len(den)-1]
        for j, c in enumerate(den): num[i+j] -= q[i]*c
    assert not any(num)
    return q
_cy = {}
def cyclo(d):
    if d not in _cy:
        p = [-1] + [0]*(d-1) + [1]
        for e in range(1, d):
            if d % e == 0: p = pdiv(p, cyclo(e))
        _cy[d] = p
    return _cy[d]
_R = {}
def R(d):  # R(d)[j] = coefficients of X^j mod Phi_d, j = 0..d-1
    if d not in _R:
        phi = cyclo(d); f = len(phi)-1
        rows = []; r = [1] + [0]*(f-1) if f > 0 else []
        for j in range(d):
            rows.append(r[:])
            top = r[-1]; r = [0] + r[:-1]
            for i in range(f): r[i] -= top*phi[i]
        _R[d] = np.array(rows, dtype=np.float64)
    return _R[d]
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
_S = {}
def signs(m):  # all 2^m signings
    if m not in _S:
        _S[m] = np.array(list(itertools.product([1, -1], repeat=m)), dtype=np.float64)
    return _S[m]
def badat(Bs, d):  # Bs: (N,m) ints; returns bool (N, 2^m): Phi_d divides the signed mask
    m = Bs.shape[1]
    rows = R(d)[Bs % d]                         # (N, m, f)
    sums = np.matmul(rows.transpose(0, 2, 1), signs(m).T)   # (N, f, 2^m), exact small integers
    return ~sums.any(axis=1)
def bad(Bs, n):
    out = np.zeros((Bs.shape[0], 2**Bs.shape[1]), dtype=bool)
    for d in divisors(n): out |= badat(Bs, d)
    return out
def multisets0(n, m):  # multisets of m elements of Z_n containing 0 (every multiset is a translate of one; translation keeps bad signings)
    return np.array([(0,)+t for t in itertools.combinations_with_replacement(range(n), m-1)], dtype=np.int64).reshape(-1, m)
def chunks(A, m, f=8):
    step = max(1, int(3e6 // (2**m * f)))
    for i in range(0, len(A), step): yield A[i:i+step]

which = sys.argv[1]

if which == "small":
    # {0,0,0,1} on Z_2, all 16 signings
    B = np.array([[0, 0, 0, 1]])
    b1 = badat(B, 1)[0]; b2 = badat(B, 2)[0]
    for s, x, y in zip(signs(4), b1, b2):
        print("  signs", "".join("+" if v > 0 else "-" for v in s), " S(1) = %2d  S(-1) = %2d " % (s.sum(), s[0]+s[1]+s[2]-s[3]), "bad at 1" if x else "", "bad at 2" if y else "", "" if (x or y) else "GOOD")
    print("{0,0,0,1} on Z_2: bad at 1: %d, bad at 2: %d, bad: %d of 16, good: %d" % (b1.sum(), b2.sum(), (b1 | b2).sum(), 16-(b1 | b2).sum()))
    # exceptional pairs, all pairs {a,b} on n <= 24, all four signings
    wrong = 0; pairs = 0
    for n in range(1, 25):
        k2 = n & -n
        for a in range(n):
            for b in range(a, n):
                g = 4 - bad(np.array([[a, b]]), n)[0].sum()
                exc = ((a-b) % k2 != 0)
                pairs += 1
                if (g == 0) != exc or (not exc and g != 2): wrong += 1
    print("pairs {a,b} on Z_n, n = 1..24: %d pairs; exceptional <=> no good signing, and otherwise exactly 2 good of 4: disagreements %d" % (pairs, wrong))
    for n in (2, 4, 6):
        k2 = n & -n
        print("  n=%d:" % n, ", ".join("{%d,%d}:%d good%s" % (0, b, 4 - bad(np.array([[0, b]]), n)[0].sum(), "(exc)" if b % k2 else "") for b in range(n)))

if which == "st1":
    # statement 1: every nonempty multiset has a good signing unless exceptional pair
    tot = 0; fail = 0
    for n in range(1, 21):
        k2 = n & -n
        for m in range(1, 7):
            if comb(n+m-2, m-1) > 60000: continue
            A = multisets0(n, m)
            for C in chunks(A, m):
                good = 2**m - bad(C, n).sum(axis=1)
                tot += len(C)
                if m == 2:
                    exc = (C[:, 1] % k2 != 0)
                    fail += int(((good == 0) != exc).sum())
                else:
                    fail += int((good == 0).sum())
    print("statement 1: multisets tested (translates of 0-containing ones, n <= 20, m <= 6, at most 60000 per (n,m)): %d; failures: %d; %.0f s" % (tot, fail, time.time()-T0))

if which == "st2":
    # statement 2: bad on Z_n <= 2 * bad of reduction on Z_n'
    tot = 0; fail = 0; eq = 0
    for n in range(2, 41, 2):
        k2 = n & -n; n1 = n // k2
        for m in range(1, 8):
            if comb(n+m-2, m-1) > 40000: continue
            A = multisets0(n, m)
            for C in chunks(A, m):
                bn = bad(C, n).sum(axis=1); b1 = bad(C % n1, n1).sum(axis=1)
                tot += len(C); fail += int((bn > 2*b1).sum()); eq += int((bn == 2*b1).sum())
    print("statement 2: multisets tested (even n <= 40, m <= 7, at most 40000 per (n,m)): %d; failures: %d; with equality: %d; %.0f s" % (tot, fail, eq, time.time()-T0))

if which == "st3":
    beta = {2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128)}
    cap = int(sys.argv[2])
    for m in range(2, 9):
        bestodd = (F(0), None, None); leastgood = (F(1), None, None); over = 0; ntested = []
        for n in range(1, 61):
            if comb(n+m-2, m-1) > cap: continue
            ntested.append(n)
            A = multisets0(n, m)
            for C in chunks(A, m):
                b = bad(C, n).sum(axis=1)
                i = int(b.argmax()); sh = F(int(b[i]), 2**m)
                if n % 2 == 1:
                    if sh > bestodd[0]: bestodd = (sh, n, C[i].tolist())
                    if sh > beta[m]: over += 1
                if 1 - sh < leastgood[0]: leastgood = (1 - sh, n, C[i].tolist())
                if m >= 3 and sh > 2*beta[m]: over += 1
        print("m=%d  n tested: 1..%d%s | largest bad share on odd n: %s at n=%s %s (page: beta=%s, %s) | least good share on any n: %s at n=%s %s (page: %s) | above page's bounds: %d | %.0f s" % (
            m, max(ntested), "" if len(ntested) == max(ntested) else " (some skipped: %s)" % sorted(set(range(1, max(ntested)+1))-set(ntested)), bestodd[0], bestodd[1], bestodd[2], beta[m], "attained" if bestodd[0] == beta[m] else "NOT attained in range",
            leastgood[0], leastgood[1], leastgood[2], 1-2*beta[m] if m >= 3 else "0 (exceptional pair)", over, time.time()-T0), flush=True)

if which == "st56":
    # statement 5 (bad at d <= C(m, m/2); on moduli 2^k: 0 for odd m, <= 2C for every m) and statement 6 (two factors, odd d), exponent form = residues mod d
    tot = 0; f5 = 0; f6 = 0; cls = 0; f6even = 0; evex = None; eq6 = 0
    for d in range(1, 16):
        for m in range(1, 8):
            if comb(d+m-2, m-1) > 20000: continue
            A = multisets0(d, m)
            for C in chunks(A, m):
                b = badat(C, d).sum(axis=1); tot += len(C)
                f5 += int((b > comb(m, m//2)).sum())
                for r in range(d):
                    a = (C == r).sum(axis=1)
                    bound = np.array([comb(int(x), int(x)//2)*comb(m-int(x), (m-int(x))//2) for x in a])
                    if d % 2 == 1:
                        cls += len(C); f6 += int((b > bound).sum()); eq6 += int((b == bound).sum())
                    else:
                        w = np.nonzero(b > bound)[0]
                        f6even += len(w)
                        if len(w) and evex is None: evex = (d, C[w[0]].tolist(), r, int(b[w[0]]), int(bound[w[0]]))
    print("statement 5, one divisor: multisets of residues mod d tested (d <= 15, m <= 7): %d; with more than C(m, m/2) signings bad at d: %d" % (tot, f5))
    print("statement 6: (multiset, class) cases tested for odd d <= 15: %d; failures: %d; equality: %d" % (cls, f6, eq6))
    print("statement 6 with EVEN d (not claimed): violations %d, first: d=%s multiset %s class %s bad %s bound %s" % ((f6even,) + (evex if evex else (None,)*5)))
    t2 = 0; f2 = 0; fodd = 0
    for k in range(0, 6):
        n = 2**k
        for m in range(1, 8):
            if comb(n+m-2, m-1) > 40000: continue
            A = multisets0(n, m)
            for C in chunks(A, m):
                b = bad(C, n).sum(axis=1); t2 += len(C)
                f2 += int((b > 2*comb(m, m//2)).sum())
                if m % 2: fodd += int((b > 0).sum())
    print("statement 5 on moduli 2^k (k <= 5, m <= 7): multisets %d; more than 2C(m, m/2) bad: %d; odd m with a bad signing: %d; %.0f s" % (t2, f2, fodd, time.time()-T0))
