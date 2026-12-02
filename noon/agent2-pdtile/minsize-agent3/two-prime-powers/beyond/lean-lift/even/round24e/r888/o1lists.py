"""Role R888, last replacements.  The heavy lists that occur in case (O1c) of Statement O1 (two unions that are one full
group (5,5,2,2,2) at one level, the third union neither large nor such): the referees' remark at their second looks."""
import itertools
from s888 import comps, LARGE
P5 = sorted(set(itertools.permutations((5, 5, 2, 2, 2)))); LP = {q for s in LARGE for q in itertools.permutations(s)}
ALL = list(comps(8, (8, 8, 8, 8, 8))); lists = {}
for k1 in ALL:
    part = [tuple(a - b for a, b in zip(s, k1)) for s in P5 if all(a >= b for a, b in zip(s, k1))]
    for k2 in part:
        for k3 in part:
            tot = tuple(a + b + c for a, b, c in zip(k1, k2, k3)); third = tuple(a + b for a, b in zip(k2, k3))
            if all(x % 2 == 0 for x in tot) and third not in LP and third not in P5:
                L = tuple(sorted(tot, reverse=True)); lists[L] = lists.get(L, 0) + 1
print('heavy lists in (O1c) (list, ways):', sorted(lists.items(), reverse=True))
assert sorted(lists) == sorted([(6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (10, 6, 4, 2, 2), (10, 8, 2, 2, 2)]) and max(max(L) for L in lists) <= 10
print('o1lists: six lists, none with a class of twelve or more (asserted); ways in all:', sum(lists.values()))
