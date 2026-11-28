# The two final statements where they are not trivially true: m > 36 (odd n) and m > 144 (every n).
# Multisets with at most 5 distinct residues r_1..r_k on Z_n with multiplicities h_1..h_k (m = sum h_j up to 400).
# A signing matters only through the signed sums s_j (s_j = h_j - 2*(number of minus signs), C(h_j, .) signings each);
# it is bad iff for some d | n the integer vector  sum_j s_j * (X^(r_j) mod Phi_d)  is 0.  Exact integers.
# usage: heavy.py seconds seed
import sys, time, random, itertools
from fractions import Fraction
from math import comb
import numpy as np
from core import *

T = float(sys.argv[1]); rnd = random.Random(int(sys.argv[2])); t0 = time.time()


def B_heavy(rs, hs, n):
    k = len(rs)
    grids = np.meshgrid(*[np.arange(-h, h + 1, 2, dtype=np.int64) for h in hs], indexing="ij")
    S = np.stack([g.ravel() for g in grids], axis=1)          # all vectors of signed sums
    bad = np.zeros(S.shape[0], dtype=bool)
    for d in divisors(n):
        deg = len(cyclo(d)) - 1
        R = np.array([rem_pow(r, d) for r in rs], dtype=np.int64).reshape(k, deg)
        bad |= ~(S @ R).any(axis=1)
    tot = 0
    for row in S[bad]:
        w = 1
        for s, h in zip(row, hs):
            w *= comb(h, (h + int(s)) // 2)
        tot += w
    return tot


# a check of this method against all signings, small cases
for _ in range(300):
    n = rnd.choice([3, 9, 15, 6, 12, 4, 45])
    k = rnd.randint(1, 4)
    rs = rnd.sample(range(n), min(k, n)); hs = [rnd.randint(1, 3) for _ in rs]
    e = [r for r, h in zip(rs, hs) for _ in range(h)]
    u = None
    for d in divisors(n):
        mk = bad_mask(e, d); u = mk if u is None else (u | mk)
    assert int(u.sum()) == B_heavy(rs, hs, n), (rs, hs, n)
print("method checked against all signings on 300 small cases")

res = {"odd": [0, 0, Fraction(0), None, 0], "even": [0, 0, Fraction(0), None, 0]}
while time.time() - t0 < T:
    n = rnd.choice([1, 3, 9, 27, 15, 45, 5, 21, 105, 2, 4, 6, 12, 18, 30, 8, 36])
    par = "odd" if n % 2 else "even"
    k = rnd.randint(1, min(5, n))
    rs = rnd.sample(range(n), k)
    shape = rnd.choice(["equal", "one heavy", "random"])
    mtarget = rnd.choice([37, 38, 50, 51, 80, 145, 146, 200, 400])
    if shape == "equal":
        hs = [max(1, mtarget // k)] * k
    elif shape == "one heavy":
        hs = [rnd.randint(1, 3) for _ in range(k)]; hs[0] = max(1, mtarget - sum(hs[1:]))
    else:
        cuts = sorted(rnd.sample(range(1, mtarget), k - 1)) if k > 1 else []
        hs = [b - a for a, b in zip([0] + cuts, cuts + [mtarget])]
    npts = 1
    for h in hs:
        npts *= h + 1
    if npts > 400000:
        continue
    m = sum(hs)
    B = B_heavy(rs, hs, n)
    bound = 36 if par == "odd" else 144
    r = res[par]
    r[0] += 1
    if m > bound:
        r[4] += 1
    if B * B * m > bound * 4 ** m:
        r[1] += 1
        print("FAIL", rs, hs, n, flush=True)
    v = Fraction(B * B * m, 4 ** m)
    if v > r[2]:
        r[2] = v; r[3] = (rs, hs, n, m)
for par, r in res.items():
    print(par, "n: cases", r[0], "; of them with m above", 36 if par == "odd" else 144, ":", r[4], "; fails", r[1],
          "; largest B^2*m/4^m:", float(r[2]), "at (residues, multiplicities, n, m)", r[3])
