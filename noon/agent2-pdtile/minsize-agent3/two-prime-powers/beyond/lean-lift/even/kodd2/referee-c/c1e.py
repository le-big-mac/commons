# Referee: C1 (a) against the description of Proposition B (all flat sets F, all sign vectors e, all odd subsets S:
# the number of different sums), and C1 (e): the minimal sets of primes <= 61 with a vanishing signed sum.
import itertools
from fractions import Fraction as Fr
from c1num import K_family, primes_upto, f

def K_def(P):
    P = list(P); tot_o = Fr(0); tot_s = Fr(0)
    for k in range(len(P)+1):
        for F in itertools.combinations(P, k):
            w = Fr(1)
            for p in P: w *= f(p) if p in F else 1 - f(p)
            no = ns = 0
            for e in itertools.product((1, -1), repeat=len(F)):
                odd = set(); even = set()
                for m in range(1 << len(F)):
                    s = sum(e[i]*F[i] for i in range(len(F)) if m >> i & 1)
                    (odd if bin(m).count('1') % 2 else even).add(s)
                assert not (odd & even)
                no += len(odd); ns += len(even)
            tot_o += w*Fr(no, 2**len(F)); tot_s += w*Fr(ns, 2**len(F))
    return tot_o, tot_s

sets = [[3, 5], [3, 5, 7], [3, 5, 7, 11], [3, 5, 7, 11, 13], [3, 5, 7, 11, 13, 17], [3, 5, 11, 13], [5, 7, 11, 13], [5, 11, 13, 19],
        [3, 7, 13, 17, 19], [3, 5, 7, 13, 23], [3, 5, 11, 13, 19], [5, 7, 11, 13, 17, 19], [3, 5, 7, 11, 13, 17, 19], [7, 11, 13, 17, 23, 29]]
bad = 0
for P in sets:
    a = K_def(P); b = K_family(P)
    ok = (a[0] == b[0] and a[1] == b[1]); bad += not ok
    X = Fr(1); Y = Fr(1)
    for p in P: X *= 1+f(p); Y *= 1-f(p)
    print(P, "K_other", b[0], "same by the description:", ok, " loss against (X-Y)/2:", (X-Y)/2 - b[0])
print("sets:", len(sets), "disagreements:", bad)

# (e) minimal sets with a vanishing signed sum, weight prod f_p >= 2^-48, primes <= 61
ps = primes_upto(61)
def has_zero(S):
    tot = sum(S)
    if tot % 2: return False
    reach = 1
    for p in S: reach |= reach << p
    return bool(reach >> (tot//2) & 1)
found = []
def rec(i, S, wt):
    if len(S) >= 2 and has_zero(S):
        # minimal: no proper subset with a vanishing signed sum
        if not any(has_zero(T) for k in range(2, len(S)) for T in itertools.combinations(S, k)):
            found.append((wt, tuple(S)))
        return     # supersets are not minimal
    for j in range(i, len(ps)):
        p = ps[j]
        if wt + p - 2 <= 60: rec(j+1, S+[p], wt + p - 2)
rec(0, [], 0)
found.sort()
print("minimal sets with prod f_p >= 2^-48:", sum(1 for w, S in found if w <= 48), "; sizes:", sorted(set(len(S) for w, S in found if w <= 48)))
for w, S in found:
    if w <= 48: print("  2^-%d" % w, S)
print("minimal sets with 2^-49 >= prod f_p >= 2^-60:", sum(1 for w, S in found if 48 < w <= 60), "; sizes:", sorted(set(len(S) for w, S in found if 48 < w <= 60)))
print("  those with six primes:", [(w, S) for w, S in found if len(S) == 6][:6])
