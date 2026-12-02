"""one-off edit of part01.md: a remark for the roles that take Z1, Z2, Z3 as numbered hypotheses"""
s = open('part01.md').read()
add = '''
**Remark 12 (the three hypotheses of the other roles, in the map's words).** *Nothing new: Statements 3, 9, 10 read against the map.* Z1 ("for every multiset C of twenty elements with the 3-split (16,2,2), |Z(C)| ≤ 32428") holds by Statement 3, with 100 to spare. Z2 ("if B lies in one class modulo 5^(i−1), has one class modulo 5^i of at most eight elements and the others of at most four, and C ⊂ B has twenty elements and meets at most four classes: |Z(C)| ≤ 31892") holds by Statement 9, with 114 to spare. Z3 ("the same for one class of at most ten and the others of at most four: |Z(C)| ≤ 32178") holds by Statement 10, with 386 to spare. For the map's placements "P ∪ P′ a class of four" under the lists (8,4,4,4,4) and (10,4,4,4,2), C is (8,4,4,4) and (10,4,4,2): |Z(C)| ≤ 31778 in both, and |Z(C)| ≤ 31776 if no level of 7 is live for C (Statements 6, 7 (d) and the rows).
'''
assert s.endswith("The multisets are written out in part 3.\n")
open('part01.md', 'w').write(s + add)
s = open('part01.md').read()
old = "Z20's part 0 says who has read what: its Lemma 2, Lemma B, Lemma C and Theorem 7 were read by its two referees; one clause"
new = "Z20's part 0 says who has read what: its Lemma 2 and Lemma B were read by its referee z20a, its Lemma C, the column III and Theorem 7 by its referee z20b (a part each); one clause"
assert old in s
open('part01.md', 'w').write(s.replace(old, new))
s = open('part01.md').read()
head, rest = s.split('\n\n', 1)
first, rest2 = rest.split('\n\n', 1)
assert head.startswith('# Z20b:') and first.startswith("This is the role's full statement:")
open('part01.md', 'w').write(first + '\n\n' + head + '\n\n' + rest2)
s = open('part01.md').read()
old = "|Z(C)| ≤ 31778 in both, and |Z(C)| ≤ 31776 if no level of 7 is live for C (Statements 6, 7 (d) and the rows).\n"
new = "|Z(C)| ≤ 31778 in both, and |Z(C)| ≤ 31776 if no level of 7 is live for C (Statements 6, 7 (d) and the rows). The sizes (10,4,3,3) of Statement 6 come out of the list (10,4,4,4,2) only if C leaves out the class of two and one element of each of two classes of four, so only if a pair has its two elements in two classes modulo 5^i; there the number is 31792.\n"
assert old in s
open('part01.md', 'w').write(s.replace(old, new))
