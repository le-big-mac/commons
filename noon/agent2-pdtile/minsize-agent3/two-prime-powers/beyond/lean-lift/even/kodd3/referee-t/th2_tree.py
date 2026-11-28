# Theorem 2 on trees of lines (three primes or more): decorations whose places O* are a tree T minus multiple points,
# the place 0 a point of T minus N, in every position; exact numbers of signings with v_g new at g, by parity
# (mask method of th2_lib).  Also the claims of (ii): the parities of the u_p are fixed by D (solved here from the
# congruences C_z(u) = n_z mod 2 at the points z != 0), all odd => no wrong parity; some even => (iii) P(new) <= prod f/2;
# and at every new mask: mask = a_u with integers u_p != 0 and v_g = v_1 + sum u_p p.
# usage: th2_tree.py g Ms Mm nrandom seed      (Ms: multiplicities 1..Ms on simple points, constant on each line in the
# exhaustive part; Mm: 0..Mm at multiple points, 0 = removed)
import sys, itertools, random
from fractions import Fraction as Fr
import numpy as np
from th2_lib import *
g = int(sys.argv[1]); Ms = int(sys.argv[2]); Mm = int(sys.argv[3]); NR = int(sys.argv[4]); random.seed(int(sys.argv[5]))
zz = Z(g); n = zz.n; ps = zz.ps; cache = {}; half = zz.prodf / 2; has3 = 3 in ps
zero = tuple([0] * n)
def e(i, x=1): return tuple(x if j == i else 0 for j in range(n))
def add(a, b): return tuple((x + y) % p for x, y, p in zip(a, b, ps))

def shapes():
    """all shapes of trees of n = 3 lines through the place 0, up to the symmetries fixing 0 (lists of (axis, base point))."""
    out = []
    out.append(("star, 0 at the centre", [(i, zero) for i in range(n)]))
    for i in range(n):
        out.append(("star, 0 simple on the %d-line" % ps[i], [(j, e(i)) for j in range(n)]))
    for a in range(n):
        b, c = [j for j in range(n) if j != a]
        pa, pb, pc = ps[a], ps[b], ps[c]
        nm = "path, middle %d, " % pa
        out.append((nm + "0 = the point of the %d-line" % pb, [(a, zero), (b, zero), (c, e(a))]))
        out.append((nm + "0 = the point of the %d-line" % pc, [(a, zero), (c, zero), (b, e(a))]))
        if pa >= 3:
            out.append((nm + "0 simple on the middle", [(a, zero), (b, e(a)), (c, e(a, 2))]))
        out.append((nm + "0 simple on the %d-line" % pb, [(b, zero), (a, e(b)), (c, add(e(b), e(a)))]))
        out.append((nm + "0 simple on the %d-line" % pc, [(c, zero), (a, e(c)), (b, add(e(c), e(a)))]))
    return out

def analyse(spec):
    lines = [line(zz, pt, ax) for ax, pt in spec]
    axes = [ax for ax, pt in spec]
    assert sorted(axes) == list(range(n))
    cnt = {}
    for l in lines:
        for z in l: cnt[z] = cnt.get(z, 0) + 1
    assert zero in cnt
    # connected
    comp = {0}; ch = True
    while ch:
        ch = False
        for i in range(n):
            if i not in comp and any(set(lines[i]) & set(lines[j]) for j in comp): comp.add(i); ch = True
    assert len(comp) == n and len(cnt) == 1 + sum(p - 1 for p in ps)
    mult_pts = [z for z in cnt if cnt[z] >= 2 and z != zero]
    simple = [[z for z in l if cnt[z] == 1 and z != zero] for l in lines]
    return lines, axes, mult_pts, simple

stats = dict(N=0, fails=[], bw=(Fr(0), None, None), bn3=(Fr(0), None, None), bn=(Fr(0), None, None), eq=0, masks=0, kinds={}, cases={})
def test(name, lines, axes, mult_pts, simple, ms, mm, kind):
    # ms[i]: list of multiplicities of the simple points of line i; mm[k]: multiplicity at mult_pts[k] (0 = removed)
    places = []; mult = []
    for z, m_ in zip(mult_pts, mm):
        if m_: places.append(zz.back[z]); mult.append(m_)
    for i in range(n):
        for z, m_ in zip(simple[i], ms[i]): places.append(zz.back[z]); mult.append(m_)
    cn, cw, tot, masks = shares(zz, places, mult, cache, want_masks=True)
    stats["N"] += 1; stats["kinds"][kind] = stats["kinds"].get(kind, 0) + 1
    pn = Fr(cn, tot); pw = Fr(cw, tot)
    elems = []
    for y, m_ in zip(places, mult): elems += [y] * m_
    # parities: all solutions of C_z(u) = n_z (mod 2), z != 0
    nz = {}
    for z, m_ in zip(mult_pts, mm): nz[z] = m_
    for i in range(n):
        for z, m_ in zip(simple[i], ms[i]): nz[z] = m_
    sols = []
    for u in itertools.product((0, 1), repeat=n):
        if all((sum(u[i] for i in range(n) if z in lset[i]) - m_) % 2 == 0 for z, m_ in nz.items()): sols.append(u)
    if len(sols) > 1: stats["fails"].append(("parities not fixed", name, elems))
    if not sols:
        case = "no parity vector"
        if cn: stats["fails"].append(("new value without a parity vector", name, elems))
    else:
        ne = n - sum(sols[0])
        case = "all odd" if ne == 0 else "%d even" % ne
        if ne == 0 and cw: stats["fails"].append(("all odd but wrong parity", name, elems))
        if ne % 2 == 0 and cw: stats["fails"].append(("even number of even u, wrong parity", name, elems))
        if ne % 2 == 1 and cw != cn: stats["fails"].append(("odd number of even u, right parity", name, elems))
        if ne >= 1:
            if pn > stats["bn3"][0]: stats["bn3"] = (pn, name, elems)
            if pn > half and not has3: stats["fails"].append(("(iii) FAILS", name, elems, str(pn / zz.prodf)))
    stats["cases"][case] = stats["cases"].get(case, 0) + 1
    if pw > half and not has3: stats["fails"].append(("THEOREM 2 FAILS", name, elems, str(pw / zz.prodf)))
    if pn > zz.prodf: stats["fails"].append(("Lemma C fails", name, elems))
    if pn == zz.prodf: stats["eq"] += 1
    if pw > stats["bw"][0]: stats["bw"] = (pw, name, elems)
    if pn > stats["bn"][0]: stats["bn"] = (pn, name, elems)
    # (ii) at every new mask
    if masks:
        pts = list(nz)
        A = np.array([[1 if z in lset[i] else 0 for i in range(n)] for z in pts], dtype=float)
        idx = {y: k for k, y in enumerate(places)}
        for ts, v, w in masks:
            b = [ts[idx[zz.back[z]]] if zz.back[z] in idx else 0 for z in pts]
            u = [int(round(x)) for x in np.linalg.lstsq(A, np.array(b, dtype=float), rcond=None)[0]]
            okm = all(sum(u[i] for i in range(n) if z in lset[i]) == bb for z, bb in zip(pts, b)) and all(u)
            okm = okm and v == -sum(ts) + sum(u[i] * ps[axes[i]] for i in range(n))
            okm = okm and sols and all((u[i] - sols[0][i]) % 2 == 0 for i in range(n))
            stats["masks"] += 1
            if not okm: stats["fails"].append(("(ii) fails at a mask", name, elems, ts))

for name, spec in shapes():
    lines, axes, mult_pts, simple = analyse(spec)
    lset = [set(l) for l in lines]
    # exhaustive: constant on the simple points of each line
    for msv in itertools.product(range(1, Ms + 1), repeat=n):
        for mm in itertools.product(range(0, Mm + 1), repeat=len(mult_pts)):
            test(name, lines, axes, mult_pts, simple, [[msv[i]] * len(simple[i]) for i in range(n)], mm, "constant on lines")
    # random: a parity for each line, multiplicities of that parity in 1..4 at each simple point; multiple points 0..Mm+1
    for _ in range(NR):
        par = [random.randint(0, 1) for _ in range(n)]
        ms = [[random.choice((1, 1, 3) if par[i] else (2, 2, 4)) for _ in simple[i]] for i in range(n)]
        mm = [random.randint(0, Mm + 1) for _ in mult_pts]
        test(name, lines, axes, mult_pts, simple, ms, mm, "random by parity")
print("Z_%d (primes %s): trees of lines through the place 0 in all %d shapes and positions of 0; %d decorations by kind %s; by case %s" % (g, ps, len(shapes()), stats["N"], stats["kinds"], dict(sorted(stats["cases"].items()))))
print("  (exhaustive part: multiplicity 1..%d constant on the simple points of each line, 0..%d at each multiple point other than 0, 0 = removed)" % (Ms, Mm))
print("  failures: %d %s" % (len(stats["fails"]), stats["fails"][:4]))
print("  new masks checked for (ii) (mask = a_u, all u_p != 0 integers of the fixed parities, v_g = v_1 + sum u_p p): %d" % stats["masks"])
print("  largest P(new at g)/prod f = %s (equal to 1 in %d)" % (stats["bn"][0] / zz.prodf, stats["eq"]))
print("  largest P(new at g, v != r + n mod 2)/prod f = %s at (%s) %s" % (stats["bw"][0] / zz.prodf, stats["bw"][1], stats["bw"][2]))
print("  largest P(new at g)/prod f with some u_p even (case (iii)) = %s at (%s) %s" % (stats["bn3"][0] / zz.prodf, stats["bn3"][1], stats["bn3"][2]))
