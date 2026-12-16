# Reader, fourteenth look: every T(a, w) and every T0(t) of my check against the author's record, and one more
# spoiled copy (a corner number raised by half of K) through my check.
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
from fractions import Fraction as Fr
path, rec = sys.argv[1:3]
D, K, U, T, T0, poly = L.check(path)
R = json.load(open(rec))
print("author's record: %d values T, %d values T0; the first of each: %s ... ; %s ..." % (len(R["T"]), len(R["T0"]), str(R["T"][0])[:40], str(R["T0"][0])[:40]))
tT = {(a, tuple(w)): v for a, w, v in R["T"]}
tT0 = {tuple(t): v for t, v in R["T0"]}
print("T: mine %d, the same keys: %s, differing values: %d" % (len(T), set(T) == set(tT), sum(1 for k in T if T[k] != tT.get(k))))
print("T0: mine %d, the same keys: %s, differing values: %d" % (len(T0), set(T0) == set(tT0), sum(1 for k in T0 if T0[k] != tT0.get(k))))
print("T that are exactly 0: %d of %d; T0 that are exactly 0: %d of %d; negative T: %d; negative T0: %d" % (sum(1 for v in T.values() if v == 0), len(T), sum(1 for v in T0.values() if v == 0), len(T0), sum(1 for v in T.values() if v < 0), sum(1 for v in T0.values() if v < 0)))
# one more spoiled copy, in memory: a corner number raised by half of K
key = (2, (1, 0, 2), 1)
old = U[key][311]
U[key] = list(U[key]); U[key][311] = old + K // 2
T2 = L.all_T(D, U); T02 = L.all_T0(D, K, U); p2 = L.polynomial(D, K, T2, T02)
print("a corner number (way 2, class (1, 0, 2), block 1, arrangement 311: %s of K) raised by half of K: (M) fails in %d cases; coefficients: %s" % (L.cut(Fr(old, K), 6), len(L.test_M(D, U)), {("N" + "".join(map(str, k))): L.cut(Fr(v, K), 9) for k, v in p2.items()}))
