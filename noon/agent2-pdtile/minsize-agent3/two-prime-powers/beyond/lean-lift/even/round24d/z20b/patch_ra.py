"""one-off edit after the referees' reports: t_a3.py and t_a3d.py take the check from a4lib.py (clause (i) only for k < i;
(ii) piece by piece with k > i, level k live, eta|V bad at m, and the congruences modulo m), and lift about four in ten
of their multisets one level of 5 up (i = 2); docstrings mended"""
import re
s = open('t_a3.py').read()
a = s.index('def struct('); b = s.index('def make():')
s = s[:a] + 'from a4lib import *\n\n' + s[b:]
old = "    return [val(t) for t in T], n, style\n"
new = "    U = [val(t) for t in T]\n    if n in (175, 875, 1225, 1925) and rng.random() < 0.4:\n        U, n = lift(U, n); return U, n, style, 2\n    return U, n, style, 1\n"
assert old in s; s = s.replace(old, new)
a = s.index("tot = dict(Np=0")
s = s[:a] + '''tot = dict(Np=0, E=0, a=0, b=0, c=0, fail=0, one=0, two=0); done = 0; nfail = 0; bysize = {}; lifted = 0
while done < NUM:
    got = make()
    if got is None: continue
    U, n, style, lev = got
    c = check4(U, n, lev, SIG); done += 1; lifted += lev == 2
    for k in tot: tot[k] += c[k]
    bysize[len(U)] = bysize.get(len(U), 0) + 1
    if c['fail']:
        nfail += 1
        if nfail <= 3: print('FAIL', sorted(U), 'on Z_%d' % n, 'i =', lev, c, flush=True)
print('seed %d%s: %d sub-multisets U (by size: %s; with i = 2: %d); signings of N\\'(U): %d; of the kind E: %d; pairs (signing, divisor 5^k m): %d with k < i, %d with k >= i; pairs (signing, structure) met: (a) %d, (b) %d, (c) %d; failures: %d in %d multisets'
      % (seed, ' CONTROL' if CONTROL else '', done, sorted(bysize.items()), lifted, tot['Np'], tot['E'], tot['one'], tot['two'], tot['a'], tot['b'], tot['c'], tot['fail'], nfail))
if not CONTROL: assert tot['fail'] == 0
'''
a = s.index('r"""'); b = s.index('"""', a + 4) + 3
s = s[:a] + '''r"""Z20b, test of Statement 4 (Lemma A10: an even sub-multiset that misses a class, with ONE class of at most ten).
B: the class 0 modulo 5 is D (at most ten elements), the classes 1, 2, 3 have at most four elements, the class 4 is not met
(i = 1); about four in ten of the multisets are then lifted one level of 5 up (all in one class modulo 5, the old classes
modulo 5 become classes modulo 25: i = 2), so that a divisor 5^k m with k < i occurs.
U: an even number (10 to 16) of elements of B.  Modulus prime to 3: 175, 875, 1225, 1925 or 6125, or five times one of the first four.
For EVERY signing eta of U with sum != 0 and EVERY divisor 5^k m (k >= 1, 5 not dividing m) at which eta is bad
(all 2^|U| signings, exact) the program ASSERTS what a4lib.py says: for k < i clause (i) (bad at m, m > 1); for k >= i
clause (ii) at this k piece by piece, with the congruences modulo m added after the reports.
Also ASSERTED: every signing of N'(U) that is bad at no e > 1 prime to 5 has (ii) for some k (so N'(U) = E(U) if |U n D| < 10).
Control (argument 'control'): D has twelve elements, or U meets the class 4; nothing is asserted there, the failures are printed.
usage: t_a3.py SEED NUMBER [control]"""''' + s[b:]
open('t_a3.py', 'w').write(s)

s = open('t_a3d.py').read()
a = s.index('def struct('); b = s.index('def make():')
s = s[:a] + 'from a4lib import *\n' + s[b:]
old = "    return U, n, tuple(sorted(comp, reverse=True))\n"
assert old in s
s = s.replace(old, "    lev = 1\n    if rng.random() < 0.4: U, n = lift(U, n); lev = 2\n    return U, n, tuple(sorted(comp, reverse=True)), lev\n")
a = s.index("tot = dict(Np=0")
s = s[:a] + '''tot = dict(Np=0, E=0, a=0, b=0, c=0, fail=0, one=0, two=0); withN = 0; comps = set(); bysize = {}; lifted = 0
for it in range(NUM):
    U, n, comp, lev = make(); c = check4(U, n, lev, SIG); lifted += lev == 2
    for k in tot: tot[k] += c[k]
    if c['Np']: withN += 1; comps.add(comp)
    bysize[len(U)] = bysize.get(len(U), 0) + 1
    assert c['fail'] == 0, (U, n, lev, c)
print('seed %d: %d sub-multisets (by size: %s; with i = 2: %d); with N\\'(U) not empty: %d; signings of N\\'(U): %d; of the kind E: %d; pairs (signing, divisor 5^k m): %d with k < i, %d with k >= i; pairs (signing, structure) met: (a) %d, (b) %d, (c) %d; lists of sizes of D one level above i among those with N\\'(U) not empty: %s; no failure (asserted)'
      % (seed, NUM, sorted(bysize.items()), lifted, withN, tot['Np'], tot['E'], tot['one'], tot['two'], tot['a'], tot['b'], tot['c'], sorted(comps, reverse=True)))
'''
old = "For EVERY signing eta of U with sum != 0 and EVERY divisor 5^k m (k >= 1) at which it is bad, ASSERTED as in t_a3.py:\nbad at m, or the structure (ii) of Statement 4 at this k; and every signing of N'(U) bad at no e > 1 prime to 5 has (ii)."
assert old in s
s = s.replace(old, "About four in ten of the multisets are lifted one level of 5 up (i = 2).\nFor EVERY signing eta of U with sum != 0 and EVERY divisor 5^k m (k >= 1) at which it is bad, ASSERTED as in t_a3.py\n(a4lib.py): clause (i) for k < i, clause (ii) at this k for k >= i; and every signing of N'(U) bad at no e > 1 prime to 5 has (ii).")
open('t_a3d.py', 'w').write(s)
