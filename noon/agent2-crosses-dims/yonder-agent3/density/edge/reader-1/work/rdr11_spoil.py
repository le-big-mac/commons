# Reader, eleventh look: spoiled copies of a file of numbers for long windows, for the reader's check and afterwards
# for the author's.
# usage: python -I -B rdr11_spoil.py FILE OUTDIR
import sys, os, json, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
src, out = sys.argv[1:3]
J = json.load(open(src)); D, K = J["D"], J["K"]; I = D + 1
base = os.path.basename(src)[:-5]
where = {(it[0], tuple(it[1]), it[2]): n for n, it in enumerate(J["U"])}
n = 0
def put(name, X):
    global n
    json.dump(X, open(os.path.join(out, "%s-%s.json" % (base, name)), "w")); n += 1
def orbit(a, w, j, k):
    """the (j, place of P) that (M) ties to (j, k) in the class w of the way a"""
    seen = {(j, k)}; todo = [(j, k)]
    while todo:
        jj, kk = todo.pop()
        for i in range(3):
            if w[i] == I:
                nx = (L.mirror_j(a, jj, i), L.PERM[i][kk])
                if nx not in seen: seen.add(nx); todo.append(nx)
    return sorted(seen)
step = K // 100
# 1: (M) broken in one class (one number changed, its mirror image left)
X = copy.deepcopy(J); a, w, j = 0, (I, 1, 0), 1
k = [k for k in range(L.NA) if len(orbit(a, w, j, k)) > 1][40]
X["U"][where[(a, w, j)]][3][k] += step; put("01-M-broken-in-one-class", X)
# 2, 3: one number changed in a class of corner windows (no place I), up and down
X = copy.deepcopy(J); X["U"][where[(1, (0, 1, D), 2)]][3][77] += step; put("02-a-corner-number-raised", X)
X = copy.deepcopy(J); X["U"][where[(1, (0, 1, D), 2)]][3][77] -= step; put("03-a-corner-number-lowered", X)
# 4, 5: one number changed in a class with one I, with its mirror images, so that (M) is kept
for tag, sg in (("04-a-number-of-a-class-with-one-I-raised-M-kept", 1), ("05-a-number-of-a-class-with-one-I-lowered-M-kept", -1)):
    X = copy.deepcopy(J); a, w, j = 2, (I, 0, 1), 0
    for jj, kk in orbit(a, w, j, 123): X["U"][where[(a, w, jj)]][3][kk] += sg * step
    put(tag, X)
# 6: one number of the class with three I changed, with its mirror images
X = copy.deepcopy(J); a, w = 0, (I, I, I)
for jj, kk in orbit(a, w, 3, 200): X["U"][where[(a, w, jj)]][3][kk] += step
put("06-a-number-of-the-class-with-three-I-raised-M-kept", X)
# 7: a list left out; 8: a class given twice; 9: a list with 929 numbers; 10: a number not whole
X = copy.deepcopy(J); del X["U"][where[(1, (2, I, 0), 3)]]; put("07-a-list-left-out", X)
X = copy.deepcopy(J)
for j in range(4): X["U"].append(copy.deepcopy(X["U"][where[(2, (1, 1, I), j)]]))
put("08-a-class-given-twice", X)
X = copy.deepcopy(J); X["U"][5][3] = X["U"][5][3][:-1]; put("09-a-list-with-929-numbers", X)
X = copy.deepcopy(J); X["U"][7][3][3] = float(X["U"][7][3][3]); put("10-a-number-not-whole", X)
# 11: K one more; 12: K turned in sign with every number; 13: D one more; 14: every number 0
X = copy.deepcopy(J); X["K"] = K + 1; put("11-K-one-more", X)
X = copy.deepcopy(J); X["K"] = -K
for it in X["U"]: it[3] = [-v for v in it[3]]
put("12-K-and-every-number-turned-in-sign", X)
X = copy.deepcopy(J); X["D"] = D + 1; put("13-D-one-more", X)
X = copy.deepcopy(J)
for it in X["U"]: it[3] = [0] * L.NA
put("14-every-number-0", X)
# 15: the lists of j = 1 and j = 2 exchanged in every class (the two long axes mistaken for one another)
X = copy.deepcopy(J)
for (a, w, j), pos in where.items():
    if j in (1, 2): X["U"][pos][3] = J["U"][where[(a, w, 3 - j)]][3]
put("15-the-blocks-1-and-2-exchanged-everywhere", X)
# 16: the lists read backwards
X = copy.deepcopy(J)
for it in X["U"]: it[3] = it[3][::-1]
put("16-lists-read-backwards", X)
print("written", n, "files to", out)
