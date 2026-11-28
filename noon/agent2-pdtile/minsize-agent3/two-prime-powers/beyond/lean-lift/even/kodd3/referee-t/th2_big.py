# Theorem 2 (iii), the root case (b) of its proof, by exact counts of signings (mask method): five or six primes from 5 on.
# The 5-line l through the place 0 has an EVEN coefficient; every point of l other than 0 carries one further line
# (7, 11, 13, 17); with six primes the place 0 carries the 19-line, so that ALL five points of l are multiple.
# Patterns: at each multiple point z_k != 0 the multiplicity n_k in 0..3 (0 = removed), on the simple points of its
# child line the constant multiplicity m_k in {1, 2}; (six primes) on the 19-line m in {1, 2}.
import sys, itertools
from fractions import Fraction as Fr
from th2_lib import *
import th2_lib
th2_lib.SPARSE = True   # the value test on sparse masks (same test; compared with the dense one on the five primes)
ps_ = [int(x) for x in sys.argv[1].split(",")]
g = 1
for p in ps_: g *= p
zz = Z(g); n = zz.n; ps = zz.ps; cache = {}; half = zz.prodf / 2
class ZZ: pass
zero = tuple([0] * n)
def e(i, x=1): return tuple(x if j == i else 0 for j in range(n))
# fast coordinates -> residue (CRT) without the big table
zpts = [e(0, k) for k in range(1, 5)]
children = [[tuple((k if j == 0 else (x if j == k else 0)) for j in range(n)) for x in range(1, ps[k])] for k in range(1, 5)]
zline = [e(5, x) for x in range(1, ps[5])] if n == 6 else None
N = 0; fails = []; bw = (Fr(0), None); bn3 = (Fr(0), None); cases = {}; nmasks = 0
opts0 = (1, 2) if n == 6 else (None,)
for m0 in opts0:
  for nk in itertools.product(range(0, 4), repeat=4):
    for mk in itertools.product((1, 2), repeat=4):
        places = []; mult = []
        for k in range(4):
            if nk[k]: places.append(zz.back[zpts[k]]); mult.append(nk[k])
        for k in range(4):
            for z in children[k]: places.append(zz.back[z]); mult.append(mk[k])
        if m0:
            for z in zline: places.append(zz.back[z]); mult.append(m0)
        # parities: child k has parity mk[k]; l has parity u0 with u0 + mk[k] = nk[k] (mod 2) for every k
        par = set((nk[k] - mk[k]) % 2 for k in range(4))
        cn, cw, tot, masks = shares(zz, places, mult, cache, want_masks=True)
        N += 1; nmasks += len(masks)
        pn = Fr(cn, tot); pw = Fr(cw, tot)
        if len(par) > 1:
            case = "no parity vector"
            if cn: fails.append(("new value without parity vector", nk, mk, m0))
        else:
            u = [min(par)] + [mk[k] % 2 for k in range(4)] + ([m0 % 2] if m0 else [])
            ne = n - sum(u)
            case = ("root even, " if u[0] == 0 else "root odd, ") + "%d even" % ne
            if ne % 2 == 0 and cw: fails.append(("even number of even u but wrong parity", nk, mk, m0))
            if ne % 2 == 1 and cw != cn: fails.append(("odd number of even u but right parity", nk, mk, m0))
            if ne >= 1:
                if pn > bn3[0]: bn3 = (pn, (nk, mk, m0))
                if pn > half: fails.append(("(iii) FAILS", nk, mk, m0, str(pn / zz.prodf)))
        cases[case] = cases.get(case, 0) + 1
        if pw > half: fails.append(("THEOREM 2 FAILS", nk, mk, m0, str(pw / zz.prodf)))
        if pn > zz.prodf: fails.append(("Lemma C fails", nk, mk, m0))
        if pw > bw[0]: bw = (pw, (nk, mk, m0))
print("Z_%d (primes %s): the 5-line through 0 with a further line at each of its four other points%s; %d decorations (n_k in 0..3 at the four points, m_k in {1, 2} on the child lines%s), by case %s" % (g, ps, ", and the 19-line through 0 (all five points multiple)" if n == 6 else " (0 simple on it)", N, ", m in {1, 2} on the 19-line" if n == 6 else "", dict(sorted(cases.items()))))
print("  failures: %d %s" % (len(fails), fails[:4]))
print("  masks with a new value: %d" % nmasks)
print("  largest P(new at g, v != r + n mod 2)/prod f = %s = %.6f at (n_k, m_k, m_0) = %s" % (bw[0] / zz.prodf, float(bw[0] / zz.prodf), bw[1]))
print("  largest P(new at g)/prod f with some u_p even (case (iii), claimed <= 1/2; root case (b) claims 27/64 when the 5-line is even) = %s = %.6f at %s" % (bn3[0] / zz.prodf, float(bn3[0] / zz.prodf), bn3[1]))
