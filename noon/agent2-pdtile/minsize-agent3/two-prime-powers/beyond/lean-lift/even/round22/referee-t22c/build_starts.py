# Builds multisets of twenty-two elements with first splits (14,6,2), (12,8,2), (10,10,2) from pairs of classes:
# B = 3C  u  (3K + 1)  u  {3p + 2, 3p + 2} on Z_(3n).  Appends lines "n: ..." to starts22.txt.
import sys, refcnt as R, refgen as G
def lift(base, A, n):
    M = G.getmod(n); fb = R.factor(base)
    return sorted(G.elem(M, {p: (a % p ** fb.get(p, 0) if p in fb else 0) for p in M.f}) for a in A)
def three(n, x3):
    M = G.getmod(n); return sorted(G.elem(M, {**{p: 0 for p in M.f if p != 3}, 3: x}) for x in x3)
def B(n, C, K, p=0):
    return 3 * n, sorted([3 * c % (3 * n) for c in C] + [(3 * k + 1) % (3 * n) for k in K] + [(3 * p + 2) % (3 * n)] * 2)
T14 = [97,97,127,127,298,298,469,469,481,481,500,500,870,870]; T12 = [5,5,22,22,26,26,27,27,29,29,38,38]; N10 = [2,9,15,18,20,21,22,31,33,39]
out = []
out.append(B(2835, lift(945, T14, 2835), three(2835, [0,0,27,27,54,54])))
out.append(B(2835, lift(45, T12, 2835), three(2835, [0,0,0,0,27,27,54,54])))
out.append(B(405, lift(45, T12, 405), three(405, [0,0,0,0,27,27,54,54])))
out.append(B(405, sorted(9 * c for c in N10), three(405, [0,0,3,3,6,6,1,1,2,2])))
out.append(B(405, lift(45, N10, 405), three(405, [0,0,27,27,54,54,9,9,18,18])))
with open('starts22.txt', 'a') as f:
    f.write("# built from the referee's pairs of classes (build_starts.py)\n")
    for n, b in out: f.write("%d: %s\n" % (n, ", ".join(str(x) for x in b)))
print(len(out), "starts appended")
