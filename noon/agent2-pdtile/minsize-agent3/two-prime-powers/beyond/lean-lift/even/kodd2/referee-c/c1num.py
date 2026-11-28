# Referee's own recomputation of the numbers of C1, C2 (c), C3. Exact integers / Fractions.
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import sys
getcontext().prec = 60

def primes_upto(n, lo=3):
    return [p for p in range(lo, n+1) if all(p % q for q in range(2, int(p**0.5)+1))]

def dec(fr, places=30, mode='floor'):
    # exact decimal string, truncated toward -inf (floor) or +inf (ceil)
    num, den = fr.numerator, fr.denominator
    s = 10**places
    q = (num*s)//den if mode == 'floor' else -((-num*s)//den)
    sgn = '-' if q < 0 else ''
    q = abs(q)
    return sgn + str(q//s) + '.' + str(q % s).zfill(places)

def f(p): return Fr(1, 2**(p-2))

def K_family(P):
    """returns (K_other, K_same) of D_P by formula C1(a), exact; DFS over subsets F carrying the
    bitmask of subset sums and the integer weight prod_{p not in F}(2^(p-2)-1)."""
    P = sorted(P)
    den = 2**sum(p-2 for p in P)
    tot = 0    # sum over nonempty F of weight*sigma(F)
    w_empty = 1
    for p in P: w_empty *= (2**(p-2)-1)
    stack = [(0, 1, 1)]   # (index, mask, weight)
    n = len(P)
    while stack:
        i, mask, w = stack.pop()
        if i == n:
            tot += w*bin(mask).count('1')
            continue
        p = P[i]
        stack.append((i+1, mask, w*(2**(p-2)-1)))
        stack.append((i+1, mask | (mask << p), w))
    tot -= w_empty  # remove F = empty (sigma = 1)
    return Fr(tot, 2*den), Fr(w_empty, den) + Fr(tot, 2*den)

if __name__ == '__main__':
    for P in (7, 11, 13, 17, 23, 31, 43, 53, 61, 67, 71, 73):
        ps = primes_upto(P)
        ko, ks = K_family(ps)
        tail = Fr(14, 3)/2**P
        print(f"P={P:3d} primes={len(ps):2d} K_P floor={dec(ko,30)}  K_P+(14/3)2^-P ceil={dec(ko+tail,30,'ceil')}  tail={float(tail):.4e} K_same={dec(ks,12)}")
        if P <= 13: print("     exact K_other =", ko, " K_same =", ks)
    # no-coincidence value and U_inf, with P = 61 and with P = 73
    for P in (61, 73):
        ps3 = primes_upto(P); ps5 = [p for p in ps3 if p >= 5]
        T = Fr(4, 3)/2**P
        X3 = Fr(1); Y3 = Fr(1)
        for p in ps3: X3 *= 1+f(p); Y3 *= 1-f(p)
        lo = (X3 - Y3)/2; hi = (X3*(1+2*T) - Y3*(1-T))/2
        print(f"P={P}: no-coincidence value in [{dec(lo,26)}, {dec(hi,26,'ceil')}]")
        X5 = Fr(1)
        for p in ps5: X5 *= 1+f(p)
        A5 = sum(f(p) for p in ps5)
        e2 = sum(f(p)*f(q) for i, p in enumerate(ps5) for q in ps5[i+1:])
        Ulo = Fr(1, 2) + X5 - 1 - (e2 + A5*T + T*T/2)/2
        Uhi = Fr(1, 2) + X5*(1+2*T) - 1 - e2/2
        print(f"P={P}: U_inf in [{dec(Ulo,26)}, {dec(Uhi,26,'ceil')}]   X5={dec(X5,12)} A5={dec(A5,12)} corr_S>={dec(e2/2,12)}")
        ko, _ = K_family(ps3); tail = Fr(14, 3)/2**P
        print(f"P={P}: U_inf - c* in [{float(Ulo-(ko+tail)):.12e}, {float(Uhi-ko):.12e}]  exact dec lo {dec(Ulo-(ko+tail),24)} hi {dec(Uhi-ko,24,'ceil')}")
        print(f"P={P}: loss by coincidences in [{float(lo-(ko+tail)):.9e}, {float(hi-ko):.9e}]")
        print(f"P={P}: U_inf - no-coincidence in [{float(Ulo-hi):.6e}, {float(Uhi-lo):.6e}]")
        print(f"P={P}: U_inf - 2^-23 < {dec(Uhi - Fr(1,2**23), 15, 'ceil')}")
    # X3 bound
    X = Fr(1)
    for p in primes_upto(199): X *= 1+f(p)
    print("prod_{3<=p<=199}(1+f_p) =", dec(X, 12))
    # U(Q) and the family for small Q
    def U(Q):
        X = Fr(1)
        for p in Q: X *= 1+f(p)
        e2 = sum(f(p)*f(q) for i, p in enumerate(Q) for q in Q[i+1:])
        return Fr(1, 2) + X - 1 - Fr(e2)/2
    for Q in ([5], [7], [11], [5, 7], [5, 11], [5, 13], [7, 11], [5, 7, 11], [5, 7, 13], [5, 11, 13], [5, 7, 11, 13]):
        ko, ks = K_family([3]+Q)
        print("Q =", Q, " U(Q) =", U(Q), " family =", ko, " equal" if U(Q) == ko else f" U - family = {float(U(Q)-ko):.4e}")
