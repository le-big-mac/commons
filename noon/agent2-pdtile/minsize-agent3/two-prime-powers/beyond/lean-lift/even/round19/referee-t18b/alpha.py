# The steps inside the proof of Lemma E666 (2) to (6), asserted on every dealing of the five heavy structures (all 606
# up to symmetry) lifted to Z_105 and Z_525 with the fifteen placements of deal666.py, plus random placements modulo 7
# and in the second digit of 5.  Only the three numbers n_c are counted here (exactly: all 4096 signings of the twelve
# elements, every divisor prime to 3).
# usage: alpha.py MODULUS SEED RANDOM_PLACEMENTS_PER_DEALING
import sys, itertools
import numpy as np
from ref18core import nprime, factor

n = int(sys.argv[1]); seed = int(sys.argv[2]); nrand = int(sys.argv[3])
rng = np.random.default_rng(seed)
pp = [p ** k for p, k in factor(n)]
assert pp[0] == 3 and pp[1] % 5 == 0 and pp[2] == 7
HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]


def crt(co):
    x, mod = 0, 1
    for r, q in zip(co, pp):
        while x % q != r:
            x += mod
        mod *= q
    return x


cols = [(a, b, c) for a in range(7) for b in range(7) for c in range(7)]
found = set()


def rec(start, left, rem, acc):
    if left == 0:
        if rem == (0, 0, 0) and tuple(sorted((sum(c) for c in acc), reverse=True)) in HEAVY:
            found.add(min(tuple(sorted(tuple(col[p] for p in perm) for col in acc)) for perm in itertools.permutations(range(3))))
        return
    for i in range(start, len(cols)):
        c = cols[i]
        if c[0] <= rem[0] and c[1] <= rem[1] and c[2] <= rem[2] and sum(c) % 2 == 0 and sum(c) > 0:
            rec(i, left - 1, (rem[0] - c[0], rem[1] - c[1], rem[2] - c[2]), acc + [c])


rec(0, 5, (6, 6, 6), [])
mats = sorted(found)
PATS = ['ZZZ', 'DZZ', 'ZDZ', 'ZZD', 'DDZ', 'DZD', 'ZDD', 'DZY', 'ZDY', 'YZD', 'DYZ', 'ZYD', 'YDZ', 'PPP', 'QQQ'] + ['random'] * nrand
PERM = sorted(set(itertools.permutations((4, 2, 2, 2, 2))))
cnt = 0
seen = {s: {} for s in HEAVY}
for M in mats:
    # order the five classes by size, largest first; k[c] = vector of class c over them
    order = sorted(range(5), key=lambda t: -sum(M[t]))
    s = tuple(sum(M[t]) for t in order)
    k = [tuple(M[t][c] for t in order) for c in range(3)]
    for pat in PATS:
        state = []
        for c in range(3):
            u = 0
            for pos, t in enumerate(order):
                for _ in range(M[t][c]):
                    if pat == 'random':
                        r7 = int(rng.integers(0, 3)) if rng.random() < 0.7 else int(rng.integers(0, 7))
                        hi = int(rng.integers(0, pp[1] // 5)) if rng.random() < 0.4 else 0
                    else:
                        ch = pat[c]
                        r7 = 0 if ch == 'Z' else 1 if ch == 'Y' else 1 + u if ch == 'D' else pos if ch == 'P' else (pos + c) % 7
                        hi = (u % 5 if ch == 'D' else 0) if pp[1] > 5 else 0
                    state.append((c, pos + 5 * hi, r7))
                    u += 1
        nc = []
        for c in range(3):
            A = [crt(co) for co in state if co[0] != c]
            nc.append(nprime(A, n)[0])
        cnt += 1
        for c in range(3):
            assert nc[c] in (0, 4, 6, 8)
            rest = tuple(s[t] - k[c][t] for t in range(5))
            # (alpha): n_c = 8 only if s - k_c is (4,2,2,2,2) in some order; and then it is 8 (five classes of A at level i)
            assert (nc[c] == 8) == (rest in PERM), (M, pat, c, nc)
            if s == (4, 4, 4, 4, 2):
                assert nc[c] in (0, 8), (M, pat, nc)                                   # the Claim of (2)
            if s == (6, 4, 4, 2, 2) and nc[c]:
                typeP = k[c] in ((2, 2, 2, 0, 0), (4, 0, 2, 0, 0), (4, 2, 0, 0, 0))
                typeR = k[c][0] == 0 and k[c][3] <= 1 and k[c][4] <= 1
                assert typeP or typeR, (M, pat, c, nc)                                 # (3)
            if s in ((6, 6, 2, 2, 2), (8, 4, 2, 2, 2)) and k[c] == (0, 0, 2, 2, 2):
                assert nc[c] == 0, (M, pat, c, nc)                                     # "then n_c = 0" of (4), (5) (asserted whatever the two other vectors are)
        if s == (6, 4, 4, 2, 2):
            assert min(nc) == 0, (M, pat, nc)                                          # (3): some n_c is 0
        if s in ((6, 6, 2, 2, 2), (8, 4, 2, 2, 2)):
            assert sorted(nc)[1] < 8 or min(nc) == 0, (M, pat, nc)                     # (4), (5)
        if s == (10, 2, 2, 2, 2):
            assert sorted(nc)[1] < 8, (M, pat, nc)                                     # (6)
        key = tuple(sorted(nc, reverse=True))
        seen[s][key] = seen[s].get(key, 0) + 1
print('modulus', n, 'seed', seed, ': dealings', len(mats), '; placements counted (three n_c each):', cnt)
for s in HEAVY:
    print('  ', s, 'n-vectors met (count):', dict(sorted(seen[s].items(), reverse=True)))
print('no assertion failed')
