# Theorem 2 on decorations designed from systems of lines (directions may repeat; through 0 or not), with extra
# points or missing points: mostly NOT trees minus multiple points (claim (i): P(new) <= prod f/2 there), some are.
# The multiplicities are designed from a coefficient vector u (entries +-1, +-2, sometimes 3) so that masks with a
# value exist with fair probability.  Exact numbers of signings by the mask method of th2_lib.
# usage: th2_non.py g ncases seed
import sys, itertools, random
from fractions import Fraction as Fr
from th2_lib import *
g = int(sys.argv[1]); NC = int(sys.argv[2]); random.seed(int(sys.argv[3]))
zz = Z(g); n = zz.n; ps = zz.ps; half = zz.prodf / 2; zero = tuple([0] * n); has3 = 3 in ps
kinds = {}; fails = []; best = {}; tested = 0; skipped = 0; treecount = 0; nontree = 0; bestnt = (Fr(0), None, None); eqhalf = 0
def rnd_pt(): return tuple(random.randrange(p) for p in ps)
for case in range(NC):
    kind = random.choice(("tree shifted off 0", "parallel lines", "parallel lines", "lines apart", "tree + point", "tree - simple point", "many lines", "random places"))
    cache = {}
    cnt = {}
    if kind == "random places":
        for _ in range(random.randint(n + 3, sum(ps))):
            z = rnd_pt(); cnt[z] = cnt.get(z, 0) + random.choice((1, 1, 2))
    else:
        # a system of lines
        dirs = list(range(n)); random.shuffle(dirs)
        if kind in ("parallel lines",): dirs.append(random.randrange(n))
        if kind == "many lines": dirs += [random.randrange(n) for _ in range(random.randint(1, 2))]
        lines = []; pts = []
        base = zero if kind != "tree shifted off 0" else rnd_pt()
        for k, ax in enumerate(dirs):
            if k == 0: pt = base
            elif kind == "lines apart" and k == 1: pt = rnd_pt()
            else: pt = random.choice(pts)
            l = line(zz, pt, ax)
            if set(l) in [set(x) for x in lines]:
                pt = rnd_pt(); l = line(zz, pt, ax)
            lines.append(l); pts += l
        u = [random.choice((1, -1, 1, -1, 2, -2, 3)) for _ in lines]
        C = {}
        for l, c in zip(lines, u):
            for z in l: C[z] = C.get(z, 0) + c
        for z, c in C.items():
            if c == 0: m_ = random.choice((0, 0, 2))
            else: m_ = abs(c) + random.choice((0, 0, 0, 2))
            if m_: cnt[z] = m_
        if kind == "tree + point":
            z = rnd_pt(); cnt[z] = cnt.get(z, 0) + random.choice((1, 2, 2))
        if kind == "tree - simple point":
            z = random.choice([z for z in cnt if z != zero] or [zero]); cnt.pop(z, None)
        if random.random() < 0.15:
            z = random.choice(list(cnt)); cnt[z] += random.choice((1, 2))
    cnt.pop(zero, None)
    if not cnt: continue
    places = sorted(zz.back[z] for z in cnt); mult = [cnt[zz.co[y]] for y in places]
    if sum(mult) > 90: skipped += 1; continue
    piv, free, Rf, nv = cache.setdefault(tuple(places), setup(zz, places))
    size = 1
    for c in free: size *= mult[c] + 1
    if size > 60000: skipped += 1; continue
    cn, cw, tot = shares(zz, places, mult, cache)
    tested += 1; kinds[kind] = kinds.get(kind, 0) + 1
    pn = Fr(cn, tot); pw = Fr(cw, tot)
    elems = []
    for y, m_ in zip(places, mult): elems += [y] * m_
    if pn > zz.prodf: fails.append(("Lemma C fails", kind, elems))
    if pw > half: fails.append(("THEOREM 2 FAILS" + (" (modulus with 3: outside the theorem)" if has3 else ""), kind, elems, str(pw / zz.prodf)))
    if pw > best.get(kind, (Fr(-1),))[0]: best[kind] = (pw, elems)
    if cn and n <= 3:
        tr = is_tree_minus_N(zz, set(cnt) | {zero})
        if tr is None:
            nontree += 1
            if pn > half: fails.append(("(i) FAILS: not a tree minus multiple points, P(new) > prod f/2", kind, elems, str(pn / zz.prodf)))
            if pn == half: eqhalf += 1
            if pn > bestnt[0]: bestnt = (pn, kind, elems)
        else: treecount += 1
print("Z_%d (primes %s), seed %s: %d decorations by kind %s; skipped (too many masks or elements) %d" % (g, ps, sys.argv[3], tested, dict(sorted(kinds.items())), skipped))
print("  with a new value at g: %d whose places are not a tree minus multiple points (my recogniser), %d that are" % (nontree, treecount))
print("  failures: %d %s" % (len(fails), fails[:4]))
print("  not a tree: largest P(new at g)/prod f = %s (claim (i): <= 1/2; equal to 1/2 in %d) at (%s) %s" % (bestnt[0] / zz.prodf, eqhalf, bestnt[1], bestnt[2]))
for k in sorted(best):
    print("  largest P(new at g, v != r + n mod 2)/prod f, kind %s: %s at %s" % (k, best[k][0] / zz.prodf, best[k][1]))
