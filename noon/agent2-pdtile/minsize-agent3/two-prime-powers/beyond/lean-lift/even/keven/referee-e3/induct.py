# (a) Theorem G's induction step as a statement about residues: for a random G-structure of depth n over P and every
#     N subset of P, G' = (D_1 mod L_N)/M satisfies the DEFINITION of a G-structure of depth n-1 over N (checker below
#     written from the definition), and G'' = (D_1 mod L°_N)/prod(N) equals 3*(G' mod prod q^(n-1)) as a multiset.
# (b) Remarks (Sc) and (U) by the evaluator, state by state, on random decorations.
# (c) The same step for hybrids (levels as in G on the FULL prime powers, chains below).
import sys, random, itertools, math
import numpy as np
from ev import *
from members import fam_G, fam_H

def vp(x, p):
    k = 0
    while x % p == 0: x //= p; k += 1
    return k

def is_G(res, n, qs, e3=None, eq=None, levels=None):
    # res: residues of pairs on Z_L, L = 3^e3 prod q^eq.  Checks the definition of the G-levels 1..levels;
    # returns (ok, leftover residues that are not part of the levels and not 0)
    if e3 is None: e3 = n
    if eq is None: eq = {q: n for q in qs}
    if levels is None: levels = n
    P = {}; R = {}; left = []
    for x in res:
        x3 = x % 3 ** e3
        xq = {q: x % q ** eq[q] for q in qs}
        if x3 == 0 and all(v == 0 for v in xq.values()):
            continue                                  # a pair at 0
        if x3 != 0 and vp(x3, 3) + 1 <= levels:
            j = vp(x3, 3) + 1
            P.setdefault(j, []).append((x3 // 3 ** (j - 1)) % 3)
            for q in qs:
                if xq[q] == 0 or vp(xq[q], q) != j - 1: return False, None
            P.setdefault(('res', j), []).append(tuple(xq[q] for q in qs))
        elif x3 == 0:
            nz = [q for q in qs if xq[q] != 0]
            if len(nz) != 1: return False, None
            q = nz[0]; j = vp(xq[q], q) + 1
            if j <= levels:
                R.setdefault((q, j), []).append((xq[q] // q ** (j - 1)) % q)
            else:
                left.append(x)
        else:
            left.append(x)
    for j in range(1, levels + 1):
        if sorted(P.get(j, [])) != [1, 2]: return False, None
        rr = P[('res', j)]
        if rr[0] != rr[1]: return False, None          # both at ONE residue modulo every q^eq
        for i, q in enumerate(qs):
            alpha = (rr[0][i] // q ** (j - 1)) % q
            want = sorted(c for c in range(1, q) if c != alpha)
            if sorted(R.get((q, j), [])) != want: return False, None
    return True, left

def step_check(rng, trials):
    n_ok = 0; n_cases = 0
    for _ in range(trials):
        n = rng.randint(1, 4)
        qs = sorted(rng.sample([5, 7, 11, 13], rng.randint(1, 3)))
        L, res = fam_G(n, qs, rng)
        ok, left = is_G(res, n, qs); assert ok and not left
        # first layer = the pairs not divisible by 3 or by some q ; D_1 = pairs = 0 mod 3 and mod every q
        D1 = [x for x in res if x % 3 == 0 and all(x % q == 0 for q in qs)]
        assert len(res) - len(D1) == 2 + sum(q - 2 for q in qs)
        for r in range(len(qs) + 1):
            for N in itertools.combinations(qs, r):
                LN = 3 ** n * math.prod(q ** n for q in N); M = 3 * math.prod(N)
                G1 = [(x % LN) // M for x in D1]
                assert all((x % LN) % M == 0 for x in D1)
                ok, left = is_G(G1, n - 1, list(N))
                LN0 = math.prod(q ** n for q in N); M0 = math.prod(N)
                G2 = sorted((x % LN0) // M0 for x in D1)
                mod2 = math.prod(q ** (n - 1) for q in N)
                G2b = sorted((3 * (g % mod2)) % mod2 for g in G1)
                n_cases += 1
                if ok and not left and G2 == G2b: n_ok += 1
                else: print("FAILURE step", n, qs, N, res)
    print(f"(a) induction step of Theorem G: {trials} random G-structures (depth 1..4, 1..3 primes of 5,7,11,13), "
          f"{n_cases} pairs (structure, N), definition satisfied and G'' = 3(G' mod) in {n_ok}")

def hybrid_step_check(rng, trials):
    n_ok = 0; n_cases = 0
    for _ in range(trials):
        n = rng.randint(1, 3)
        qs = sorted(rng.sample([5, 7, 11, 13], rng.randint(1, 3)))
        kp = rng.randint(1, 3); mp = {q: rng.randint(1, 2) for q in qs if q in (5, 7, 11)}
        L, res = fam_H(n, qs, kp, mp, rng)
        e3 = n + kp; eq = {q: n + mp.get(q, 0) for q in qs}
        D1 = [x for x in res if x % 3 == 0 and all(x % q == 0 for q in qs)]
        assert len(res) - len(D1) == 2 + sum(q - 2 for q in qs)
        for r in range(len(qs) + 1):
            for N in itertools.combinations(qs, r):
                LN = 3 ** e3 * math.prod(q ** eq[q] for q in N); M = 3 * math.prod(N)
                G1 = [(x % LN) // M for x in D1]
                e3n = e3 - 1; eqn = {q: eq[q] - 1 for q in N}
                ok, left = is_G(G1, n - 1, list(N), e3n, eqn, levels=n - 1)
                good = ok
                if ok:
                    # what is left must be: a chain of 3 (layers n..n-1+kp: one pair in each of the classes 1, 2, at 0
                    # modulo the q-powers) and for q in N with mp: a chain (layers n..n-1+mp[q], one pair in each of the
                    # q-1 classes, at 0 modulo 3^e3n and the other prime powers)
                    c3 = {}; cq = {}
                    for x in left:
                        x3 = x % 3 ** e3n; xq = {q: x % q ** eqn[q] for q in N}
                        nzq = [q for q in N if xq[q] != 0]
                        if x3 != 0 and not nzq:
                            j = vp(x3, 3) + 1; c3.setdefault(j, []).append((x3 // 3 ** (j - 1)) % 3)
                        elif x3 == 0 and len(nzq) == 1:
                            q = nzq[0]; j = vp(xq[q], q) + 1; cq.setdefault((q, j), []).append((xq[q] // q ** (j - 1)) % q)
                        else: good = False
                    if sorted(c3) != list(range(n, n + kp)) or any(sorted(v) != [1, 2] for v in c3.values()): good = False
                    want = {(q, j): list(range(1, q)) for q in N if q in mp for j in range(n, n + mp[q])}
                    if {k: sorted(v) for k, v in cq.items()} != want: good = False
                n_cases += 1
                if good: n_ok += 1
                else: print("FAILURE hybrid step", n, qs, N, kp, mp)
    print(f"(c) the step for hybrids: {trials} random hybrids (n 1..3, 1..3 primes, k' 1..3, m' 1..2), {n_cases} pairs (hybrid, N), "
          f"(D_1 mod L_N)/M is a hybrid of depth n-1 over N in {n_ok}")

def remarks_check(rng, trials):
    bad_sc = 0; bad_u = 0; nst = 0; nd = 0
    for _ in range(trials):
        L = rng.choice([45, 75, 105, 135, 225, 315, 675])
        Ms = [m for m in divisors(L) if 1 < m < L]
        M = rng.choice(Ms); L2 = L // M
        ps2 = primes_of(L2)
        G = []
        for _ in range(rng.randint(2, 6)):
            x = rng.randrange(L2)
            if rng.random() < 0.5: x = (x * rng.choice(ps2)) % L2
            G.append((x, rng.randint(1, 3)))
        D = [((M * x) % L, m) for x, m in G]
        S, W = states_of(G)
        e1, v1 = values(L2, G, S); e2, v2 = values(L, D, S)
        bad_sc += int(np.sum(~same_sets(e1, v1, e2, v2)))
        u = rng.choice([t for t in range(2, L2) if math.gcd(t, L2) == 1])
        Gu = [((u * x) % L2, m) for x, m in G]
        e3, v3 = values(L2, Gu, S)
        bad_u += int(np.sum(~same_sets(e1, v1, e3, v3)))
        nst += S.shape[0]; nd += 1
    print(f"(b) remarks (Sc), (U): {nd} random decorations, {nst} states; V(M G) != V(G) in {bad_sc} states; V(u G) != V(G) in {bad_u} states")

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]))
    step_check(rng, 400)
    remarks_check(rng, 1500)
    hybrid_step_check(rng, 300)
