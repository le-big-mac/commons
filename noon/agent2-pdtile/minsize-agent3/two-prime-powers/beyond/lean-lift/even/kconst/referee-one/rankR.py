# Referee's test of Lemma R:  rk_g(O) >= 1 + sum over p in A(O) of (p - 2),  g odd squarefree, O a nonempty set of residues.
# rk and A(O) from the DEFINITIONS, exactly (rational arithmetic):
#   the relations a in Q^O with sum a_y w^y = 0 are the null space of the matrix of the vectors X^y mod Phi_g;
#   p in A(O) iff some relation has a slice value  sigma_x(a) = sum over y = x mod p of a_y theta^(y mod g/p)  != 0.
# Also checked on every relation of the basis: (1.3) (all p slices have the same value), and that p in A(O) iff
# rk_g(O) < sum_x rk_(g/p)(O_x)  (the form used in step (i) of the proof).
# usage: rankR.py mode ...   modes: all15 | orb21 | struct g n seed | big g n seed
import sys, random, time
from fractions import Fraction as Fr
from itertools import combinations
import numpy as np
from core import redtab, factor


def nullspace(cols):
    """cols: list of integer vectors (the columns). Returns rank and a basis of the relations (lists of Fractions)."""
    n = len(cols)
    m = len(cols[0])
    M = [[Fr(int(cols[j][i])) for j in range(n)] for i in range(m)]
    piv = []
    row = 0
    for col in range(n):
        pr = None
        for i in range(row, m):
            if M[i][col] != 0:
                pr = i
                break
        if pr is None:
            continue
        M[row], M[pr] = M[pr], M[row]
        inv = 1 / M[row][col]
        M[row] = [x * inv for x in M[row]]
        for i in range(m):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[row])]
        piv.append(col)
        row += 1
        if row == m:
            break
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [Fr(0)] * n
        v[f] = Fr(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][f]
        basis.append(v)
    return len(piv), basis


def rank_only(cols):
    return nullspace(cols)[0]


def analyse(g, O):
    """returns rk, A (from the definition), A2 (from the rank form), ok13 ((1.3) holds on the basis of relations)"""
    O = sorted(O)
    T = redtab(g)
    rk, basis = nullspace([T[y] for y in O])
    A = set()
    A2 = set()
    ok13 = True
    for p in factor(g):
        gp = g // p
        Tp = redtab(gp)
        m = Tp.shape[1]
        for a in basis:
            vals = []
            for x in range(p):
                v = [Fr(0)] * m
                for coef, y in zip(a, O):
                    if y % p == x and coef != 0:
                        row = Tp[y % gp]
                        for i in range(m):
                            if row[i]:
                                v[i] += coef * int(row[i])
                vals.append(tuple(v))
            if any(v != vals[0] for v in vals):
                ok13 = False
            if any(vals[0]):
                A.add(p)
        s = 0
        for x in range(p):
            Ox = sorted({y % gp for y in O if y % p == x})
            if Ox:
                s += rank_only([Tp[y] for y in Ox])
        if rk < s:
            A2.add(p)
    return rk, A, A2, ok13


class Tally:
    def __init__(self, g):
        self.g = g
        self.n = self.eq = self.fail = self.badA = self.bad13 = 0
        self.byA = {}
        self.fails = []

    def add(self, O):
        rk, A, A2, ok13 = analyse(self.g, O)
        self.n += 1
        need = 1 + sum(p - 2 for p in A)
        key = tuple(sorted(A))
        self.byA[key] = self.byA.get(key, 0) + 1
        if A != A2:
            self.badA += 1
        if not ok13:
            self.bad13 += 1
        if rk == need:
            self.eq += 1
        if rk < need:
            self.fail += 1
            self.fails.append((sorted(O), rk, sorted(A)))

    def report(self, name):
        print("%s: g = %d: %d sets; equality %d; FAIL %d; A(O) by the two ways differ %d; (1.3) fails %d; sets by A(O): %s" % (
            name, self.g, self.n, self.eq, self.fail, self.badA, self.bad13, dict(sorted(self.byA.items()))))
        for f in self.fails[:10]:
            print("   FAIL", f)
        sys.stdout.flush()


def orbit_reps(g):
    """one representative of every orbit of nonempty subsets of Z_g under y -> u*y + t (u a unit): bitmasks"""
    N = 1 << g
    masks = np.arange(N, dtype=np.uint32)
    best = masks.copy()
    units = [u for u in range(1, g) if np.gcd(u, g) == 1]
    for u in units:
        for t in range(g):
            if u == 1 and t == 0:
                continue
            img = np.zeros(N, dtype=np.uint32)
            for y in range(g):
                img |= ((masks >> np.uint32(y)) & np.uint32(1)) << np.uint32((u * y + t) % g)
            np.minimum(best, img, out=best)
    reps = masks[(best == masks) & (masks > 0)]
    return [[y for y in range(g) if (int(mk) >> y) & 1] for mk in reps]


def structured(g, rnd):
    """a set shaped to carry relations: unions of cosets of subgroups of prime (or other) order, points added or removed"""
    primes = list(factor(g))
    kind = rnd.randrange(7)
    O = set()
    if kind == 0:      # the axes: subgroups of prime order through one point, some of them
        t = rnd.randrange(g)
        for p in primes:
            if rnd.random() < 0.8:
                O |= {(t + (g // p) * i) % g for i in range(p)}
    elif kind == 1:    # several cosets of subgroups of prime order
        for _ in range(rnd.randrange(1, 6)):
            p = rnd.choice(primes)
            t = rnd.randrange(g)
            O |= {(t + (g // p) * i) % g for i in range(p)}
    elif kind == 2:    # random density
        dens = rnd.choice([0.15, 0.3, 0.5, 0.7, 0.85, 0.95])
        O = {y for y in range(g) if rnd.random() < dens}
    elif kind == 3:    # complement of a few points
        O = set(range(g)) - set(rnd.sample(range(g), rnd.randrange(1, 7)))
    elif kind == 4:    # cosets of a subgroup of composite order (full "lines" in several directions at once)
        ds = [d for d in range(2, g) if g % d == 0]
        d = rnd.choice(ds)
        for _ in range(rnd.randrange(1, 4)):
            t = rnd.randrange(g)
            O |= {(t + (g // d) * i) % g for i in range(d)}
    elif kind == 5:    # a product set A_1 x A_2 x ... in the CRT coordinates
        subs = [set(rnd.sample(range(p), rnd.randrange(1, p + 1))) for p in primes]
        O = {y for y in range(g) if all(y % p in s for p, s in zip(primes, subs))}
    else:              # cosets with points removed and added
        for _ in range(rnd.randrange(1, 5)):
            p = rnd.choice(primes)
            t = rnd.randrange(g)
            O |= {(t + (g // p) * i) % g for i in range(p)}
    # perturb
    for _ in range(rnd.choice([0, 0, 1, 2, 3])):
        O.add(rnd.randrange(g))
    for _ in range(rnd.choice([0, 0, 0, 1, 2])):
        if len(O) > 1:
            O.discard(rnd.choice(sorted(O)))
    if not O:
        O = {rnd.randrange(g)}
    return O


def main():
    mode = sys.argv[1]
    t0 = time.time()
    if mode == "small":
        for g in (3, 5, 7, 15):
            ta = Tally(g)
            for mk in range(1, 1 << g):
                ta.add([y for y in range(g) if (mk >> y) & 1])
            ta.report("every nonempty subset")
    elif mode == "orb21":
        reps = orbit_reps(21)
        print("Z_21: %d orbits of nonempty subsets under the affine group (%.0f s)" % (len(reps), time.time() - t0))
        ta = Tally(21)
        for O in reps:
            ta.add(O)
        ta.report("one set from every affine orbit (rk and A(O) are invariant)")
    elif mode == "struct":
        g = int(sys.argv[2])
        n = int(sys.argv[3])
        rnd = random.Random(int(sys.argv[4]))
        budget = float(sys.argv[5]) if len(sys.argv) > 5 else 500
        ta = Tally(g)
        seen = set()
        while ta.n < n and time.time() - t0 < budget:
            O = frozenset(structured(g, rnd))
            if O in seen:
                continue
            seen.add(O)
            ta.add(O)
        ta.report("shaped and random sets (distinct)")
    elif mode == "small35":
        # g = 35: every set with at most 4 points missing (0 among the missing), and every set of at most 4 points with 0
        g = int(sys.argv[2])
        kk = int(sys.argv[3])
        ta = Tally(g)
        for k in range(0, kk):
            for rest in combinations(range(1, g), k):
                ta.add(set(range(g)) - {0} - set(rest))
        ta.report("complements of at most %d points (0 among them; translation is a symmetry)" % kk)
    print("time %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
