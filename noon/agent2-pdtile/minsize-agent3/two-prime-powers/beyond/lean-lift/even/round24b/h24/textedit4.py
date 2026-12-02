def load(f):
    global s
    s = open(f).read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:80], s.count(a)); s = s.replace(a, b)
load('part1.md')
rep("- (d) **|N′(B)| = 17440 exactly if B has that structure at a level of 5 and is one full group", "- (d) **|N′(B)| = 17440 exactly if B has the structure ((6,4,4,4,4); 2) at a level of 5 (in the words of (c)) and is one full group")
rep("(on Z_21175 = Z_(25·7·121): the structure of (c) with (4,4,4,4,4,2,2) at 7", "(on Z_21175 = Z_(25·7·121): the structure ((6,4,4,4,4); 2) with (4,4,4,4,4,2,2) at 7")
rep("A multiset with 17438 has the structure of (c) and |A(B)| = 2054; I do not claim the list of them.", "A multiset with 17438 has the structure ((6,4,4,4,4); 2) and |A(B)| = 2054; I do not claim the list of them.")
open('part1.md', 'w').write(s)
load('part2.md')
rep("(d) By (c), |N′(B)| = 17440 needs that structure and |A(B)| ≥ 2056,", "(d) By (c), |N′(B)| = 17440 needs the structure ((6,4,4,4,4); 2) and |A(B)| ≥ 2056,")
rep("Conversely, let B have the structure of (c) at a level i of 5", "Conversely, let B have the structure ((6,4,4,4,4); 2) at a level i of 5")
rep("*17438 occurs:* let B have the structure of (c) at the second level of 5,", "*17438 occurs:* let B have the structure ((6,4,4,4,4); 2) at the second level of 5,")
rep("The two values occur: part 3 (the structure of (c) on Z_175", "The two values occur: part 3 (the structure ((6,4,4,4,4); 2) on Z_175")
rep("asserts: every structure is in exactly one case; the numbers of the statement; N24's \"22 structures under rule E\";", "asserts: every structure is in exactly one case; the numbers of the statement; that the structures of case E24 are 22 when written as N24 writes them, ((s); R) (N24's count under rule E);")
open('part2.md', 'w').write(s)
load('part3.md')
rep("three built multisets on Z_21175 = Z_(25·7·121) with the structure of Statement 6 (c) at the second level of 5,", "three built multisets on Z_21175 = Z_(25·7·121) with the structure ((6,4,4,4,4); 2) at the second level of 5,")
rep("N24's 22 structures under rule E and the eight largest rule-E numbers", "that case E24 has 22 structures in N24's form ((s); R) (N24's count under rule E) and the eight largest rule-E numbers")
rep("and |N′(B)| > 16588 only with the structure \"(6,4^4) ; classes outside (2) in 1 group\" at level i (the clause as it stood before Statement 4b was written; the sharper clauses of Statement 6 (c), 16252 and 16456, are asserted through the bound of each case);",
    "|N′(B)| > 16456 only with the structure \"(6,4^4) ; classes outside (2) in 1 group\" at level i, and |N′(B)| > 16252 only with that or (6,6,4,4,2) or (8,4,4,4,2) and one class of two outside (in the runs made before Statement 4b was written, which the list below marks, the program asserted this clause with 16588; there the sharper clause follows from the bound of each case, which was asserted, but for the two structures of case C5, then counted in case C, for which those runs assert only P(S) + 14572);")
open('part3.md', 'w').write(s)
load('part7.md')
rep("every multiset with it has the structure of Statement 6 (c)", "every multiset with it has the structure ((6,4,4,4,4); 2)")
open('part7.md', 'w').write(s)
print('text edits 4 made')
