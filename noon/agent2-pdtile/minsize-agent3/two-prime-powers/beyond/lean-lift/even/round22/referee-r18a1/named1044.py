# The named multiset with 3-split (10,4,4) and |Z(C)| = 8458: the classes modulo 5 of the two unions of fourteen
# (the class of ten with one class of four), and the pieces of |Z(C)|.
import numpy as np
import reflib as L
n = 2835
C = [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]
pc = L.pieces(C, n)
cls = pc['cls']
print("3-split", [len(c) for c in cls], "split level", pc['j0'], "|Z(C)| =", int(pc['Z'].sum()))
def sizes(els, q):
    d = {}
    for x in els:
        d[x % q] = d.get(x % q, 0) + 1
    return sorted(d.values(), reverse=True)
ten = [C[i] for i in cls[0]]
for t in (1, 2):
    A = ten + [C[i] for i in cls[t]]
    print("class of ten with class", t, ": sizes modulo 5:", sizes(A, 5), " modulo 7:", sizes(A, 7))
print("the eighteen modulo 5:", sizes(C, 5), " the class of ten modulo 5:", sizes(ten, 5))
pt = L.pieces(ten, n)
print("class of ten: 3-split", [len(c) for c in pt['cls']], " |O*| =", int(((pt['II'] | pt['III']) & ~pt['F0']).sum()))
s = [L.sigma(18, c) for c in cls]
eq = (s[0] == s[1]) & (s[1] == s[2])
E = eq & ~pc['F0']
Sp = pc['II'] & ~pc['F0'] & ~eq
print("|E| =", int(E.sum()), " |S'| =", int(Sp.sum()), " |S' & Z| =", int((Sp & pc['Z']).sum()),
      " |III - F_0| =", int((pc['III'] & ~pc['F0']).sum()), " |Z & N'| =", int((pc['Z'] & pc['N']).sum()))
assert int(pc['Z'].sum()) == 6960 + 130 + 1368 == 8458
