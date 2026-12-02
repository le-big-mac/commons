# The record of twenty-four of the common brief (section 43): its 3-split, the class of twenty, and the classes modulo 5, 25, 7, 11.
from collections import Counter
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
n = 467775
assert n == 3**5 * 5**2 * 7 * 11 and len(B) == 24
j = 1
while len(set(b % 3**j for b in B)) == 1:
    j += 1
cl = Counter(b % 3**j for b in B)
print("split level", j, "classes modulo 3^j:", sorted(cl.values(), reverse=True))
big = max(cl, key=cl.get)
C = [b for b in B if b % 3**j == big]
PP = [b for b in B if b % 3**j != big]
print("class of", len(C), "; the four others:", PP)
for q in (5, 25, 7, 11):
    cb = Counter(b % q for b in B)
    cc = Counter(b % q for b in C)
    print("modulo", q, ": B", sorted(cb.values(), reverse=True), "; C", sorted(cc.values(), reverse=True),
          "; classes of C met:", len(cc), "of", q, "; residues of the four others:", sorted(b % q for b in PP))
# classes of six of B modulo 5 inside C, their classes modulo 25
c5 = Counter(b % 5 for b in B)
for r, k in sorted(c5.items()):
    inC = [b for b in C if b % 5 == r]
    print("class", r, "modulo 5: size in B", k, ", in C", len(inC), ", sizes modulo 25 in C:", sorted(Counter(b % 25 for b in inC).values(), reverse=True))
