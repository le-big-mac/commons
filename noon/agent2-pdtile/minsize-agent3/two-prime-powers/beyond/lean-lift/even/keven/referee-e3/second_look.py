# Second look.  (A) The first report's instance for §7 (b): Lambda({7}) beside a chain layer of 5 on Z_105.
#     In which case of the two pairs of 3 do its NEW values at 35 and at 105 arise?
# (B) An instance UNDER Proposition R's hypotheses in which D_1 carries a value at a divisor with two primes >= 5:
#     Lambda({5,7}) on Z_3675 = 3*25*49 over D_1 = 105*{5,10,...,30, 7,14,21,28} (ten single elements; reduced modulo
#     1225 and divided by 35 it is 3*(the multiples of 5 and of 7 on Z_35), which has a new value at 35 when each family has
#     one sign).  A sample of states of the eight R-pairs (the all-zero state among them) x all 9 states of the two
#     pairs of 3 x all 1024 states of D_1: the four cases divisor by divisor (testR.check), and by case the weight of
#     the states with a value at 1225 that is met at no smaller divisor.
import random, itertools, sys
import numpy as np
from fractions import Fraction as F
from ev import *
from testR import build, check

def new_at(ex, val, ds, d):
    j = ds.index(d)
    new = ex[:, j].copy()
    for i in range(j):
        new &= ~(ex[:, i] & (val[:, i] == val[:, j]))
    return new

print("=== (A) ===")
L = 105
res = [crt([(1, 3), (1, 7), (0, 5)]), crt([(2, 3), (1, 7), (0, 5)])] + [crt([(0, 3), (c, 7), (0, 5)]) for c in range(2, 7)] + [crt([(0, 3), (0, 7), (c, 5)]) for c in range(1, 5)]
groups = [(x, 2) for x in res]
S, W = states_of(groups); ds = divisors(L); ex, val = values(L, groups, S, ds)
s1 = S[:, 0].astype(int); s2 = S[:, 1].astype(int)
cases = {"(i)": (s1 == 0) & (s2 == 0), "(ii)": (s1 == -s2) & (s1 != 0), "(iii)": (s1 == s2) & (s1 != 0), "(iv)": (s1 == 0) ^ (s2 == 0)}
tot = int(W.sum())
for d in (35, 105):
    nw = new_at(ex, val, ds, d)
    print(f"Z_105, pairs at {res}: value at {d} met at no smaller divisor: total {F(int(W[nw].sum()), tot)}; by case of the two pairs of 3:",
          {c: str(F(int(W[nw & m].sum()), tot)) for c, m in cases.items()})

print("=== (B) ===")
rng = random.Random(int(sys.argv[1]))
L, groups, qs, Ridx, d1idx, kind = build(rng, 1, {5: 2, 7: 2}, 0, 1)
assert L == 3675 and len(groups) == 10
ts = [5, 10, 15, 20, 25, 30, 7, 14, 21, 28]
for t in ts:
    d1idx.append(len(groups)); groups.append(((105 * t) % L, 1))
assert all(x % 3 == 0 and x % 5 == 0 and x % 7 == 0 for x, _ in groups[10:])
ds = divisors(L)
rstates = [(0,) * 8]
for a in (2, -2):
    rstates += [(a,) * 3 + (0,) * 5, (0,) * 3 + (a,) * 5, (a,) * 8, (a,) * 3 + (-a,) * 5]
for _ in range(int(sys.argv[2])):
    rstates.append(tuple(rng.choice([-2, 0, 0, 2]) for _ in range(8)))
    rstates.append((0, 0, 0) + tuple(rng.choice([-2, 0, 2]) for _ in range(5)))
    rstates.append(tuple(rng.choice([-2, 0, 2]) for _ in range(3)) + (0,) * 5)
rstates = sorted(set(rstates))
D1S = np.array(list(itertools.product([-1, 1], repeat=10)), dtype=np.int8)
pst = [(a, b) for a in (-2, 0, 2) for b in (-2, 0, 2)]
tot = 0; bad = 0; setbad = 0; ccount = {"i": 0, "ii": 0, "iii": 0, "iv": 0}
new1225 = {"(i)": 0, "(ii)": 0, "(iii)": 0, "(iv)": 0}; new1225_allzero = {"(i)": 0, "(ii)": 0, "(iii)": 0, "(iv)": 0}
B = 12
for a in range(0, len(rstates), B):
    blk = rstates[a:a + B]
    rows = []
    for rs in blk:
        for (p1, p2) in pst:
            S = np.zeros((D1S.shape[0], 20), dtype=np.int8)
            S[:, 0] = p1; S[:, 1] = p2; S[:, 2:10] = np.array(rs, dtype=np.int8)[None, :]; S[:, 10:] = D1S
            rows.append(S)
    S = np.vstack(rows); W = np.ones(S.shape[0], dtype=np.int64)
    nbad, notd, sb, lb, cnt, wcnt, npr, _ = check(L, groups, qs, Ridx, d1idx, S, W)
    tot += npr; bad += nbad + notd; setbad += sb
    for c in ccount: ccount[c] += cnt[c]
    ex, val = values(L, groups, S, ds)
    nw = new_at(ex, val, ds, 1225)
    s1 = S[:, 0].astype(int); s2 = S[:, 1].astype(int)
    cs = {"(i)": (s1 == 0) & (s2 == 0), "(ii)": (s1 == -s2) & (s1 != 0), "(iii)": (s1 == s2) & (s1 != 0), "(iv)": (s1 == 0) ^ (s2 == 0)}
    allzero = ~np.any(S[:, 2:10] != 0, axis=1)
    for c, m in cs.items():
        new1225[c] += int((nw & m).sum()); new1225_allzero[c] += int((nw & m & allzero).sum())
print(f"Z_{L}: Lambda({{5,7}}) (k=1, m_5=m_7=2; groups {groups[:10]}) over D_1 = single elements at {[x for x,_ in groups[10:]]}:")
print(f"  {len(rstates)} states of the eight R-pairs x 9 states of the two pairs of 3 x all {D1S.shape[0]} states of D_1: {tot} pairs (state, divisor); "
      f"states by case {ccount}; mismatches with the four cases {bad}; set mismatches {setbad}")
print(f"  states with a value at 1225 met at no smaller divisor, by case: {new1225}; of these with all eight R-pairs of sum 0: {new1225_allzero}")
