# Copy of referee u22b (item 7): design 1 with 125 in the modulus, so that the twenty-two elements are different.
import sys
import fam14
B = fam14.bases()
tab, mods = B["beta 1: 13 as (6,3,3,1^10)"]
tab = [r[:] for r in tab]
for r in range(4):
    tab[15 + 2 * r][0] += 25          # the second element of each class of two: the same class modulo 25, another modulo 125
s = fam14.run(tab, [125] + mods[1:], "beta 1 with 125 (elements all different)")
A, n = fam14.build(tab, [125] + mods[1:])
print("different elements:", len(set(A)), "of", len(A))
print("no assertion failed")
