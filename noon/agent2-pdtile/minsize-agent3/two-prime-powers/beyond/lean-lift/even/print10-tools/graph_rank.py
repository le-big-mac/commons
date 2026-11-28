# Two primes: test  rank_Q{w^y : y in O} = |O| + 1 - c(K_{p,q} minus the edges of O)
# (the cyclotomic matroid of order pq as the dual of the graphic matroid of K_{p,q}).
# Then, for g = 15 and ALL subsets O, compare "rank = p+q-3 and neither side of the graph inside one component"
# with "O = a p-line and a q-line through a point, with or without that point".
# Reads no download.
import sys, random, itertools
from fractions import Fraction
sys.path.insert(0, sys.argv[1])
from st_check import cyclo, rem

def rank_int(rows):
    rows = [[Fraction(x) for x in r] for r in rows]
    if not rows:
        return 0
    rk = 0
    for c in range(len(rows[0])):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(rk + 1, len(rows)):
            if rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def comps(p, q, O):
    # vertices 0..p-1 (side P), p..p+q-1 (side Q); edges = residues y not in O
    par = list(range(p + q))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    Oset = set(O)
    for y in range(p * q):
        if y not in Oset:
            a, b = find(y % p), find(p + y % q)
            if a != b:
                par[a] = b
    roots = [find(v) for v in range(p + q)]
    c = len(set(roots))
    sideP_one = len(set(roots[:p])) == 1
    sideQ_one = len(set(roots[p:])) == 1
    return c, sideP_one, sideQ_one

def run(p, q, subsets, label):
    g = p * q
    phi = cyclo(g)
    vecs = []
    for y in range(g):
        poly = [0] * (g + 1); poly[y] = 1
        vecs.append(rem(poly, phi))
    bad = 0; n = 0; eq = 0; eq_tree = 0
    # the "trees": a p-line (coset of the subgroup of order p) and a q-line through a point x, with or without x
    trees = set()
    for x in range(g):
        lp = {(x + q * t) % g for t in range(p)}
        lq = {(x + p * t) % g for t in range(q)}
        trees.add(frozenset(lp | lq)); trees.add(frozenset((lp | lq) - {x}))
    for O in subsets:
        n += 1
        r = rank_int([vecs[y] for y in O])
        c, sp, sq = comps(p, q, O)
        if r != len(O) + 1 - c:
            bad += 1
        if (not sp) and (not sq) and r == p + q - 3:
            eq += 1
            if frozenset(O) in trees:
                eq_tree += 1
    print(f"{label} g={g}: {n} sets, rank formula failures {bad}; sets with both sides split and rank p+q-3: {eq}, of them two lines through a point: {eq_tree}; number of such line pairs (with/without the point): {len(trees)}")

if __name__ == "__main__":
    allsub = (tuple(y for y in range(15) if m >> y & 1) for m in range(1 << 15))
    run(3, 5, allsub, "all subsets")
    rng = random.Random(7)
    run(3, 7, [tuple(y for y in range(21) if rng.random() < rng.choice((0.3, 0.5, 0.7))) for _ in range(3000)], "random")
    run(5, 7, [tuple(y for y in range(35) if rng.random() < rng.choice((0.3, 0.5, 0.7))) for _ in range(1500)], "random")
