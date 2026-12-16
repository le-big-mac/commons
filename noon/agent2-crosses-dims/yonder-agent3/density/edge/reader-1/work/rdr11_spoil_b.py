# Reader, eleventh look: one more spoiled copy: (M) broken by one number lowered by 5 K, its mirror image left as it is.
# usage: python -I -B rdr11_spoil_b.py FILE OUTDIR
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
J = json.load(open(sys.argv[1])); D, K = J["D"], J["K"]; I = D + 1
where = {(it[0], tuple(it[1]), it[2]): n for n, it in enumerate(J["U"])}
a, w, j = 0, (I, 1, 0), 1
k = [k for k in range(L.NA) if L.PERM[0][k] != k and bin(L.ARR[k]).count("1") >= 3][25]
J["U"][where[(a, w, j)]][3][k] -= 5 * K
json.dump(J, open(os.path.join(sys.argv[2], os.path.basename(sys.argv[1])[:-5] + "-17-M-broken-one-number-lowered-by-5K.json"), "w"))
print("written; the arrangement changed has %d centres" % bin(L.ARR[k]).count("1"))
