# Referee's check of an identity that the text does not draw: for B in five classes at level i with the way k,
#   S5(k) = Q_1(k) + Q_2(k) + Q_3(k)   (Q_j the formula of Lemma S888 (d) for the class X_j; 0 where a union misses the sizes),
# and S5(k) > 0 only if TWO of the three unions have large lists.  Over all ways of the thirteen heavy lists and over
# every way (heavy or not) in which two unions have large lists.
from lib888 import s5_formula, Q, lst, add, LARGE

N24 = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (12, 4, 4, 2, 2), (10, 6, 4, 2, 2),
       (14, 4, 2, 2, 2), (16, 2, 2, 2, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (12, 6, 2, 2, 2), (10, 8, 2, 2, 2)]

def rows(total, caps):
    if len(caps) == 1:
        if total <= caps[0]:
            yield (total,)
        return
    for x in range(min(total, caps[0]) + 1):
        for rest in rows(total - x, caps[1:]):
            yield (x,) + rest

def check(k1, k2, k3):
    s = s5_formula(k1, k2, k3)
    q = Q(k1, k2, k3) + Q(k2, k1, k3) + Q(k3, k1, k2)
    assert s == q, (k1, k2, k3, s, q)
    nl = sum(1 for a, b in ((k1, k2), (k1, k3), (k2, k3)) if lst(add(a, b)) in LARGE)
    assert s == 0 or nl >= 2, (k1, k2, k3, s, nl)
    return s, nl

n = 0; pos = 0; one_large = 0
for L in N24:
    for k1 in rows(8, L):
        r1 = tuple(a - b for a, b in zip(L, k1))
        for k2 in rows(8, r1):
            k3 = tuple(a - b for a, b in zip(r1, k2))
            s, nl = check(k1, k2, k3)
            n += 1
            pos += s > 0
            one_large += nl == 1
print("heavy lists:", n, "ways; S5 = Q_1 + Q_2 + Q_3 on each (asserted); S5 > 0 on", pos, "ways, each with two or three large lists (asserted); ways with exactly one large list:", one_large, "(S5 = 0 on each)")
ROWS = list(rows(8, (8,) * 5))
part = {}
for k1 in ROWS:
    for k2 in ROWS:
        if lst(add(k1, k2)) in LARGE:
            part.setdefault(k1, []).append(k2)
m = 0; pos2 = 0
for k1, l2 in part.items():
    for k2 in l2:
        for k3 in l2:
            s, nl = check(k1, k2, k3)
            m += 1
            pos2 += s > 0
print("ways with two unions of large lists (heavy or not):", m, "; the identity on each (asserted); S5 > 0 on", pos2)
