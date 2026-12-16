# Reader, thirteenth look: what a small file holds, held against the full file that the reader checked.
# usage: python -I -B rdr13_small.py SMALL.json FULL.json
import sys, json, itertools, math
from fractions import Fraction as Fr
S = json.load(open(sys.argv[1])); F = json.load(open(sys.argv[2]))
D, K = F["D"], F["K"]; I = D + 1
print("small file: keys %s; D = %s; classes %d; the full file: D = %d, K of %d digits, %d lists" % (sorted(S), S["D"], len(S["classes"]), D, len(str(K)), len(F["U"])))
full = {(a, tuple(w), j): nums for a, w, j, nums in F["U"]}
# the classes of the full file up to the six orders of the axes (a mirror of an axis with a numbered label is no symmetry of the labels)
orb = {}
for a in range(3):
    for w in itertools.product(range(I + 1), repeat=3):
        imgs = set()
        for p in itertools.permutations(range(3)):
            imgs.add(([i for i in range(3) if p[i] == a][0], tuple(w[p[i]] for i in range(3))))
        orb[(a, w)] = min(imgs)
canon = sorted(set(orb.values()))
have = sorted((a, tuple(lab)) for a, lab, lists in S["classes"])
print("classes of the full file up to the orders of the axes: %d; the small file's classes are exactly the least of each: %s; none twice: %s" % (len(canon), have == canon, len(set(have)) == len(have)))
nlists = sorted(set(len(lists) for a, lab, lists in S["classes"])); nnum = sorted(set(len(l) for a, lab, lists in S["classes"] for l in lists))
allstr = all(isinstance(s, str) for a, lab, lists in S["classes"] for l in lists for s in l)
lowest = True; same = True; whole = 0; frac = 0; den = 216
for a, lab, lists in S["classes"]:
    for j, l in enumerate(lists):
        u = full[(a, tuple(lab), j)]
        for k, s in enumerate(l):
            if "/" in s:
                p, q = s.split("/"); frac += 1
                if math.gcd(int(p), int(q)) != 1 or int(q) <= 1: lowest = False
            else: whole += 1
            f = Fr(s); den = den * f.denominator // math.gcd(den, f.denominator)
            if f * K != u[k]: same = False
print("each class has %s lists of %s entries, every entry a text: %s; %d written as p/q and %d as whole numbers; every p/q in lowest terms: %s" % (nlists, nnum, allstr, frac, whole, lowest))
print("every entry times K is the full file's number of the same class, j and arrangement: %s; the least whole number that 216 and every denominator divide is the full file's K: %s" % (same, den == K))
