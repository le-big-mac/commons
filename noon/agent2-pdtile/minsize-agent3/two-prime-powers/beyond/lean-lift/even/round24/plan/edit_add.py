"""Replacements in plan24.addendum.md before it is appended (each old text must stand exactly once).
usage: edit_add.py"""
R = [
("- Six expectations written before six runs in this part, for twenty-four to twenty-eight elements; all six came exactly. That is evidence for the calculus of 9.1, not a proof of it.",
 "- Five expectations written before five runs in this part, for twenty-four to twenty-eight elements (with the two of part 3.3: seven); all came exactly. That is evidence for the calculus of 9.1, not a proof of it."),
("- *the even kind*: the constants are even; in every class modulo 25 of D the three parts have numbers of elements of one parity. Pairs can have every pattern of this kind. The one that",
 "- *the even kind*: the constants are even; in every class modulo 25 of D the three parts have numbers of elements of one parity. Pairs can have every pattern of this kind in which the classes modulo 25 of D have even sizes; with a class modulo 25 of odd size (three single elements, one in each K) D has no signing bad at 25 alone, which costs the whole line at 25 (10368 and more at these sizes), and where I worked it out (a class of twelve as (3,3,2,2,2)) it has no more ways than the pairs' pattern [by hand]. The one that"),
("In a full class D the numbers of elements of K_a, K_b, K_c in D then have parities (5 − k, k, k) for some k: one of them is odd. Every class that is not full gives each K an even number (equal sums with the third part, or with 0). The classes modulo 3^j have even sizes.",
 "In a full class D the numbers of elements of K_a, K_b, K_c in D then have parities (5 − k, k, k) for some k: one of them is odd. Every class of even size that is not full gives each K an even number (its constants are 0, so in each of its classes modulo 25 the three parts have one parity, and the parts of the other classes of the tree have sum 0 there). The classes modulo 3^j have even sizes."),
("On my walk from the finished construction 3 moves of 100 kept the gain.",
 "On my walk from the finished construction 518 of 8410 moves kept the gain."),
("the table of how many elements of each class of the tree lie in each class modulo 25 (a few thousand tables per list at these sizes), valued",
 "the table of how many elements of each class of the tree lie in each class modulo 25 (a list that can be written out; I did not count it), valued"),
("which six runs at twenty-four to twenty-eight bore out and nothing proves.",
 "which five runs at twenty-four to twenty-eight bore out and nothing proves."),
]
s = open('plan24.addendum.md').read()
for old, new in R:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
open('plan24.addendum.md', 'w').write(s)
print('%d replacements made' % len(R))
