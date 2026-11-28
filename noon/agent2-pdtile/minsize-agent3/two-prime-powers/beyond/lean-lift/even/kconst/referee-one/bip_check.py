# Lemma R for g = p*q (two primes), for EVERY set O, through a graph form of rk and A(O) (the referee's own derivation):
#   K_g = { a : a_(x,y) = f_x + h_y }   ((1.3) once), so the relations supported on O are the (f, h) with f_x + h_y = 0
#   on the complement of O.  Let H be the bipartite graph on Z_p + Z_q whose edges are the points NOT in O, with c
#   connected components (isolated vertices count).  Then
#       rk_g(O) = #O - c + 1;   p in A(O) iff the vertices of Z_q do not lie in one component;
#                               q in A(O) iff the vertices of Z_p do not lie in one component.
# Part 1 validates this form against the exact computation from the definitions (rankR.analyse) on every nonempty
# subset of Z_15.  Part 2 then checks Lemma R for every O on Z_p x Z_q, p, q <= 13: for a given partition of the
# vertices into components the rank is smallest when every component is complete bipartite, so it is enough to run
# over the ways of splitting (p, q) into component sizes (a_i, b_i).
import sys
from itertools import product
from rankR import analyse


def graph_form(p, q, O):
    """O: set of (x, y).  returns rk, A by the graph form"""
    parent = list(range(p + q))

    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    for x in range(p):
        for y in range(q):
            if (x, y) not in O:
                a, b = find(x), find(p + y)
                if a != b:
                    parent[a] = b
    comps = {find(u) for u in range(p + q)}
    rk = len(O) - len(comps) + 1
    A = set()
    if len({find(p + y) for y in range(q)}) > 1:
        A.add(p)
    if len({find(x) for x in range(p)}) > 1:
        A.add(q)
    return rk, A


# Part 1
bad = 0
n = 0
for mk in range(1, 1 << 15):
    Oy = [y for y in range(15) if (mk >> y) & 1]
    rk, A, A2, ok = analyse(15, Oy)
    rk2, Ag = graph_form(3, 5, {(y % 3, y % 5) for y in Oy})
    n += 1
    if rk != rk2 or A != Ag:
        bad += 1
print("part 1: graph form against the definitions on every nonempty subset of Z_15: %d sets, %d differ" % (n, bad))


# Part 2
def splits(p, q):
    """all multisets of component sizes (a, b): a, b >= 1 or (1, 0) or (0, 1); sum = (p, q)"""
    types = [(a, b) for a in range(0, p + 1) for b in range(0, q + 1)
             if (a >= 1 and b >= 1) or (a, b) in ((1, 0), (0, 1))]
    out = []

    def rec(i, ra, rb, cur):
        if ra == 0 and rb == 0:
            out.append(list(cur))
            return
        if i == len(types):
            return
        a, b = types[i]
        # use type i zero or more times
        rec(i + 1, ra, rb, cur)
        k = 1
        while a * k <= ra and b * k <= rb:
            cur.extend([(a, b)] * k)
            rec(i + 1, ra - a * k, rb - b * k, cur)
            del cur[-k:]
            k += 1

    rec(0, p, q, [])
    return out


for p, q in ((3, 5), (3, 7), (5, 7), (3, 11), (5, 11), (7, 11), (3, 13), (5, 13), (7, 13), (11, 13)):
    sp = splits(p, q)
    fails = 0
    eq = 0
    cnt = 0
    for comp in sp:
        edges_max = sum(a * b for a, b in comp)
        if edges_max == p * q:
            continue          # O empty
        cnt += 1
        c = len(comp)
        rk_min = p * q - edges_max - c + 1
        A = 0
        if sum(1 for a, b in comp if b >= 1) > 1:
            A += p - 2
        if sum(1 for a, b in comp if a >= 1) > 1:
            A += q - 2
        if rk_min < 1 + A:
            fails += 1
        if rk_min == 1 + A:
            eq += 1
    print("part 2: g = %d*%d: %d ways of splitting the vertices into components; least rank against 1 + sum(p-2): FAIL %d, equality %d" % (p, q, cnt, fails, eq))
