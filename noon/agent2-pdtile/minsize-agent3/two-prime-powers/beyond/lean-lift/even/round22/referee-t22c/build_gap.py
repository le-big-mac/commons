# Multisets of twenty-two elements with an EMPTY level of 3 below the first split: B = 9C  u  (9K + 1)  u  {2, 2} on Z_(9n).
# Then a class is bad at 9e exactly if it is bad at e, so every pair of the lemma's definition counts in III(B).
import refcnt as R, refgen as G
def lift(base, A, n):
    M = G.getmod(n); fb = R.factor(base)
    return sorted(G.elem(M, {p: (a % p ** fb.get(p, 0) if p in fb else 0) for p in M.f}) for a in A)
def three(n, x3):
    M = G.getmod(n); return sorted(G.elem(M, {**{p: 0 for p in M.f if p != 3}, 3: x}) for x in x3)
def B(n, C, K):
    return 9 * n, sorted([9 * c % (9 * n) for c in C] + [(9 * k + 1) % (9 * n) for k in K] + [2, 2])
T14 = [97,97,127,127,298,298,469,469,481,481,500,500,870,870]; T12 = [5,5,22,22,26,26,27,27,29,29,38,38]; N10 = [2,9,15,18,20,21,22,31,33,39]
out = [B(2835, lift(945, T14, 2835), three(2835, [0,0,27,27,54,54])),
       B(405, lift(45, T12, 405), three(405, [0,0,0,0,27,27,54,54])),
       B(405, sorted(9 * c for c in N10), three(405, [0,0,3,3,6,6,1,1,2,2])),
       B(405, [6,27,45,54,60,63,66,93,117,369], [83,83,198,198,298,298,298,298,333,333])]
with open('gap22.txt', 'w') as f:
    f.write("# built with an empty level of 3 below the first split (build_gap.py)\n")
    for n, b in out: f.write("%d: %s\n" % (n, ", ".join(str(x) for x in b)))
print(len(out), "multisets written")
