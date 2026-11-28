"""Referee B: what the text's PROOF gives for a decoration on a given modulus L (after the division by 3):
the same sums, but only over the patterns that a divisor of L can have (primes of L, rank of p at most the exponent of p in L),
only the primes of L in A_5, h_p only when p^2 | L, and b_3 without the terms of the deeper levels when 9 does not divide L
(then J is empty and Lemma 2 of the third text gives K_other(D mod 3) <= P(A_o)).  Exact fractions.  Each number is what
(1.1), (1.2), Lemma Q, section 4, Proposition S and section 6 prove for that modulus, so a decoration above it refutes the proof
even when it is below the constant of its shape."""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import product
from kval import prime_factors

def f(p): return Fr(1, 2 ** (p - 2))

@lru_cache(maxsize=None)
def pattern_sums(L):
    pf = sorted(prime_factors(L).items())
    out = dict(C_all=Fr(0), C_0=Fr(0), S_0=Fr(0))
    choices = [[0] + list(range(1, a + 1)) for p, a in pf]
    for ranks in product(*choices):
        pr = [(p, j) for (p, a), j in zip(pf, ranks) if j]
        if not pr:
            continue
        m = max((j - 1) * (p - 1) for p, j in pr)
        w = Fr(1, 2 ** m)
        for p, j in pr:
            w *= f(p)
        has3 = any(p == 3 for p, j in pr)
        if len(pr) >= 2:
            out['C_all'] += w
            if not has3: out['C_0'] += w
        if not has3: out['S_0'] += w
    return out

@lru_cache(maxsize=None)
def rbound(shape, L):
    pf = prime_factors(L)
    ps = sorted(pf)
    P = pattern_sums(L)
    p5 = [p for p in ps if p >= 5]
    A5 = sum((f(p) for p in p5), Fr(0))
    if shape == 'N':
        assert L % 3
        return A5 + P['C_all']
    a3 = pf[3]
    if shape == 'S11':
        H = sum((Fr(1, 2) / 4 ** (p - 2) / (2 ** (p - 1) - 1) for p in p5 if pf[p] >= 2), Fr(0))
        corr = Fr(1, 2) * sum((f(p) * f(q) for i, p in enumerate(p5) for q in p5[i + 1:]), Fr(0))
        return Fr(1, 2) + A5 + H + P['C_0'] - corr
    if shape == 'S1n':
        return Fr(3, 8) + A5 + P['C_0'] + P['S_0'] / 2
    if a3 >= 2:
        b3 = {'OO': Fr(53, 144), 'M0': Fr(7, 18), 'M2': Fr(7, 36), 'E0': Fr(1, 4), 'EE': Fr(1, 8)}[shape]
    else:
        b3 = {'OO': Fr(5, 16), 'M0': Fr(0), 'M2': Fr(0), 'E0': Fr(0), 'EE': Fr(0)}[shape]
    if shape == 'M0':
        pr = Fr(1)
        for p in p5: pr *= 1 + f(p)
        return b3 + A5 + P['C_all'] - (pr - 1) / 4
    return b3 + A5 + P['C_all']

if __name__ == '__main__':
    for L in (15, 35, 45, 75, 105, 135, 175, 225, 315, 385, 1155, 1575, 3465, 5775):
        row = []
        for s in ('N', 'S11', 'S1n', 'OO', 'M0', 'M2', 'E0', 'EE'):
            if (s == 'N') != (L % 3 != 0):
                continue
            b = rbound(s, L)
            row.append(f"{s} {float(b):.6f}")
        print(L, '  '.join(row))
    print('S11 on Z_1155 exactly:', rbound('S11', 1155), ' on Z_105:', rbound('S11', 105), ' on Z_15:', rbound('S11', 15))
