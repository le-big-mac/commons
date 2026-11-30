s = open('part1.md').read()
a = "By Theorems 2 and 3 a multiset with first split (14,2,2) and more than 57604 bad signings, if there is one, **violates (K°) (hence (K)) and has |N′(B)| > 288**;"
b = "By Theorems 2 and 3 a multiset with first split (14,2,2) and more than 57604 bad signings, if there is one, **violates (K°) (hence (K)) and has |N′(B)| > 288**; more exactly, by Addendum 2′ and Theorem 3 (3): it violates (K°) (ii), or it violates (K°) (i) and its class of fourteen has 3-split (10,2,2) or (9,5); and |N′(B)| > 288, and > 426 if the 3-split of the class of fourteen is neither (10,2,2) nor (9,5);"
assert a in s; s = s.replace(a, b, 1)
open('part1.md', 'w').write(s)
p = open('part3.md').read()
a = "- *Theorem 3:* Bad \\ F_0 ≤ 9238; |Bad \\ (F_0 ∪ E)| ≤ 4·|V(C)| + |S′ \\ N′(B)| + |N′(B)|; if |N′(B)| ≤ 288: Bad \\ F_0 ≤ 8982."
b = "- *Theorem 3:* Bad \\ F_0 ≤ 9238; |Bad \\ (F_0 ∪ E)| ≤ 4·|V(C)| + |S′ \\ N′(B)| + |N′(B)|; if |N′(B)| ≤ 288: Bad \\ F_0 ≤ 8982. *Addendum 2′ and Theorem 3 (3)* (only in the runs with seed 4 and \"named\"): |S′| ≤ 272 (T18's (R4)); if the 3-split of C is neither (10,2,2) nor (9,5): |V(C)| ≤ 570, Bad \\ F_0 ≤ 8966 under (K°) (ii), and Bad \\ F_0 ≤ 8984 if |N′(B)| ≤ 426."
assert a in p; p = p.replace(a, b, 1)
a = "The named multisets (`named.txt`:"
b = "Output of the run with seed 4 (the last version of the test, with the assertions for Addendum 2′ and Theorem 3 (3); `test-fam-4.out`):\n\n```\n@@test-fam-4.out@@\n```\n\nThe named multisets (`named_all.txt`:"
assert a in p; p = p.replace(a, b, 1)
open('part3.md', 'w').write(p)
print('ok')
