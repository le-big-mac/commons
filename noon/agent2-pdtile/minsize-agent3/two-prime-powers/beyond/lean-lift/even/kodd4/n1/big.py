"""big.py -- Lemma 5 on larger sets of primes, by the closed formula of Lemma 4 (exact fractions):
   X(G) = (1/2) sum over the bad (Y, M) of f(Y) z(M)   against   W_3(G) = weight of the 3-sets with an edge  and  W_non(G).
Graphs: every single edge, every pair of disjoint edges, every star, the complete graph, complements of matchings, random.
usage: big.py PMAX nrandom seed"""
import sys, itertools, random
from fractions import Fraction as Fr
def primes_upto(n): return [p for p in range(3, n + 1, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]
PMAX = int(sys.argv[1]); V = primes_upto(PMAX); n = len(V); fl = [Fr(1, 2 ** (p - 2)) for p in V]
z = {}
for k in range(4, n + 1, 2):
    for M in itertools.combinations(range(n), k):
        vals = [V[i] for i in M]; c = 0
        for e in itertools.product((1, -1), repeat=k - 1):
            if vals[0] + sum(s * v for s, v in zip(e, vals[1:])) == 0: c += 1
        if c: z[sum(1 << i for i in M)] = c
wt = [Fr(1)] * (1 << n)
for S in range(1, 1 << n):
    low = (S & -S).bit_length() - 1; wt[S] = wt[S & (S - 1)] * fl[low]
odd = [S for S in range(1 << n) if bin(S).count("1") % 2 == 1]
tri = [S for S in range(1 << n) if bin(S).count("1") == 3]
full = (1 << n) - 1
def X_and_W(edges):
    adj = [0] * n
    for a, b in edges: adj[a] |= 1 << b; adj[b] |= 1 << a
    indep = bytearray(1 << n); indep[0] = 1
    for S in range(1, 1 << n):
        low = (S & -S).bit_length() - 1; r = S & (S - 1)
        indep[S] = indep[r] and not (adj[low] & r)
    X = Fr(0); X2 = Fr(0)
    for M, c in z.items():
        comp = full & ~M; C = comp
        hi = [i for i in range(n) if M >> i & 1]
        while True:
            Y = M | C
            if not indep[Y]: X += wt[Y] * c
            else:
                bad = False
                for w in range(n):
                    if Y >> w & 1: continue
                    a = adj[w] & M & ~((1 << (w + 1)) - 1)          # neighbours y of w in M with y > w
                    if a and bin(M >> (w + 1)).count("1") >= 2: bad = True; break
                if bad: X += wt[Y] * c; X2 += wt[Y] * c
            if C == 0: break
            C = (C - 1) & comp
    Wnon = sum(wt[S] for S in odd if not indep[S]); W3 = sum(wt[S] for S in tri if not indep[S])
    return X / 2, X2 / 2, Wnon, W3
pairs = list(itertools.combinations(range(n), 2))
fam = {"single edges": [[p] for p in pairs],
       "two disjoint edges": [[p, q] for p, q in itertools.combinations(pairs, 2) if len(set(p + q)) == 4],
       "stars": [[(min(c, o), max(c, o)) for o in S] for c in range(n) for m in range(2, n) for S in itertools.combinations([i for i in range(n) if i != c], m)][:3000],
       "complete, and complete minus one edge": [pairs] + [[q for q in pairs if q != p] for p in pairs]}
rng = random.Random(int(sys.argv[3])); R = []
for _ in range(int(sys.argv[2])):
    th = rng.choice([0.05, 0.1, 0.2, 0.4, 0.7]); E = [p for p in pairs if rng.random() < th]
    if E: R.append(E)
fam["random"] = R
print("odd primes up to", PMAX, "(%d primes); sets with a relation: %d" % (n, len(z)))
for name, gs in fam.items():
    w3 = (Fr(-1), None); wn = (Fr(-1), None); w2 = (Fr(-1), None); fails = 0
    for E in gs:
        X, X2, Wnon, W3 = X_and_W(E)
        if W3 == 0:
            if X > 0: fails += 1
            continue
        if X > Fr(5351, 10000) * W3: fails += 1
        if X / W3 > w3[0]: w3 = (X / W3, [(V[a], V[b]) for a, b in E])
        if X / Wnon > wn[0]: wn = (X / Wnon, [(V[a], V[b]) for a, b in E])
        if X2 / W3 > w2[0]: w2 = (X2 / W3, [(V[a], V[b]) for a, b in E])
    print("%s: %d graphs ; X > 0.5351*W_3: %d ; largest X/W_3 = %.6f at %s ; largest X/W_non = %.6f at %s ; largest (kind B2 alone)/W_3 = %.6f at %s"
          % (name, len(gs), fails, float(w3[0]), str(w3[1])[:80], float(wn[0]), str(wn[1])[:80], float(w2[0]), str(w2[1])[:80]), flush=True)
