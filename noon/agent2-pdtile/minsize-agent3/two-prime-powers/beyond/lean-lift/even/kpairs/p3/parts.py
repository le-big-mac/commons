"""Role P3.  The exact fractions, by part, of e1's U_1* and of W2's constant 0.0218474:
the patterns without 3 (the part that K' - 1 replaces), the patterns 3m (3 at rank 1), the allowance.
The list of patterns, base weights, formula and allowance: `sums_e1_copy.py`, copied from kwall/w2 (W2's copy of e1's sums_e1.py);
the weights w_small (e1's Lemma 3 (ii)) and w_all (W2's Theorem 2) are copied from W2's `sums_w2.py`."""
import sys, io, contextlib
sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    from sums_e1_copy import *
H5 = Fr(1025, 524288)
def Hhat(q): return H5 / 4**(q - 5)
def L3w(q, k):
    w = half**(k - 1) * Fr(1, 4**(q - 1))
    return min(w, Fr(257, 131072)) if q == 5 else w
def caseC(q, k): return L3w(q, k) + Hhat(q) * half**(k - 1)
def caseN(q, k): return half**(k - 1) * Fr(1, 4**(q - 2)) / 2 if k >= 2 else Fr(0)
def w_small(pat, G):
    d = dict(pat)
    if 3 not in d: return base(pat, G)
    if len(pat) == 2:
        q, rho = pat[1]
        if (q, rho) == (5, 1): return Fr(257, 131072)
        return half**(G - 1) * Fr(1, 4**(q - 1))
    return base(pat, G) / 2
def w_all(pat, G):
    d = dict(pat)
    if 3 not in d: return base(pat, G)
    assert d[3] == 1 and len(pat) >= 2
    if len(pat) == 2:
        q, rho = pat[1]
        return max(max(caseC(q, k), caseN(q, k)) for k in range(G, G + 6))
    return base(pat, G)
sel = [(p, G) for p, G in non3 if rk3(p) <= 1]
no3 = sum(base(p, G) for p, G in sel if rk3(p) == 0)
r1 = [(p, G) for p, G in sel if rk3(p) == 1]
r1_small = sum(w_small(p, G) for p, G in r1); r1_all = sum(w_all(p, G) for p, G in r1)
E1_FRACTION = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
W2_FRACTION = Fr(23789661603374729212873888111098347955200631, 1088903574147003083082798743781658276659200000)
assert no3 + r1_small + rest == E1_FRACTION and no3 + r1_all + rest == W2_FRACTION
print('patterns in the list without 3: %d; with 3 at rank 1 and another prime: %d' % (sum(1 for p, G in sel if rk3(p) == 0), len(r1)))
print('NO3 = %s = %.9f   (the patterns without 3, list; the part that K_same(D mod M_0) - 1 replaces)' % (no3, float(no3)))
print('R1S = %s = %.9f   (3 at rank 1, e1 Lemma 3 (ii): layers with n_1 + n_2 <= 8)' % (r1_small, float(r1_small)))
print('R1A = %s = %.9f   (3 at rank 1, W2 Theorem 2 and base weights: all even layers)' % (r1_all, float(r1_all)))
print('REST = %s = %.9f   (allowance: ALL patterns with N > 33)' % (rest, float(rest)))
print('NO3 + R1S + REST equals e1\'s U_1*: True;  NO3 + R1A + REST equals W2\'s 0.0218474: True')
print('T3S = R1S + REST = %.9f;  T3A = R1A + REST = %.9f;  NO3 + REST = %.9f' % (float(r1_small + rest), float(r1_all + rest), float(no3 + rest)))
open('parts_values.py', 'w').write('# written by parts.py: exact fractions\nNO3 = Fr(%d, %d)\nR1S = Fr(%d, %d)\nR1A = Fr(%d, %d)\nREST = Fr(%d, %d)\n'
    % (no3.numerator, no3.denominator, r1_small.numerator, r1_small.denominator, r1_all.numerator, r1_all.denominator, rest.numerator, rest.denominator))
