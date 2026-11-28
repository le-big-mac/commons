"""chk.py -- exact tests (fractions) of the chain used in the proof.
Family law on a set V of odd primes: p flat with prob f_p = 2^-(p-2), independent, uniform signs.
For a graph G on V (edges = pairs that share an element):
  I = independent sets; U_1..U_k = maximal independent sets in LEX order (U before U' if min(U xor U') is in U);
  LB(G) = sum_j E[ loss(2^U_j) - loss(2^U_j cap I_{j-1}) ],  Loss = E[loss(2^V)],  W_non = sum of f(T), T odd, not independent.
  bad pairs: unordered pairs of flat odd sets T,T' with equal signed sums such that
     (B1) T u T' is not independent, or
     (B2) T u T' independent and there are w not in T u T', y,y' in T xor T', y != y', w adjacent to y, w < y, w < y'.
Checks, for every signing (F,e):  loss(2^V) - sum_j[...]  <=  #bad pairs   (Theorem A, pointwise)
and in expectation  Loss - LB <= X := E[#bad pairs] <= C * W_non   (C = 0.54),
and X against the closed formula (1/2) sum_Y f(Y) sum_{M in Y, cond} z(M).
usage: chk.py primes  all|rand N seed
"""
import sys, itertools, random
from fractions import Fraction as Fr
C = Fr(54, 100)
DIAG = {}
def f(p): return Fr(1, 2 ** (p - 2))

def prep(V):
    n = len(V); cfgs = []
    for F in range(1, 1 << n):
        idx = [i for i in range(n) if F >> i & 1]
        if len(idx) < 4: continue
        w0 = Fr(1)
        for i in range(n): w0 *= (f(V[i]) / 2) if F >> i & 1 else (1 - f(V[i]))
        subs = [T for T in range(1, 1 << n) if T & ~F == 0 and bin(T).count("1") % 2 == 1]
        for e in itertools.product((1, -1), repeat=len(idx)):
            sg = dict(zip(idx, e))
            sums = {T: sum(sg[i] * V[i] for i in idx if T >> i & 1) for T in subs}
            by = {}
            for T, s in sums.items(): by.setdefault(s, []).append(T)
            if all(len(g) == 1 for g in by.values()): continue
            pairs = [(a, b) for g in by.values() for a, b in itertools.combinations(g, 2)]
            cfgs.append((w0, subs, sums, pairs))
    return cfgs

def zrel(V):
    """z[M] = number of zero-sum signings of M up to global sign"""
    n = len(V); z = {}
    for M in range(1, 1 << n):
        idx = [i for i in range(n) if M >> i & 1]
        if len(idx) < 4 or len(idx) % 2: continue
        c = 0
        for e in itertools.product((1, -1), repeat=len(idx) - 1):
            if V[idx[0]] + sum(s * V[i] for s, i in zip(e, idx[1:])) == 0: c += 1
        if c: z[M] = c
    return z

def graph_data(V, edges):
    n = len(V); adj = [0] * n
    for a, b in edges: adj[a] |= 1 << b; adj[b] |= 1 << a
    indep = [True] * (1 << n)
    for S in range(1 << n):
        for i in range(n):
            if S >> i & 1 and adj[i] & S: indep[S] = False; break
    mx = [S for S in range(1 << n) if indep[S] and not any(not (S >> i & 1) and not (adj[i] & S) for i in range(n))]
    mx.sort(key=lambda U: tuple(0 if U >> i & 1 else 1 for i in range(n)))
    first = {}
    for S in range(1 << n):
        if indep[S]:
            for j, U in enumerate(mx):
                if S & ~U == 0: first[S] = j; break
    return adj, indep, mx, first

def b2(V, adj, Y, M):
    n = len(V)
    for w in range(n):
        if Y >> w & 1: continue
        for y in range(w + 1, n):
            if M >> y & 1 and adj[w] >> y & 1:
                # another element of M larger than w
                if any(M >> y2 & 1 and y2 != y for y2 in range(w + 1, n)): return True
    return False

def analyze(V, edges, cfgs, z):
    n = len(V); adj, indep, mx, first = graph_data(V, edges)
    ELHS = Fr(0); ERHS = Fr(0); ok = True
    for w0, subs, sums, pairs in cfgs:
        def loss(pred):
            S = [T for T in subs if pred(T)]
            return len(S) - len({sums[T] for T in S})
        lhs = loss(lambda T: True)
        for j, U in enumerate(mx):
            lhs -= loss(lambda T: T & ~U == 0) - loss(lambda T: T & ~U == 0 and first[T] < j)
        rhs = 0; rhs1 = 0
        for a, b in pairs:
            Y = a | b
            if not indep[Y]: rhs += 1; rhs1 += 1
            elif b2(V, adj, Y, a ^ b): rhs += 1
        if lhs > rhs: ok = False
        if lhs > rhs1: DIAG["needs_B2"] = True
        if rhs > rhs1: DIAG["has_B2"] = True
        ELHS += w0 * lhs; ERHS += w0 * rhs
    # closed formula for X
    X = Fr(0)
    for Y in range(1, 1 << n):
        zz = 0
        for M, c in z.items():
            if M & ~Y == 0 and (not indep[Y] or b2(V, adj, Y, M)): zz += c
        if zz:
            w = Fr(1)
            for i in range(n):
                if Y >> i & 1: w *= f(V[i])
            X += w * zz / 2
    Wnon = Fr(0)
    for T in range(1, 1 << n):
        if bin(T).count("1") % 2 == 1 and not indep[T]:
            w = Fr(1)
            for i in range(n):
                if T >> i & 1: w *= f(V[i])
            Wnon += w
    return ELHS, ERHS, X, Wnon, ok

if __name__ == "__main__":
    V = [int(x) for x in sys.argv[1].split(",")]; n = len(V)
    cfgs = prep(V); z = zrel(V)
    allpairs = list(itertools.combinations(range(n), 2))
    print("primes", V, "; signings (F,e) with a coincidence:", len(cfgs), "; sets with a relation:", {tuple(V[i] for i in range(n) if M >> i & 1): c for M, c in z.items()})
    if sys.argv[2] == "all": graphs = (tuple(allpairs[i] for i in range(len(allpairs)) if m >> i & 1) for m in range(1, 1 << len(allpairs)))
    else:
        rng = random.Random(int(sys.argv[4]))
        def gen():
            for _ in range(int(sys.argv[3])):
                th = rng.choice([0.08, 0.15, 0.3, 0.5, 0.8])
                E = tuple(p for p in allpairs if rng.random() < th)
                if E: yield E
        graphs = gen()
    nneed = 0; nhas = 0
    ng = 0; fail_pt = 0; fail_formula = 0; fail_C = 0; npos = 0; nb2 = 0
    worst1 = (Fr(-1), None); worst2 = (Fr(-1), None); slack = 0
    for E in graphs:
        DIAG.clear(); ELHS, ERHS, X, Wnon, ok = analyze(V, E, cfgs, z); ng += 1
        nneed += bool(DIAG.get('needs_B2')); nhas += bool(DIAG.get('has_B2'))
        if not ok or ELHS > ERHS: fail_pt += 1; print("POINTWISE FAILURE", [(V[a], V[b]) for a, b in E])
        if ERHS != X: fail_formula += 1; print("FORMULA MISMATCH", [(V[a], V[b]) for a, b in E], ERHS, X)
        if ELHS < ERHS: slack += 1
        if Wnon == 0:
            if X != 0: fail_C += 1; print("X>0 with W_non=0", E)
            continue
        if X > C * Wnon: fail_C += 1; print("X > C*W_non", [(V[a], V[b]) for a, b in E], float(X / Wnon))
        if ELHS > 0: npos += 1
        r1 = ELHS / Wnon; r2 = X / Wnon
        if r1 > worst1[0]: worst1 = (r1, [(V[a], V[b]) for a, b in E])
        if r2 > worst2[0]: worst2 = (r2, [(V[a], V[b]) for a, b in E])
    print("graphs with an edge:", ng, "; pointwise failures of Theorem A:", fail_pt, "; formula mismatches:", fail_formula, "; X > 0.54*W_non:", fail_C)
    print("graphs with a pair of kind B2:", nhas, "; graphs where some signing has more than the pairs of kind B1 (B2 is needed):", nneed)
    print("graphs with Loss-LB > 0:", npos, "; graphs with Loss-LB < X (slack):", slack)
    print("largest (Loss-LB)/W_non: %.6f at %s" % (float(worst1[0]), worst1[1]))
    print("largest X/W_non: %.6f at %s" % (float(worst2[0]), worst2[1]))
