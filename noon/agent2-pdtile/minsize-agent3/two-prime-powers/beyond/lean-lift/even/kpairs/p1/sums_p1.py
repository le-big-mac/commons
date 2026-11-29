"""What Theorem 1 (the powers of q add less than kappa_q) changes in the sums of the first text and of E1.
sums_e1_copy.py is a copy of keven/e1/sums_e1.py (the list of patterns with N <= 33, the base weights, the rest);
w_small is copied from keven/e1/sums_small.py.  Exact fractions."""
import sys, io, contextlib
sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    from sums_e1_copy import *
def w_small(pat, G):
    d = dict(pat)
    if 3 not in d: return base(pat, G)
    assert d[3] == 1 and len(pat) >= 2
    if len(pat) == 2:
        q, rho = pat[1]
        if (q, rho) == (5, 1): return Fr(257, 131072)
        return half**(G - 1) * Fr(1, 4**(q - 1))
    return base(pat, G) / 2
def kappa(p): return Fr(2, 4 ** (p - 1)) / (1 - Fr(1, 2 ** (p - 1)))
sel = [(p, G) for p, G in non3 if rk3(p) <= 1]
no3 = [(p, G) for p, G in sel if rk3(p) == 0]
r1 = [(p, G) for p, G in sel if rk3(p) == 1]
S_no3 = sum(w_small(p, G) for p, G in no3); S_r1 = sum(w_small(p, G) for p, G in r1)
U = S_no3 + S_r1 + rest
print("E1's numbers again: patterns without 3 (list) %.6f; 3 at rank 1 (list) %.6f; rest < %s; U_1* = %.12f; (4/3)(1/8+U_1*) = %.12f" % (float(S_no3), float(S_r1), up(rest, 7), float(U), float(Fr(4, 3) * (Fr(1, 8) + U))))
pp = [(p, G) for p, G in no3 if len(p) == 1]
qs = sorted(set(p[0][0] for p, G in pp))
print("prime-power patterns without 3 in the list: %d, of the primes %s" % (len(pp), qs))
tot_old = Fr(0); tot_new = Fr(0)
for q in qs:
    old = sum(w_small(p, G) for p, G in pp if p[0][0] == q)
    n = sum(1 for p, G in pp if p[0][0] == q)
    tot_old += old; tot_new += kappa(q)
    if q <= 13: print("   q = %2d: %d patterns in the list, weights %s = %.9f; kappa_q = %s = %.9f" % (q, n, old, float(old), kappa(q), float(kappa(q))))
delta = tot_old - tot_new
print("sum of the listed prime-power weights (primes %d..%d): %.9f; sum of kappa_q over the same primes: %.9f; delta = %s = %.9f" % (qs[0], qs[-1], float(tot_old), float(tot_new), delta, float(delta)))
comp = S_no3 - tot_old
print("patterns without 3 with two primes or more (list): %s = %.9f" % (comp, float(comp)))
Kp = comp + tot_new + rest
print("K' - 1 < (two primes or more, list) + sum kappa_q (q = 5..%d) + rest = %.9f  (rounded up: %s);  before: %.9f (rounded up %s)" % (qs[-1], float(Kp), up(Kp), float(S_no3 + rest), up(S_no3 + rest)))
U2 = U - delta
k2 = Fr(4, 3) * (Fr(1, 8) + U2)
print("U_1** = U_1* - delta = %.12f (rounded up %s; exact %s)" % (float(U2), up(U2, 7), U2))
print("fixed point of two pairs with U_1**: (4/3)(1/8 + U_1**) = %.12f (rounded up %s); 1 + it < %s" % (float(k2), up(k2), up(1 + k2)))
print("small layers at that fixed point: (2,4): 1/8 + U_1** + (3/16) k = %.6f; (4,4): 17/128 + U_1** + (9/64) k = %.6f; both below k: %s"
      % (float(Fr(1, 8) + U2 + Fr(3, 16) * k2), float(Fr(17, 128) + U2 + Fr(9, 64) * k2), Fr(1, 8) + U2 + Fr(3, 16) * k2 < k2 and Fr(17, 128) + U2 + Fr(9, 64) * k2 < k2))
# the rows of the wall table at kappa_p: largest min(R, P) over the rows other than (2, 2)
import re
rows = []
for line in open("/home/agent3/lean/lift-check/even/kwall/mine/combine_all.rows.out"):
    m = re.match(r"\s*(\(.*?\))\s+t1 (\S+) U (\S+) c1c2 (\S+) g (\S+) Phi (\S+)\s+R (\S+)\s+P (\S+)", line)
    if m: rows.append((m.group(1), float(m.group(7)), float(m.group(8)), float(m.group(4)) + float(m.group(5))))
others = [(min(R, Pv), lab) for lab, R, Pv, sl in rows if lab != "(2, 2)"]
print("wall table: %d rows read; largest min(R, P) at kappa_p over the rows other than (2, 2): %s; largest slope %.6f; new fixed point above it: %s"
      % (len(rows), max(others), max(sl for _, _, _, sl in rows), float(k2) > max(others)[0] + 1e-6))
