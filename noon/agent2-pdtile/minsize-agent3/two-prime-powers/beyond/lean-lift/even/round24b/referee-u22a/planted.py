# Referee u22a: do my assertions fire?  Each test changes ONE expectation of uanal.py (or one residue of a multiset) and
# looks for the recorded failure on a multiset where the true statement holds.
import numpy as np
import ucount as U, uanal as X
rng = np.random.default_rng(7)
A595 = [35, 49, 56, 63, 70, 77, 84, 85, 91, 98, 105, 112, 126, 133, 136, 140, 147, 153, 161, 170, 187, 221]      # (6,6,4,4,2), Exc = 2
A455 = [0, 0, 0, 0, 49, 65, 98, 104, 147, 154, 196, 203, 208, 252, 259, 260, 301, 308, 312, 357, 406, 416]         # (6,4,4,4,4), eight of kind 13
A385 = [0, 14, 56, 60, 65, 107, 112, 116, 121, 163, 204, 213, 246, 250, 251, 255, 260, 302, 307, 311, 348, 353]   # N22's structures, 7714


def names(r):
    return sorted(set(f[0] for f in r['fails']))


r = X.analyse(A595, 595, rng)
print('0. untouched, Z_595:', names(r))
# 1. the form (7,17) with sum 10 taken out of the list of forms
keep = dict(X.FORMS)
X.FORMS = {k: v for k, v in keep.items() if k != (7, 17)}
print('1. form 17.7 removed from the list:', names(X.analyse(A595, 595, rng)))
X.FORMS = keep
# 2. p(s) of (6,6,4,4,2) changed
keep6 = dict(X.HEAVY6)
X.HEAVY6[(6, 6, 4, 4, 2)] = 7202
print('2. p(s) changed to 7202:', names(X.analyse(A595, 595, rng)))
X.HEAVY6.update(keep6)
# 3. the structure test of 17 switched off (says "no structure"): the clause "exactly if" and the structure clause must fail
ks = X.struct17
X.struct17 = lambda A, n: None
print('3. struct17 says None:', names(X.analyse(A595, 595, rng)))
X.struct17 = ks
# 4. the sum 20 taken out of the sums of 13.7
X.FORMS = dict(keep)
X.FORMS[(7, 13)] = {6}
print('4. sum 20 removed for 13.7, Z_455:', names(X.analyse(A455, 455, rng)))
X.FORMS = keep
# 5. the bound 8 of (C) lowered to 6 is not a parameter; instead: the identity with a wrong |A(A)| (the sum 14 removed makes the form fail)
X.FORMS = dict(keep)
X.FORMS[(7,)] = {12}
print('5. sum 14 removed for 7, Z_385:', names(X.analyse(A385, 385, rng)))
X.FORMS = keep
# 6. the counter itself: a signing known to be bad (all classes of Z_595's multiset: eta_17) must be found; and a changed residue must lose it
r0 = X.analyse(A595, 595, rng)
B = list(A595)
B[3] = (B[3] + 85) % 595      # another residue modulo 7, the same modulo 5 and 17
r1 = X.analyse(B, 595, rng)
print('6. Z_595: |Exc| =', r0['Exc'], '; with one residue modulo 7 changed: |Exc| =', r1['Exc'], ', fails', names(r1))
