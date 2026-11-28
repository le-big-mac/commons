# Theorem 5: g odd squarefree (3 allowed), D with exactly one element in each nonzero class modulo p for every p | g
# (and any number of elements 0).  Claim: if some element is != 0 modulo two primes, v_g is new at g at NO signing;
# otherwise new exactly at the signings where every prime is flat, with v_g = v_1 + sum e_p p.
# usage: th5_run.py g all|random N seed plain(0/1)
# "all": EVERY such decoration (each element is a vector of residues; every nonzero residue of every prime is used
# exactly once).  The signings: mask method of th2_lib (all places are different, so masks = signings of the elements
# off 0); with plain = 1 also a plain listing of all 2^r signings with 0, 1, 2 extra elements 0.
import sys, itertools, random
from th2_lib import *
g = int(sys.argv[1]); mode = sys.argv[2]; NN = int(sys.argv[3]); random.seed(int(sys.argv[4])); PLAIN = int(sys.argv[5])
zz = Z(g); n = zz.n; ps = zz.ps
def all_decos():
    # elements are created at their highest axis with a nonzero coordinate
    def rec(ax, j, unused, cur):
        if ax < 0:
            yield list(cur); return
        if j == ps[ax]:
            yield from rec(ax - 1, 1, unused, cur); return
        if j not in unused[ax]:
            yield from rec(ax, j + 1, unused, cur); return
        opts = [[0] + sorted(unused[a]) for a in range(ax)]
        for choice in itertools.product(*opts):
            el = tuple(list(choice) + [j] + [0] * (n - 1 - ax))
            for a, c in enumerate(choice):
                if c: unused[a].discard(c)
            cur.append(el)
            yield from rec(ax, j + 1, unused, cur)
            cur.pop()
            for a, c in enumerate(choice):
                if c: unused[a].add(c)
    yield from rec(n - 1, 1, [set(range(1, p)) for p in ps], [])
def random_deco(q):
    unused = [set(range(1, p)) for p in ps]; cur = []
    for ax in range(n - 1, -1, -1):
        for j in range(1, ps[ax]):
            if j not in unused[ax]: continue
            el = [0] * n; el[ax] = j
            for a in range(ax):
                if unused[a] and random.random() < q:
                    c = random.choice(sorted(unused[a])); el[a] = c; unused[a].discard(c)
            cur.append(tuple(el))
    return cur
def source():
    if mode == "all":
        yield from all_decos()
    else:
        yield random_deco(0.0)
        for _ in range(NN):
            yield random_deco(random.choice((0.03, 0.1, 0.3, 0.6)))
N = 0; kinds = {}; fails = []; newmasks = 0; plainN = 0; plainsign = 0; seen = set()
for deco in source():
    key = frozenset(deco)
    if key in seen: continue
    seen.add(key)
    # check of the hypothesis itself
    for a, p in enumerate(ps):
        cl = sorted(el[a] for el in deco if el[a]); assert cl == list(range(1, p))
    nshared = sum(1 for el in deco if sum(1 for c in el if c) >= 2)
    kind = "no element in two primes (the family)" if nshared == 0 else ("one shared element" if nshared == 1 else "several shared elements")
    N += 1; kinds[kind] = kinds.get(kind, 0) + 1
    places = [zz.back[el] for el in deco]; order = sorted(range(len(places)), key=lambda i: places[i])
    places = [places[i] for i in order]; els = [deco[i] for i in order]
    cn, cw, tot, masks = shares(zz, places, [1] * len(places), {}, want_masks=True)
    if nshared:
        if cn: fails.append(("shared but a new value", places))
    else:
        # predicted: the 2^n flat sign vectors
        pred = {}
        for e in itertools.product((1, -1), repeat=n):
            s = tuple(e[[a for a in range(n) if el[a]][0]] for el in els)
            pred[s] = -sum(s) + sum(e[a] * ps[a] for a in range(n))
        got = {ts: v for ts, v, w in masks}
        newmasks += len(got)
        if got != pred: fails.append(("family: new values differ from v_1 + sum e_p p at the flat signings", places))
        if cw: fails.append(("family: wrong parity", places))
    if PLAIN:
        for nz in (0, 1, 2):
            elems = places + [0] * nz; r = len(elems); cnt = 0
            for signs in itertools.product((1, -1), repeat=r):
                v = zz.newval(zz.arr(elems, signs)); plainsign += 1
                if v is None: continue
                cnt += 1
                if nshared: fails.append(("plain: shared but new", elems)); break
                # flat?
                ok = True; tot_ = -sum(signs)
                for a, p in enumerate(ps):
                    sg = set(signs[i] for i, el in enumerate(els) if el[a])
                    if len(sg) != 1: ok = False; break
                    tot_ += min(sg) * p
                if not ok or v != tot_ or (v - r - n) % 2: fails.append(("plain: new value not of the claimed form", elems, signs)); break
            if not nshared and cnt != 2 ** n * 2 ** nz: fails.append(("plain: number of new signings", elems, cnt))
            plainN += 1
print("Z_%d (primes %s), %s: %d decorations with exactly one element in each nonzero class modulo each prime, by kind %s" % (g, ps, "EVERY such decoration" if mode == "all" else "random, seed " + sys.argv[4], N, dict(sorted(kinds.items()))))
print("  failures: %d %s" % (len(fails), fails[:3]))
print("  the family: %d new masks, each a flat signing with v_g = v_1 + sum e_p p (and every flat signing new); shared: no new value at any signing" % newmasks)
if PLAIN: print("  also by plain listing with 0, 1, 2 extra elements 0: %d decorations, %d signings listed" % (plainN, plainsign))
