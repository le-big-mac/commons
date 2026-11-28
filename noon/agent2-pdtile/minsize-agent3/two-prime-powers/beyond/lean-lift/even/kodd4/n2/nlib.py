# Exact N of a (generalised) system, own code.  A system: list of values (odd primes) and list of
# element bitmasks A[i] (sizes need not be p-1 in the generalised form).  All numbers exact (Fraction).
from fractions import Fraction
from itertools import combinations
import random, sys


def popcount(x):
    return bin(x).count("1")


def comps_of(mask, adj, n):
    """connected components (as masks) of the graph adj restricted to the vertex mask"""
    out = []
    rest = mask
    while rest:
        v = (rest & -rest).bit_length() - 1
        comp = 1 << v
        stack = [v]
        while stack:
            u = stack.pop()
            nb = adj[u] & mask & ~comp
            while nb:
                w = (nb & -nb).bit_length() - 1
                nb &= nb - 1
                comp |= 1 << w
                stack.append(w)
        out.append(comp)
        rest &= ~comp
    return out


def count_values(vals, adj, n, F, sign):
    """number of different sums over the odd sets T inside F without an edge; sign[i] = +1/-1"""
    idx = [i for i in range(n) if F >> i & 1]
    seen = set()
    k = len(idx)
    for m in range(1, 1 << k):
        if popcount(m) % 2 == 0:
            continue
        T = 0
        s = 0
        ok = True
        for j in range(k):
            if m >> j & 1:
                i = idx[j]
                if adj[i] & T:
                    ok = False
                    break
                T |= 1 << i
                s += sign[i] * vals[i]
        if ok:
            seen.add(s)
    return len(seen)


def adjacency(A):
    n = len(A)
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and A[i] & A[j]:
                adj[i] |= 1 << j
    return adj


def N_exact(vals, A, use_graph=True):
    """E[number of different sums over odd sets of flat pairwise compatible primes], exactly.
    use_graph=False: all odd sets of flat primes are counted (compatibility ignored)."""
    n = len(vals)
    adj = adjacency(A)
    cadj = adj if use_graph else [0] * n
    full = (1 << n) - 1
    U = [0] * (1 << n)
    C = [None] * (1 << n)
    for F in range(1 << n):
        u = 0
        for i in range(n):
            if F >> i & 1:
                u |= A[i]
        U[F] = popcount(u)
        C[F] = comps_of(F, adj, n)
    total = Fraction(0)
    for F in range(1, 1 << n):
        cF = C[F]
        c = len(cF)
        others = full & ~F
        supers = []
        sub = others
        while True:
            supers.append(F | sub)
            if sub == 0:
                break
            sub = (sub - 1) & others
        for em in range(1 << c):
            sign = [0] * n
            for j, comp in enumerate(cF):
                s = 1 if em >> j & 1 else -1
                for i in range(n):
                    if comp >> i & 1:
                        sign[i] = s
            # probability that the flat set is exactly F with these signs
            pr = Fraction(0)
            for F2 in supers:
                ok = True
                free = 0
                for comp in C[F2]:
                    inter = comp & F
                    if inter == 0:
                        free += 1
                    else:
                        s0 = None
                        for i in range(n):
                            if inter >> i & 1:
                                if s0 is None:
                                    s0 = sign[i]
                                elif s0 != sign[i]:
                                    ok = False
                                    break
                        if not ok:
                            break
                if ok:
                    term = Fraction(2 ** free, 2 ** U[F2])
                    pr += term if popcount(F2 & ~F) % 2 == 0 else -term
            if pr:
                total += pr * count_values(vals, cadj, n, F, sign)
    return total


def N_brute(vals, A, use_graph=True):
    """the same from the definition, over all signings of the ground set (small systems only)"""
    n = len(vals)
    adj = adjacency(A)
    cadj = adj if use_graph else [0] * n
    allm = 0
    for a in A:
        allm |= a
    els = [i for i in range(allm.bit_length()) if allm >> i & 1]
    E = len(els)
    tot = 0
    for w in range(1 << E):
        plus = 0
        for j, x in enumerate(els):
            if w >> j & 1:
                plus |= 1 << x
        F = 0
        sign = [0] * n
        for i in range(n):
            if A[i] & plus == A[i]:
                F |= 1 << i
                sign[i] = 1
            elif A[i] & plus == 0:
                F |= 1 << i
                sign[i] = -1
        if F:
            tot += count_values(vals, cadj, n, F, sign)
    return Fraction(tot, 2 ** E)


def family(vals, sizes=None):
    A = []
    nxt = 0
    for i, p in enumerate(vals):
        k = (p - 1) if sizes is None else sizes[i]
        A.append(((1 << k) - 1) << nxt)
        nxt += k
    return A


def K_fam(vals, sizes=None):
    return N_exact(vals, family(vals, sizes))


def random_system(vals, rng, share=0.3, sizes=None, maxmult=None):
    """each prime takes its elements one by one: with probability `share` an element already used by
    another prime (not yet its own), otherwise a new one"""
    n = len(vals)
    A = [0] * n
    nxt = 0
    order = list(range(n))
    rng.shuffle(order)
    used = 0
    mult = {}
    for i in order:
        k = (vals[i] - 1) if sizes is None else sizes[i]
        for _ in range(k):
            cand = [x for x in range(nxt) if not (A[i] >> x & 1) and (maxmult is None or mult.get(x, 0) < maxmult)]
            if cand and rng.random() < share:
                x = rng.choice(cand)
            else:
                x = nxt
                nxt += 1
            A[i] |= 1 << x
            mult[x] = mult.get(x, 0) + 1
    return A


def free_prime(vals, A, i):
    """the system in which prime i gets a fresh set of the same size"""
    allm = 0
    for a in A:
        allm |= a
    k = popcount(A[i])
    B = list(A)
    B[i] = ((1 << k) - 1) << allm.bit_length()
    return B


if __name__ == "__main__":
    # self-check against values printed in role S's text and against the definition
    v = [3, 5]
    A = [0b11, 0b11101]  # share element 0
    print("3,5 shared:", N_exact(v, A), N_brute(v, A), "family", K_fam(v))
    v = [3, 5, 7]
    A = [0b11, 0b1111, 0b111111]  # nested
    print("3,5,7 nested:", N_exact(v, A) - K_fam(v), N_brute(v, A) - K_fam(v), "(S: -1/512)")
    v = [3, 5, 11, 13]
    print("K_fam(3,5,11,13) =", K_fam(v), "(S: 21058579/33554432)")
    A = family(v)
    # 11 and 13 share one element: move one element of 13 onto one of 11
    a11 = A[2]
    low11 = a11 & -a11
    a13 = A[3]
    low13 = a13 & -a13
    A2 = list(A)
    A2[3] = (a13 & ~low13) | low11
    d = N_exact(v, A2) - K_fam(v)
    print("3,5,11,13 with 11-13 sharing one:", d, "(S: -5/2^23 =", Fraction(-5, 2 ** 23), ")")
    rng = random.Random(1)
    bad = 0
    for t in range(300):
        v = rng.choice([[3, 5], [3, 5, 7], [3, 7], [5, 7], [3, 5, 5 + 2]])
        A = random_system(v, rng, share=rng.choice([0.2, 0.5, 0.8]))
        allm = 0
        for a in A:
            allm |= a
        if popcount(allm) > 12:
            continue
        for ug in (True, False):
            if N_exact(v, A, ug) != N_brute(v, A, ug):
                bad += 1
    # generalised sizes
    for t in range(300):
        v = rng.choice([[3, 5, 11, 13], [3, 5, 7, 11], [3, 5, 7], [5, 7, 11, 13, 17]])
        sizes = [rng.choice([1, 2, 3]) for _ in v]
        A = random_system(v, rng, share=rng.choice([0.2, 0.5, 0.8]), sizes=sizes)
        for ug in (True, False):
            if N_exact(v, A, ug) != N_brute(v, A, ug):
                bad += 1
    print("inclusion-exclusion against the definition, disagreements:", bad)
