"""After the referees' reports: checks of the points that the referees offered, with my own library.
(1) referee A1: in the new case of Lemma 3 (A > 0, k = 1, hypothesis) EVERY n_t >= 3; on decorations of atarget.gen('c3s'), ('c3d'), ('c3').
(2) referee A1's example for the 3/4; referee A2's examples (19/32 on Z_75; 337/512 on Z_735; the one with R nonempty on Z_735).
usage: acheck_ref.py seconds"""
import sys, time
from math import gcd
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
from alib import Dec, divisors, pfac, vp, live_levels
import atarget
secs = float(sys.argv[1]); t0 = time.time()
def f(p): return Fr(1, 2**(p - 2))
def parts(M, mult, b1, b2, p):
    E = Dec(M, mult); r = E.r; M2 = gcd(M, (b1 - b2) % M)
    ms = dict(E.mult); ms[b2 % M] -= 1; mstar = Counter()
    for x, n in ms.items():
        if n > 0: mstar[x % M2] += n
    S = Dec(M2, dict(mstar)); b = vp(M, p); c = vp(M2, p)
    live, k = live_levels(E.mult, p, b)
    Op = E.K(False, [p**i for i in range(0, b + 1)])
    Bs = sum(S.prob(S.new_at(p**i) & S.par(p**i, True)) for i in range(1, c + 1))
    return E, S, M2, live, k, Op + Bs / 2
# (2) the examples
E, S, M2, live, k, part = parts(25, {1: 3, 2: 1, 3: 1, 4: 1}, 1, 1, 5)
print("A1's example {1,1,1,2,3,4} on Z_25, the two copies of 1 marked: part_5 =", part, "; (3/4) f_5 =", Fr(3, 4) * f(5), "; equal:", part == Fr(3, 4) * f(5), flush=True)
d = Dec(75, dict(Counter([0, 3, 3, 3, 25, 27, 50, 51, 54])))
print("A2's example [0, 3, 3, 3, 25, 27, 50, 51, 54] on Z_75: K_other =", d.K(False), "; SQ({5}) - f_5/4 =", Fr(5, 8) - f(5) / 4, flush=True)
d = Dec(735, dict(Counter([150, 231, 240, 270, 285, 294, 330, 350, 357, 420, 595, 693, 720])))
print("A2's example of 13 elements on Z_735: K_other =", d.K(False), "; 337/512:", d.K(False) == Fr(337, 512), flush=True)
# (1) every n_t >= 3 in the new case
rng = np.random.default_rng(91); st = Counter()
jobs = [('c3s', 75, 5), ('c3d', 75, 5), ('c3s', 25, 5), ('c3s', 147, 7), ('c3', 75, 5)]
while time.time() - t0 < secs:
    kind, M, p = jobs[st['n'] % len(jobs)]; st['n'] += 1
    mult, b1, b2 = atarget.gen(kind, M, p, rng, 140000)
    E, S, M2, live, k, part = parts(M, mult, b1, b2, p)
    if not live: continue
    i1 = live[0]; r = E.r
    A = E.prob(E.new_at(p**i1) & E.par(p**i1, False))
    if A == 0 or k[i1] != 1: continue
    HE = any(E.exists(e).any() for e in divisors(M) if e % p**(i1 + 1) == 0)
    HS = any(S.exists(e).any() for e in divisors(M2) if e % p**(i1 + 1) == 0)
    if not (HE or HS): continue
    nt = [sum(n for x, n in E.mult.items() if x % p**i1 == t * p**(i1 - 1)) for t in range(1, p)]
    st[f'new case on Z_{M}'] += 1; st['new case, through D* only'] += (HS and not HE)
    if min(nt) < 3 or any(n % 2 == 0 for n in nt): st['FAIL'] += 1; print("FAIL", M, sorted(E.mult.items()), b1, b2, nt, flush=True)
print(f"every n_t >= 3 (and odd) in the new case of Lemma 3; {time.time()-t0:.0f} s:", sorted(st.items()), "; failures:", st['FAIL'], flush=True)
d = Dec(735, dict(Counter([15, 15, 30, 30, 45, 45, 60, 60, 105, 147, 210, 245, 294, 315, 420, 441, 490, 510, 510, 525, 588, 630, 705, 705])))
print("A2's example of 24 elements with R nonempty on Z_735: K_other =", d.K(False), "; 20507/32768:", d.K(False) == Fr(20507, 32768), flush=True)
