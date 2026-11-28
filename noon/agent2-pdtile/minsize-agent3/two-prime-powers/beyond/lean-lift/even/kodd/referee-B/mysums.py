"""Referee B: the sums of section 7 again, by two routes of my own.
A pattern: a finite nonempty set of odd primes with a rank j_p >= 1 each; m = max_p (j_p - 1)(p - 1) (= G - 1);
weight omega = 2^-(m + sum_p (p - 2)), a power of 2 with exponent E.
Route 1 (a list): depth-first list of ALL patterns with E <= EMAX, counted by exponent in integers, by kind
   (with/without 3; one prime / two or more; G = 1).  E only grows when a prime is added or a rank raised, so the list
   with E <= EMAX is complete, and sum N_E 2^-E is an exact lower bound of each sum.
Route 2 (layers): 2^-m = (3/4) sum_{k >= m/2} 4^-k, so sum omega = (3/4) sum_{k >= 0} 4^-k * A_k, where
   A_k = sum over patterns with m <= 2k of prod f_p = prod_p (1 + (1 + floor(2k/(p-1))) f_p) - 1.
   Truncated at primes <= PM and k <= KM; upper bound with my own allowances (below).
"""
import sys
from fractions import Fraction as Fr

def primes(lo, hi):
    return [p for p in range(lo, hi + 1) if p % 2 and all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]

def route1(EMAX):
    ps = primes(3, EMAX + 2)
    # N[kind][E]; kinds: all, no3, comp (two primes or more), comp_no3, g1_3S (contains 3, another prime, m = 0)
    N = {k: [0] * (EMAX + 1) for k in ('all', 'no3', 'comp', 'comp_no3', 'g1_3S', 'pp3', 'pp5')}
    cnt = 0
    def rec(i, m, s, has3, npr):
        nonlocal cnt
        if npr:
            E = m + s
            cnt += 1
            N['all'][E] += 1
            if not has3: N['no3'][E] += 1
            if npr >= 2:
                N['comp'][E] += 1
                if not has3: N['comp_no3'][E] += 1
                if has3 and m == 0: N['g1_3S'][E] += 1
            else:
                N['pp3' if has3 else 'pp5'][E] += 1
        for i2 in range(i, len(ps)):
            p = ps[i2]
            if m + s + p - 2 > EMAX:
                break
            j = 1
            while True:
                m2 = max(m, (j - 1) * (p - 1))
                if m2 + s + p - 2 > EMAX:
                    break
                rec(i2 + 1, m2, s + p - 2, has3 or p == 3, npr + 1)
                j += 1
    rec(0, 0, 0, False, 0)
    S = {k: sum(Fr(n, 2 ** E) for E, n in enumerate(v)) for k, v in N.items()}
    return cnt, S

def route2(Q, PM, KM, extra_primes=True):
    """upper bound for the sum of omega over the patterns with primes in Q (Q: the primes <= PM of the family; the primes
    above PM belong to the family too when extra_primes).  Allowances:
    primes > PM: each factor 1 + J f_p with J <= 2k + 1, sum_{p > PM} f_p <= sum over odd n >= PM + 2 of 2^-(n-2) = (4/3) 2^-PM =: t;
        prod <= exp((2k+1) t) <= 1 + 2 (2k+1) t  (as (2k+1) t <= 1).
    k > KM: with U_k = A_k + 1, U_(k+1) <= U_k * prod_p (1 + f_p) (J grows by at most 1), prod_p (1 + f_p) <= 7/4 checked below;
        so sum_{k > KM} (3/4) 4^-k A_k <= (3/4) 4^-KM U_KM * sum_{i >= 1} (7/16)^i = (3/4) 4^-KM U_KM (7/9)."""
    t = Fr(4, 3) / 2 ** PM
    tot = Fr(0)
    U = None
    for k in range(KM + 1):
        U = Fr(1)
        for p in Q:
            U *= 1 + (1 + (2 * k) // (p - 1)) * Fr(1, 2 ** (p - 2))
        if extra_primes:
            assert (2 * k + 1) * t <= 1
            U *= 1 + 2 * (2 * k + 1) * t
        tot += Fr(3, 4) / 4 ** k * (U - 1)
    tail = Fr(3, 4) / 4 ** KM * U * Fr(7, 9)
    return tot + tail, tail

def up(x, nd=9):
    s = 10 ** nd
    return f"{(-((-x.numerator * s) // x.denominator)) / s:.{nd}f}"
def dn(x, nd=9):
    s = 10 ** nd
    return f"{((x.numerator * s) // x.denominator) / s:.{nd}f}"

if __name__ == '__main__':
    EMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 34
    PM, KM = 251, 200
    # prod over all odd primes of (1 + f_p) < 7/4:
    pr = Fr(1)
    for p in primes(3, PM): pr *= 1 + Fr(1, 2 ** (p - 2))
    pr_up = pr * (1 + 2 * Fr(4, 3) / 2 ** PM)
    assert pr_up < Fr(7, 4)
    print("prod_p (1 + f_p) <", up(pr_up), "< 7/4")
    P3 = primes(3, PM); P5 = primes(5, PM)
    Tall, tail = route2(P3, PM, KM)
    S0, tail0 = route2(P5, PM, KM)
    print("tails:", float(tail), float(tail0))
    # prime power patterns: sum_j omega(p^j) = f_p / (1 - 2^-(p-1)); lower bounds from the primes <= PM
    pp5_lo = sum(Fr(1, 2 ** (p - 2)) / (1 - Fr(1, 2 ** (p - 1))) for p in P5)
    A5_up = sum(Fr(1, 2 ** (p - 2)) for p in P5) + Fr(4, 3) / 2 ** PM
    C_all = Tall - Fr(2, 3) - pp5_lo
    C0 = S0 - pp5_lo
    prod5 = Fr(1)
    for p in P5: prod5 *= 1 + Fr(1, 2 ** (p - 2))
    corrM0_lo = (prod5 - 1) / 4
    print("route 2 (upper): all", up(Tall), " not powers of 3", up(Tall - Fr(2, 3)), " S_0", up(S0), " A_5", up(A5_up),
          " C_all", up(C_all), " C_0", up(C0), " corr_M0 (lower)", dn(corrM0_lo))
    cnt, S = route1(EMAX)
    print(f"route 1: {cnt} patterns with exponent E <= {EMAX} (complete list); exact lower bounds:")
    print("   all", dn(S['all']), " S_0", dn(S['no3']), " C_all", dn(S['comp']), " C_0", dn(S['comp_no3']),
          " prime powers of 3", dn(S['pp3']), " prime powers p >= 5", dn(S['pp5']),
          " patterns 3*S with G = 1:", dn(S['g1_3S']), " half of it (corr_M0, lower):", dn(S['g1_3S'] / 2))
    print("   route 2 minus route 1: all %.3e, S_0 %.3e, C_all %.3e, C_0 %.3e" % (
        float(Tall - S['all']), float(S0 - S['no3']), float(C_all - S['comp']), float(C0 - S['comp_no3'])))
    b3 = {'S1n': Fr(3, 8), 'OO': Fr(53, 144), 'M0': Fr(7, 18), 'M2': Fr(7, 36), 'E0': Fr(1, 4), 'EE': Fr(1, 8)}
    sh = {
        'N': A5_up + C0,
        'S1n': b3['S1n'] + A5_up + C0 + S0 / 2,
        'OO': b3['OO'] + A5_up + C_all,
        'M0': b3['M0'] + A5_up + C_all - corrM0_lo,
        'M2': b3['M2'] + A5_up + C_all,
        'E0': b3['E0'] + A5_up + C_all,
        'EE': b3['EE'] + A5_up + C_all,
    }
    text = {'N': '0.163462', 'S1n': '0.624608', 'OO': '0.656564', 'M0': '0.636638', 'M2': '0.482953', 'E0': '0.538508', 'EE': '0.413508'}
    for k, v in sh.items():
        print(f"   shape {k}: upper {up(v, 9)}  rounded up to six places {up(v, 6)}  text {text[k]}  {'same' if up(v, 6) == text[k] else 'DIFFERENT'}")
    X = Fr(661842562, 10 ** 9)
    print("   rooms below 0.661842562: OO", dn(X - sh['OO'], 6), " M0", dn(X - sh['M0'], 6))
    print("   (M0) without the correction:", up(b3['M0'] + A5_up + C_all, 6), "; (S1n) by (1.3):", up(b3['S1n'] + A5_up + C_all, 6),
          "; 1/2 + not powers of 3:", up(Fr(1, 2) + Tall - Fr(2, 3), 6))
    # the remark on the room at the end of section 6
    print("   (OO) room / (1/9) =", float((X - sh['OO']) * 9), "; (M0) room * 3 =", float((X - sh['M0']) * 3), " 7/6 + that =", float(Fr(7, 6) + (X - sh['M0']) * 3))
