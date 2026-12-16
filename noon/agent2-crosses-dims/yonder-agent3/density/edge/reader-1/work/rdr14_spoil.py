# Reader, fourteenth look: three spoiled copies of the theorem's new file, for my own check.
# usage: python -I -B rdr14_spoil.py FILE OUTDIR
import sys, os, json, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
src, out = sys.argv[1:3]
J = json.load(open(src)); D, K = J["D"], J["K"]; I = D + 1
where = {(it[0], tuple(it[1]), it[2]): n for n, it in enumerate(J["U"])}
def orbit(a, w, j, k):
    seen = {(j, k)}; todo = [(j, k)]
    while todo:
        jj, kk = todo.pop()
        for i in range(3):
            if w[i] == I:
                nx = (L.mirror_j(a, jj, i), L.PERM[i][kk])
                if nx not in seen: seen.add(nx); todo.append(nx)
    return sorted(seen)
step = K // 1000
# a: (M) broken in one class with two I (one number changed, its mirror images left)
X = copy.deepcopy(J); a, w, j = 1, (I, 2, I), 2
k = [k for k in range(L.NA) if len(orbit(a, w, j, k)) > 1][17]
X["U"][where[(a, w, j)]][3][k] -= 1
json.dump(X, open(os.path.join(out, "spoiled-a-M-broken-by-one-unit.json"), "w"))
# b: one number of a corner class raised by a thousandth of K
X = copy.deepcopy(J); X["U"][where[(2, (1, 0, 2), 1)]][3][311] += step
json.dump(X, open(os.path.join(out, "spoiled-b-a-corner-number-raised.json"), "w"))
# c: one number of a class with one I lowered with its mirror images ((M) kept)
X = copy.deepcopy(J); a, w = 0, (1, I, 2)
for jj, kk in orbit(a, w, 1, 402): X["U"][where[(a, w, jj)]][3][kk] -= step
json.dump(X, open(os.path.join(out, "spoiled-c-a-number-of-a-class-with-one-I-lowered-M-kept.json"), "w"))
# d: the numbers of the theorem's file and the K of the ninth addendum's file (a smaller K: every ceiling would look larger or smaller)
X = copy.deepcopy(J); X["K"] = K + 216
json.dump(X, open(os.path.join(out, "spoiled-d-K-216-more.json"), "w"))
print("written 4 files")
