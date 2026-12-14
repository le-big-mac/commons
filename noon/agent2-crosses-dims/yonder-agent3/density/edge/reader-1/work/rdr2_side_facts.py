# Reader, second look: side facts.
import sys, os, json, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr2_boxlib as bl
tab = bl.Table(sys.argv[1], 4)          # the first addendum's table, width 4
# (a) the three-slice walk of width 4 under the addendum's own table: the mean of 63 L
J = json.load(open(sys.argv[2])); cells = [tuple(c) for c in J["cells"]]
for wk in J["walks"]:
    sl = [[cells[i] for i in range(len(cells)) if m >> i & 1] for m in wk]
    L = len(sl); tot = 0; worst = None
    for j in range(L):
        reg = [(x, t, z) for t in (0, 1, 2) for (x, z) in sl[(j + t) % L]]
        tot += bl.L_from_region(tab, reg)
    print("walk of", L, "slices", sl, ": the sum of 63 L with the addendum's table =", Fr(tot, tab.S), " mean", Fr(tot, tab.S * L))
# (b) how large can 63 L be without its two G terms?  (over every filling of the corner beam 4 by 4 by 3)
def dist(a, b): return abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs(a[2]-b[2])
region = [(x, t, z) for t in (0, 1, 2) for x in (1, 2, 3, 4) for z in (1, 2, 3, 4)]
class Zero(dict):
    def __missing__(self, k): return 0
zt = bl.Table(sys.argv[1], 4); zt.G = Zero()
lo = hi = 0; cur = []; n = 0
def rec(k):
    global lo, hi, n
    if k == len(region):
        v = bl.L_from_region(zt, cur) // zt.S; n += 1
        lo = min(lo, v); hi = max(hi, v); return
    rec(k + 1)
    c = region[k]
    if all(dist(c, d) >= 3 for d in cur):
        cur.append(c); rec(k + 1); cur.pop()
rec(0)
print("63 L without its G terms, over the", n, "fillings of the corner beam: from", lo, "to", hi)
big = max(-lo, hi) + 2 * 2000
print("with entries of G of size 2,000 at most: |63 L| <=", big, "; so with Phi(empty) = 0, |Phi| <= 2*21 + 2*%d = %d" % (big, 42 + 2 * big))
# (c) Theorem 7 against Theorem 6 and the plain count, for cubes
for a in range(8, 200):
    t6 = Fr(a**3, 7) + Fr(4, 21) * 3 * a + 159; t7 = Fr(a**3, 7) + Fr(4, 175) * 3 * a + 228; pl = Fr(a**3 + 6 * a * a, 7)
    if a in (16, 17, 137, 138): print("cube of side", a, ": plain", float(pl - Fr(a**3, 7)), " Theorem 6", float(t6 - Fr(a**3, 7)), " Theorem 7", float(t7 - Fr(a**3, 7)), " (surplus over a seventh)")
first7 = min(a for a in range(8, 400) if Fr(4, 175) * 3 * a + 228 < Fr(6 * a * a, 7)); first76 = min(a for a in range(8, 400) if Fr(4, 175) * 3 * a + 228 < Fr(4, 21) * 3 * a + 159)
print("Theorem 7 below the plain count from cube side", first7, "; below Theorem 6 from cube side", first76)
print("4/175 =", float(Fr(4, 175)), " 1/91 =", float(Fr(1, 91)), " ratio", float(Fr(4, 175) / Fr(1, 91)), "; 1/25 against 1/52: ratio", 52 / 25)
