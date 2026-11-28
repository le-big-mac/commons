"""Referee: systems (text, before Proposition 5), from the definition.
 N(system) = E[number of different sums over the odd sets T of flat pairwise compatible primes].
 n_exact: by the law of (set of flat primes, their signs), obtained by inclusion and exclusion from
          P(all primes of G flat with signs e) = 2^(-#union of A_p) if e is constant on overlapping primes, else 0.
 n_brute: by listing all signs of the ground set (rt6.n_system) -- used to check n_exact on small systems.
usage: rsys.py check seconds seed | star6 | prop5 seconds seed primes | rule seconds seed primes | gain"""
import sys, time, random, itertools
from fractions import Fraction as Fr
from rnum import Lister, SQset, kfam, f, G

def n_exact(A, primes_):
    primes_ = list(primes_); n = len(primes_)
    Aset = [frozenset(A[p]) for p in primes_]
    comp = [[not (Aset[i] & Aset[j]) for j in range(n)] for i in range(n)]
    # P_ge[(mask, signs)] for consistent signs
    def p_ge(mask, sg):      # sg: tuple of signs for all n (ignored outside mask)
        idx = [i for i in range(n) if mask >> i & 1]
        for a, b in itertools.combinations(idx, 2):
            if not comp[a][b] and sg[a] != sg[b]: return Fr(0)
        u = frozenset().union(*[Aset[i] for i in idx]) if idx else frozenset()
        return Fr(1, 2 ** len(u))
    def cnt(mask, sg):
        idx = [i for i in range(n) if mask >> i & 1]; sums = set()
        for k in range(1, len(idx) + 1, 2):
            for T in itertools.combinations(idx, k):
                if all(comp[a][b] for a, b in itertools.combinations(T, 2)): sums.add(sum(sg[i] * primes_[i] for i in T))
        return len(sums)
    tot = Fr(0)
    for mask in range(1, 1 << n):
        idx = [i for i in range(n) if mask >> i & 1]; rest = [i for i in range(n) if not mask >> i & 1]
        for sgF in itertools.product((1, -1), repeat=len(idx)):
            sg = [0] * n
            for i, s in zip(idx, sgF): sg[i] = s
            if p_ge(mask, sg) == 0: continue
            c = cnt(mask, sg)
            if c == 0: continue
            # P(exactly mask flat, with these signs) = sum over G containing mask, signs extended, (-1)^(|G - mask|) P_ge
            pe = Fr(0)
            for k in range(len(rest) + 1):
                for extra in itertools.combinations(rest, k):
                    g = mask
                    for i in extra: g |= 1 << i
                    for sgE in itertools.product((1, -1), repeat=k):
                        for i, s in zip(extra, sgE): sg[i] = s
                        pe += (-1) ** k * p_ge(g, sg)
            tot += pe * c
    return tot

def random_system(rng, primes_, pshare=0.5, with3compatible=False):
    """A_p: p-1 elements; shares with earlier primes at random."""
    A = {}; nxt = 0
    for p in primes_:
        pool = sorted(set(x for q in A for x in A[q]))
        if with3compatible and 3 in A: pool = [x for x in pool if x not in A[3]] if rng.random() < 0.7 else pool
        k = 0
        if pool and rng.random() < pshare: k = min(p - 1, len(pool), rng.choice([1, 1, 1, 2, 2, 3, p - 1]))
        sh = rng.sample(pool, k)
        A[p] = sh + list(range(nxt, nxt + p - 1 - k)); nxt += p - 1 - k
    return A

def config(A, Sk):
    types = {}
    for q in Sk: types[q] = "3" if set(A[q]) & set(A[3]) else "good"
    good = [q for q in Sk if types[q] == "good"]
    edges = frozenset(frozenset((p, q)) for p, q in itertools.combinations(good, 2) if set(A[p]) & set(A[q]))
    return types, edges

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "check":
        from rt6 import n_system
        secs, seed = float(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); t0 = time.time(); n = 0; bad = 0; shared = 0
        while time.time() - t0 < secs:
            pr = rng.choice([(3, 5), (3, 5, 7), (5, 7), (3, 7), (3, 5, 7, 11), (3, 5, 11), (5, 7, 11), (3, 7, 11)])
            A = random_system(rng, pr, 0.7)
            if len(set(x for p in pr for x in A[p])) > 18: continue
            a = n_exact(A, pr); b = n_system(A, pr); n += 1
            shared += any(set(A[p]) & set(A[q]) for p, q in itertools.combinations(pr, 2))
            if a != b: bad += 1; print("DIFFERENT", A, a, b)
        print("n_exact against listing the signs of the ground set:", n, "systems (", shared, "with a shared element ), different:", bad)
    elif mode == "prop5":
        secs, seed = float(sys.argv[2]), int(sys.argv[3]); pr = tuple(int(x) for x in sys.argv[4].split(","))
        rng = random.Random(seed); t0 = time.time(); n = 0; bad = 0; cases = 0; strict = 0; above = 0; eqfam = 0; worst = None
        while time.time() - t0 < secs:
            A = random_system(rng, pr, 0.6); n += 1
            Nall = n_exact(A, pr); kf = kfam(pr)
            if Nall > kf: above += 1; print("ABOVE THE FAMILY (Conjecture N fails)", A, Nall, kf, flush=True)
            if Nall == kf: eqfam += 1
            elif worst is None or kf - Nall < worst[0]: worst = (kf - Nall, A)
            for q in pr:
                nb = [x for x in pr if x != q and set(A[x]) & set(A[q])]
                R = [x for x in pr if x != q]; R0 = [x for x in R if x not in nb]
                rhs = n_exact(A, R) + n_exact(A, R0 + [q]) - (n_exact(A, R0) if R0 else 0)
                cases += 1
                if Nall > rhs: bad += 1; print("FAILURE of (*)", A, q, Nall, rhs, flush=True)
                if nb and Nall < rhs: strict += 1
                if not nb and Nall != rhs: bad += 1; print("FAILURE of equality in (*)", A, q, flush=True)
        print("primes", pr, ": systems", n, "; cases (system, q) of (*):", cases, "; failures:", bad, "; strict with a neighbour:", strict)
        print("   N above K_fam:", above, "; equal:", eqfam, "; nearest below:", worst[0] if worst else None, "=", float(worst[0]) if worst else None, "at", worst[1] if worst else None)
    elif mode == "rule":
        secs, seed = float(sys.argv[2]), int(sys.argv[3]); pr = tuple(int(x) for x in sys.argv[4].split(",")); Sk = tuple(p for p in pr if p != 3)
        rng = random.Random(seed); t0 = time.time(); n = 0; bad = 0; eq = 0; kinds = {}
        L = Lister(Sk)
        while time.time() - t0 < secs:
            A = random_system(rng, pr, rng.choice([0.2, 0.5, 0.8]), with3compatible=True); n += 1
            types, edges = config(A, Sk)
            best, Sp = L.bound(types, edges); bound = SQset(Sk) - best
            Nall = n_exact(A, pr)
            if Nall > bound: bad += 1; print("FAILURE of the rule", A, types, sorted(map(sorted, edges)), Nall, bound, flush=True)
            if Nall == bound: eq += 1
            key = (sum(t == "3" for t in types.values()), len(edges)); kinds[key] = kinds.get(key, 0) + 1
        print("rule of 2.4 against exact N on systems on", pr, ":", n, "systems; failures:", bad, "; equality:", eq)
        print("   by (number of primes of type 3, number of edges among the good):", sorted(kinds.items()))
    elif mode == "star6":
        # the critical configurations of the lists, on real systems: S_6 with 17 and 19 sharing 1, 2, ... elements; and 13-19, 11-13
        S6 = (5, 7, 11, 13, 17, 19); pr = (3,) + S6; L = Lister(S6)
        for (a, b), ks in [((17, 19), (1, 2, 8, 16)), ((13, 19), (1, 5, 12)), ((11, 13), (1, 10)), ((5, 7), (1, 4))]:
            for k in ks:
                A = {}; nxt = 0
                for p in pr:
                    if p == b:
                        A[p] = A[a][:k] + list(range(nxt, nxt + p - 1 - k)); nxt += p - 1 - k
                    else: A[p] = list(range(nxt, nxt + p - 1)); nxt += p - 1
                t0 = time.time(); Nall = n_exact(A, pr)
                types, edges = config(A, S6); best, Sp = L.bound(types, edges); bound = SQset(S6) - best
                print("S_6 with %d and %d sharing %d element(s): N =" % (a, b, k), Nall, "; rule's bound", bound, "; N <= bound:", Nall <= bound,
                      "; bound - N =", float(bound - Nall), "; K_fam - N =", float(kfam(pr) - Nall), "(%.0f s)" % (time.time() - t0), flush=True)
    elif mode == "gain":
        # the text's section 7, first item: R_0 = {3, 11} compatible, 19 sharing one element with 3 and one with 11, 5 fresh
        A = {3: [0, 1], 11: list(range(2, 12)), 19: [0, 2] + list(range(12, 28)), 5: [28, 29, 30, 31]}
        g1 = n_exact(A, (3, 11, 5)) - n_exact(A, (3, 11)); g2 = n_exact(A, (3, 11, 19, 5)) - n_exact(A, (3, 11, 19))
        # P(3, 11, 19 flat with sign +) = 2^-(2+10+18-2) = 2^-28
        print("gain of 5 on {3,11}:", g1, "= f_5 (1 + f_3 f_11):", g1 == f(5) * (1 + f(3) * f(11)), "; on {3,11,19}:", g2, "; difference", g1 - g2, "; f_5 * 2^-28 =", f(5) * Fr(1, 2 ** 28), "; equal:", g1 - g2 == f(5) * Fr(1, 2 ** 28))
