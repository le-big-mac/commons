"""W18, Proposition 7 (d): the largest value of
F = q1*r2 + min(q3,r3) + p1*r3 + min(p2,r2) + p2*q3 + min(p1,q1)
over non-negative integers with p1+p2 <= 4, q1+q3 <= 4, r2+r3 <= 4, by case."""
import itertools
best_all = 0; best_not_all4 = 0; best_rest = 0; arg = None; special = 0
R = range(5)
for p1, p2, q1, q3, r2, r3 in itertools.product(R, repeat=6):
    if p1 + p2 > 4 or q1 + q3 > 4 or r2 + r3 > 4: continue
    F = q1 * r2 + min(q3, r3) + p1 * r3 + min(p2, r2) + p2 * q3 + min(p1, q1)
    best_all = max(best_all, F)
    if p1 + p2 == 4 and q1 + q3 == 4 and r2 + r3 == 4: continue          # n = (8,8,8): Proposition 7 (b)
    best_not_all4 = max(best_not_all4, F)
    sp = (q1 == 4 and r2 == 4) or (p1 == 4 and r3 == 4) or (p2 == 4 and q3 == 4)   # two sets of four inside the two classes that are not shared
    if sp:
        # then the third set is empty (proof): its two numbers are 0
        third0 = (q1 == 4 and r2 == 4 and p1 == p2 == 0) or (p1 == 4 and r3 == 4 and q1 == q3 == 0) or (p2 == 4 and q3 == 4 and r2 == r3 == 0)
        if third0: special = max(special, F)
        continue
    if F > best_rest: best_rest = F; arg = (p1, p2, q1, q3, r2, r3)
print('largest F with no condition:', best_all)
print('largest F when the three sums are not all 4:', best_not_all4)
print('largest F when moreover no two of the sets are sets of four inside the two classes that they do not share:', best_rest, 'for instance at (p1,p2,q1,q3,r2,r3) =', arg)
print('largest F in that special case with the third set empty:', special)
assert best_rest <= 18 and special <= 18
