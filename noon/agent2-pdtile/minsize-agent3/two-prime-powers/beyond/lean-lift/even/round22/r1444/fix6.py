def rep(fn, old, new):
    s = open(fn).read(); assert s.count(old) == 1, (fn, old[:40], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part3b5.md', "the first of the three new multisets with 835916 is in the row test's named list and is recounted there with every clause asserted (below).",
    "the three new multisets with 835916 are recounted by `p22.py` with every clause asserted (`named2.out`): each has 835916 bad signings and the pieces of the planner's multiset, 100100 + 2176 + 20592 + 7616, with C of 3-split (10,2,2), |Z(C)| = 572, the list (8,4,4,4,2) at 5 and Y, Z in one class of 5.")
rep('part7.md', "their numbers are \"the search's own count\", and of the multisets with 835916 only the planner's is recounted (by two programs).",
    "their numbers are \"the search's own count\"; the three multisets with 835916 that they met are recounted by my program (part 3 (5)), the planner's by two programs.")
print('text patched (fix6)')
rep('part3c.md', "| Theorem R1444 (i), (iv), Remark P: the sums | no program (arithmetic by hand, checked twice) | - |", "| the sums of every statement (100100; 20880; 2472, 2400; 1408; 10470, 10398; 131450, 131378; the lists of (iii), (iv); Remark P; the numbers of parts 6 and 7) | `sums.py` (output `sums.out`) | - |")
print('table patched (fix6)')
