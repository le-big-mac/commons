"""N22: further exact replacements in the part files (each old string must stand exactly once; a replacement already made is skipped)."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part1.md', [
 ("(Of these only 8206 is claimed to be attained.)",
  "(The six numbers of the first line are attained: for these lists N′(B) = (Pure_i(B) \\ F_0) ∪ A(B), the signings of Pure_i(B) \\ F_0 have sums ±10 or ±20, and the 514 signings of A(B), when B has the structures of Lemma A22's last clause, have sums ±14 and ±22 or ±2; 8206, 7714 and 7682 are met by counts, part 3. The four numbers for the lists with a class of at least ten are bounds.)"),
])
rep('part0.md', [
 ("*What is not proved:* the largest values outside (6,4,4,4,4) (the numbers of Lemma N22 (b), (c) are bounds; only 8206, 8204 and the single numbers named above are met by counts);",
  "*What is not proved:* the largest values for the four heavy lists with a class of at least ten elements and for the multisets that are not heavy (the numbers of Lemma N22 (b) for those four lists and the 7998 of (c) are bounds; for the six other heavy lists the numbers of (b) are attained);"),
])
rep('part4.md', [
 ("nor the second numbers of Lemma N22 (b)", "nor the four numbers of Lemma N22 (b) for the lists with a class of at least ten"),
 ("The second-largest heavy numbers of Lemma N22 (b) are bounds, not counts.", "The numbers of Lemma N22 (b) for the four heavy lists with a class of at least ten are bounds, not counts."),
])
print('replacements of edit_parts3 made')
rep('part2b.md', [
 ("The numbers of (b) are the sums, with |Pure_i(B) \\ F_0| from Lemma C22 (5) and |A(B)| ≤ 514.",
  "The numbers of (b) are the sums, with |Pure_i(B) \\ F_0| from Lemma C22 (5) and |A(B)| ≤ 514. For the six lists without a class of ten elements the number is met when B has also the structures of Lemma A22's last clause (the classes modulo 5, 7, 11, 13 can be prescribed together, by the Chinese remainder theorem): then N′(B) contains Pure_i(B) \\ F_0, whose signings have five equal sums ±2 (or ±4, for (6,4,4,4,4) only), so sums ±10 or ±20, and the 514 signings of A(B), with sums ±14, ±22 or ±2."),
])
print('proof of (b) extended')
rep('part0.md', [
 ("8206 on eight built multisets, 8204 on three, the single numbers on built multisets, every clause asserted on random multisets of four families, and searches on seven moduli: no assertion failed, nothing above 8206, nothing above 514 at divisors prime to 15.",
  "8206 and 8204 on built multisets, the single numbers on built multisets, the clauses asserted on random multisets of several families (the quoted lines of part 3 give the numbers of multisets, and part 3 (6) says clause by clause what a program asserts and what is met), and searches from random and from built starts: no assertion failed, nothing above 8206, nothing above 514 at divisors prime to 15."),
])
print('part 0 test sentence replaced')
