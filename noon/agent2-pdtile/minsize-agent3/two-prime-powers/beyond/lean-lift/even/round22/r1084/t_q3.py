"""R1084, after the reports: test of Fact Q3 (three roots against three roots on a modulus prime to 6).  For each e the
value sum y^(x_i) of every multiset of at most three residues modulo e is formed exactly, as the integer vector of its
remainder modulo the cyclotomic polynomial Phi_e; ASSERTED: no two different multisets have the same value (so equal sums
of at most three roots each have equal numbers of terms and congruent multisets).  Control: for e = 9 and 15 (divisible
by 3) equal values do occur, and the program says how many."""
import itertools, sys
import numpy as np
import r1084lib as L


def phi(e):
    P = [-1] + [0] * (e - 1) + [1]          # x^e - 1, low to high
    for d in L.divisors(e):
        if d < e:
            Q = phi(d); out = [0] * (len(P) - len(Q) + 1); P = P[:]
            for k in range(len(P) - 1, len(Q) - 2, -1):
                c = P[k]; out[k - len(Q) + 1] = c
                if c:
                    for t, q in enumerate(Q): P[k - len(Q) + 1 + t] -= c * q
            assert not any(P); P = out
    return P


def values(e):
    Q = phi(e); f = len(Q) - 1; r = [0] * f; r[0] = 1; rem = []
    for b in range(e):
        rem.append(r[:]); c = r[f - 1]; r = [0] + r[:f - 1]
        if c: r = [a - c * q for a, q in zip(r, Q[:f])]
    return np.array(rem, dtype=np.int16)


for e in [5, 7, 11, 13, 17, 25, 35, 49, 55, 65, 77, 85, 91, 119, 125, 143, 175, 9, 15]:
    R = values(e); rows = [np.zeros((1, R.shape[1]), dtype=np.int16)]
    for k in (1, 2, 3):
        idx = np.array(list(itertools.combinations_with_replacement(range(e), k)))
        rows.append(sum(R[idx[:, t]] for t in range(k)))
    V = np.concatenate(rows); U = np.unique(V, axis=0)
    if e % 3:
        assert len(U) == len(V), e
        print('e = %d: %d multisets of at most three residues, %d different values: no two equal' % (e, len(V), len(U)))
    else:
        assert len(U) < len(V)
        print('control, e = %d (divisible by 3): %d multisets, only %d different values' % (e, len(V), len(U)))
print('Fact Q3 asserted for every e of the list prime to 3')
