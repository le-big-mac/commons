# Theorem 2 on the places "two parallel lines A1, A2 (direction a) joined by a crossing line C (direction b)", for
# three primes with a line E of the third direction attached at any point: NOT trees (a direction is repeated).
# This is the shape of the known equality cases for two primes (base text's Lemma Y on Z_15, Road B's 1/8 on Z_35).
# Every position of the place 0 on the structure, every attachment point of E (up to the obvious symmetry),
# multiplicity 1..Ms constant on the simple points of each line, 0..Mm at each point on two lines or more
# (0 = removed).  Exact numbers of signings by the mask method of th2_lib.
# usage: th2_par.py g Ms Mm
import sys, itertools
from fractions import Fraction as Fr
from th2_lib import *
g = int(sys.argv[1]); Ms = int(sys.argv[2]); Mm = int(sys.argv[3])
zz = Z(g); n = zz.n; ps = zz.ps; half = zz.prodf / 2; has3 = 3 in ps
zero = tuple([0] * n)
def e(i, x=1): return tuple(x if j == i else 0 for j in range(n))
def add(a, b): return tuple((x + y) % p for x, y, p in zip(a, b, ps))
def sub(a, b): return tuple((x - y) % p for x, y, p in zip(a, b, ps))
N = 0; fails = []; best = (Fr(0), None, None); besteq = 0; bestnew = (Fr(0), None); cache = {}; seen = set(); structures = 0
for a in range(n):
    for b in range(n):
        if a == b: continue
        C = line(zz, zero, b); j1 = C[0]; j2 = C[1]
        A1 = line(zz, j1, a); A2 = line(zz, j2, a)
        base = [A1, A2, C]
        if n == 3:
            c = [x for x in range(n) if x not in (a, b)][0]
            attach = [j1, A1[1], C[2] if ps[b] >= 3 else None]
            variants = [base + [line(zz, z, c)] for z in attach if z is not None]
        else:
            variants = [base]
        for lines in variants:
            cnt = {}
            for l in lines:
                for z in l: cnt[z] = cnt.get(z, 0) + 1
            pts = sorted(cnt)
            for z0 in pts:
                sh = [[sub(z, z0) for z in l] for l in lines]
                key = frozenset(frozenset(l) for l in sh)
                if key in seen: continue
                seen.add(key); structures += 1
                c2 = {}
                for l in sh:
                    for z in l: c2[z] = c2.get(z, 0) + 1
                multi = [z for z in c2 if c2[z] >= 2 and z != zero]
                simple = [[z for z in l if c2[z] == 1 and z != zero] for l in sh]
                for msv in itertools.product(range(1, Ms + 1), repeat=len(sh)):
                    for mm in itertools.product(range(0, Mm + 1), repeat=len(multi)):
                        places = []; mult = []
                        for z, m_ in zip(multi, mm):
                            if m_: places.append(zz.back[z]); mult.append(m_)
                        for i in range(len(sh)):
                            for z in simple[i]: places.append(zz.back[z]); mult.append(msv[i])
                        cn, cw, tot = shares(zz, places, mult, cache)
                        N += 1
                        pn = Fr(cn, tot); pw = Fr(cw, tot)
                        elems = []
                        for y, m_ in zip(places, mult): elems += [y] * m_
                        if pn > zz.prodf: fails.append(("Lemma C fails", elems))
                        if pw > half: fails.append(("WRONG PARITY ABOVE 1/2" + (" (modulus with 3)" if has3 else ": THEOREM 2 FAILS"), elems, str(pw / zz.prodf)))
                        if pn > half and all(m_ > 0 for m_ in mm) and False: pass
                        if pw == half: besteq += 1
                        if pw > best[0]: best = (pw, elems, (ps[a], ps[b]))
                        if pn > bestnew[0]: bestnew = (pn, elems)
print("Z_%d (primes %s): two parallel lines joined by a crossing line%s; %d structures with the place 0 (every position), %d decorations (multiplicity 1..%d constant on the simple points of each line, 0..%d at each point on two lines, 0 = removed)" % (g, ps, " and a line of the third direction" if n == 3 else "", structures, N, Ms, Mm))
print("  failures: %d %s" % (len(fails), fails[:3]))
print("  largest P(new at g)/prod f = %s at %s" % (bestnew[0] / zz.prodf, bestnew[1]))
print("  largest P(new at g, v != r + n mod 2)/prod f = %s (equal to 1/2 in %d decorations) at %s, (parallel, crossing) = %s" % (best[0] / zz.prodf, besteq, best[1], best[2]))
