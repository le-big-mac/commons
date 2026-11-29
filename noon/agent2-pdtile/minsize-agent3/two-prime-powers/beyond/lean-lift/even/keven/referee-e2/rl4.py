# Referee: Lemma 4 directly.  For g squarefree odd and every set S of at most 5 residues (0 in S; a shift changes nothing):
# the rational relations sum_{y in S} a_y w^y = 0 (w a primitive g-th root) form a space K_S; the lemma says that every
# nonzero relation with at most 5 nonzero coordinates is constant on a coset of the subgroup of order 3 or 5 and 0 elsewhere.
# For |S| <= 5 this is: dim K_S <= 1, and a generator is constant on such a coset inside S and 0 on the rest of S.
import sys, time, itertools, random
from collections import Counter
from rk import powtable
def left_kernel(rows):
    t = len(rows); m = len(rows[0])
    A = [list(map(int, r)) + [1 if i == j else 0 for j in range(t)] for i, r in enumerate(rows)]
    piv = 0
    for col in range(m):
        p = next((i for i in range(piv, t) if A[i][col] != 0), None)
        if p is None: continue
        A[piv], A[p] = A[p], A[piv]
        for i in range(t):
            if i != piv and A[i][col] != 0:
                a, b = A[piv][col], A[i][col]
                A[i] = [a*x - b*y for x, y in zip(A[i], A[piv])]
        piv += 1
        if piv == t: break
    return [A[i][m:] for i in range(piv, t)]
def check(g, S, st):
    T = powtable(g); ker = left_kernel([T[y] for y in S])
    st[(g, len(S))] += 1
    if not ker: return
    st[(g, len(S), "with a relation")] += 1
    ok = len(ker) == 1
    if ok:
        v = ker[0]; sup = [y for y, a in zip(S, v) if a != 0]; vals = set(a for a in v if a != 0)
        t = len(sup)
        ok = len(vals) == 1 and t in (3, 5) and g % t == 0 and set((y - sup[0]) % g for y in sup) == {j*(g//t) for j in range(t)}
    if not ok: st["FAIL"] += 1; print("FAIL", g, S, ker)
if __name__ == "__main__":
    budget = float(sys.argv[1]); t0 = time.time(); st = Counter(); rng = random.Random(4)
    for g, tmax in ((15, 5), (21, 5), (33, 5), (35, 5), (39, 4), (55, 4), (105, 3)):
        for t in range(1, tmax+1):
            for rest in itertools.combinations(range(1, g), t-1):
                check(g, (0,) + rest, st)
    print("exhaustive part: %.0f s" % (time.time()-t0), flush=True)
    # Z_105, Z_165, Z_195, Z_1155: random sets of 4 and 5 residues, half of them containing a coset of order 3 or 5
    while time.time() - t0 < budget:
        g = rng.choice([105, 165, 195, 1155, 105]); t = rng.choice([4, 5])
        k = rng.random()
        if k < 0.3: S = set(j*(g//3) for j in range(3))
        elif k < 0.5 and t == 5: S = set(j*(g//5) for j in range(5))
        else: S = {0}
        while len(S) < t: S.add(rng.randrange(g))
        check(g, tuple(sorted(S)), st); st["random or planted sets on Z_105, 165, 195, 1155"] += 1
    for k in sorted(st, key=str): print(k, st[k])
