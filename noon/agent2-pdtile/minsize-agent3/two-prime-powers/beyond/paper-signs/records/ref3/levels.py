# Referee of section 5: Lemma "the levels of 2", parts (a)-(d), tested from the text.
# Groups: Z^w x (Z/2)^a x (Z/3)^b given by a list of moduli (0 for Z).  Several systems, each with
# its own group.  All signings.
import itertools, random, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import signs

random.seed(20261128)


def sigma(S, pos, vals, mods, M, r):
    """signed sums over the class r modulo M: array (2^m, w) reduced by the moduli."""
    idx = [k for k in range(len(pos)) if pos[k] % M == r % M]
    out = S[:, idx] @ vals[idx] if idx else np.zeros((S.shape[0], vals.shape[1]), dtype=np.int64)
    for j, md in enumerate(mods):
        if md:
            out[:, j] %= md
    return out


def run(m, nsys, K, posmax, trial_kind):
    S = signs(m)
    pos = [random.randrange(posmax) for _ in range(m)]
    systems = []
    for _ in range(nsys):
        w = random.choice([1, 1, 2, 3])
        mods = [random.choice([0, 0, 2, 3, 4]) for _ in range(w)]
        if trial_kind == 'tiny':
            vals = np.array([[random.choice([0, 0, 1, -1, 1]) for _ in range(w)] for _ in range(m)], dtype=np.int64).reshape(m, w)
        else:
            vals = np.array([[random.randrange(-3, 4) for _ in range(w)] for _ in range(m)], dtype=np.int64).reshape(m, w)
        systems.append((vals, mods))
    nS = S.shape[0]

    def zero(x):
        return ~(x != 0).any(axis=1)

    def Bset(j):
        out = np.zeros(nS, dtype=bool)
        for vals, mods in systems:
            if j == 0:
                ok = zero(sigma(S, pos, vals, mods, 1, 0))
            else:
                ok = np.ones(nS, dtype=bool)
                for r in range(2 ** (j - 1)):
                    d = sigma(S, pos, vals, mods, 2 ** j, r) - sigma(S, pos, vals, mods, 2 ** j, r + 2 ** (j - 1))
                    for jj, md in enumerate(mods):
                        if md:
                            d[:, jj] %= md
                    ok &= zero(d)
            out |= ok
        return out

    def Fset(h):
        out = np.zeros(nS, dtype=bool)
        for vals, mods in systems:
            ok = np.ones(nS, dtype=bool)
            for r in range(2 ** h):
                ok &= zero(sigma(S, pos, vals, mods, 2 ** h, r))
            out |= ok
        return out

    B = [Bset(j) for j in range(K + 1)]
    Fs = [Fset(h) for h in range(K + 1)]
    fails = []
    if not (B[0] == Fs[0]).all():
        fails.append('F0=B0')
    for h in range(1, K + 1):
        if (Fs[h] & ~Fs[h - 1]).any():
            fails.append(('a', h))
    for j in range(1, K + 1):
        if B[j].sum() != Fs[j - 1].sum():
            fails.append(('b', j))
        if (Fs[j] & ~(B[j] & B[0])).any():
            fails.append(('c', j))
    U = np.zeros(nS, dtype=bool)
    for j in range(K + 1):
        U |= B[j]
    lhs, rhs = int(U.sum()), 2 * int(B[0].sum()) - int(Fs[K].sum())
    if lhs > rhs:
        fails.append(('d', lhs, rhs))
    return fails, lhs == rhs, lhs, int(B[0].sum())


tot = 0
tight = 0
nontrivial = 0
bykind = {}
for kind in ['tiny', 'wide']:
    for nsys in [0, 1, 2, 3]:
        for K in [0, 1, 2, 3, 4]:
            for m in range(0, 10):
                reps = 12 if m <= 8 else 4
                for _ in range(reps):
                    posmax = random.choice([2, 4, 8, 16, 40])
                    fails, eq, lhs, b0 = run(m, nsys, K, posmax, kind)
                    tot += 1
                    bykind[(kind, nsys)] = bykind.get((kind, nsys), 0) + 1
                    tight += eq
                    nontrivial += (lhs > b0)
                    if fails:
                        print("FAIL", kind, nsys, K, m, fails)
                        sys.exit(1)
print("Lemma levels: (a), (b), (c), (d) and F_0 = B_0 hold in all", tot, "trials (all signings each)")
print("by (kind of values, number of systems):", bykind)
print("trials with equality in (d):", tight, "; trials where the union is larger than B_0:", nontrivial)
