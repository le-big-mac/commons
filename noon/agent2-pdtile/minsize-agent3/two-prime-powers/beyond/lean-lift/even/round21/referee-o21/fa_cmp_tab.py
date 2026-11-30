# Copy A of the referee: my tables (fa_lib.py, from the text) against ALL entries of the author's tables as his
# programs compute them (round21/o21/tab21.py imported, nothing written there), structure by structure.
import sys
sys.path.insert(0, "/home/agent3/lean/lift-check/even/round21/o21")
import tab21 as A
from fa_lib import Level, OM5, OMALL, N5, NALL, parts, tool1_bound

M = 21
tot = 0
diff = 0
for q, om, n, rule, theirs in ((7, OM5, N5, True, A.T7_21_first), (11, OMALL, NALL, False, A.T11_21),
                               (13, OMALL, NALL, False, A.T13_21), (17, OMALL, NALL, False, A.T17_21),
                               (19, OMALL, NALL, False, A.T19_21)):
    L = Level(q, om, n, rule)
    mine = {}
    for g in range(q, M + 1):
        for G in parts(g, q):
            mine[(G, M - g)] = L.bound(G, M - g)
    assert set(mine) == set(theirs), (q, len(mine), len(theirs))
    d = [(k, mine[k], theirs[k]) for k in mine if mine[k] != theirs[k]]
    tot += len(mine)
    diff += len(d)
    print("level of %d: structures %d, numbers that differ %d %s" % (q, len(mine), len(d), d[:5]))
# the level of 5: every structure of the author's table against Tool 1 computed by my function
d5 = 0
for (fulls, R), v in A.T5_21.items():
    mineval = tool1_bound([tuple(g) for g in fulls], R)
    if mineval != v:
        d5 += 1
        if d5 <= 5:
            print("  level of 5 differs:", fulls, R, v, mineval)
print("level of 5: structures in the author's table %d, numbers that differ %d" % (len(A.T5_21), d5))
print("the author's typed lists against the text's: OM5", A.OM5 == OM5 if hasattr(A, "OM5") else "no such name",
      "; N5", A.N5 == N5 if hasattr(A, "N5") else "no such name",
      "; OMANY", A.OMANY == OMALL if hasattr(A, "OMANY") else "no such name",
      "; NANY", A.NANY == NALL if hasattr(A, "NANY") else "no such name")
print("in all: %d structures of the levels of 7, 11, 13, 17, 19 compared, %d differ" % (tot, diff))
