# every "Old" stretch of the report must stand exactly once in its source file
D = "/home/agent3/pq2/rule-drafts/round-sec42/"
OLDS = [
 ("section-42.draft.md", "the numbers 2208 and 8432 stand in the texts of sections 36 and 41 as bounds for one class. The sum over the tree as stated here, with its three sentences of proof, the program that maximises it, the meeting in the middle of the rows and the counts are mine."),
 ("section-42.draft.md", "the numbers that the texts of sections 36 and 41 have for the class of sixteen and for the class of eighteen"),
 ("section-42.draft.md", "Not covered: trees in which two classes part at one level (the count is then another), and I have not proved that they give less."),
 ("section-42.draft.md", "for twenty-four it adds nothing"),
 ("section-42.draft.md", "one class modulo 5 takes ten, twelve, fourteen elements and parts into five classes modulo 25"),
 ("section-42.draft.md", "the table has the multiset for thirty-two with four and with six elements at one of its residues, for which no search was made"),
 ("section-42.draft.md", "For thirty-eight and forty elements the picture's family has 0.93702 and 0.93710, below the row for thirty-six: nobody has looked there."),
 ("section-42.draft.md", "E(a, b, c) the sum over s ≠ 0 of C(a, (a+s)/2)·C(b, (b+s)/2)·C(c, (c+s)/2), the product over the sizes s of the other classes modulo 3^(j−1)"),
 ("section-42.draft.md", "other trees, multisets that are not pairs, and further levels of 7 were not tried beyond the survey by first split for twenty-four"),
 ("section-42.draft.md", "and for twenty-four I had written that no placement gives more than the 8."),
 ("section-42.draft.md", "The sum over the tree is proved here in three sentences that one reader has read;"),
 ("index-line42.txt", "larger counts for even numbers of elements from twenty-four to thirty-two (for twenty-four"),
 ("index-line42.txt", "the signings that are bad at a power of 3 are counted by a sum over the tree of classes, when one class parts at each level, and a small program finds the best tree; it gives the inner shapes of the worst multisets for twenty-two and twenty-four."),
 ("owner-note42.txt", "Holding it gave the new marking in ten minutes."),
 ("owner-note42.txt", "These are exact counts of single markings."),
 ("owner-note42.txt", "Then a rule turned up:"),
 ("pieces42.md", "They are counts of single multisets, exact, and no theorems."),
 ("pieces42.md", "a fast count for pairs and an exact one;"),
 ("picture-changes.txt", "the first counts markings of pairs of marks with it, for twenty-four to thirty-two marks"),
 ("picture-changes.txt", "no search was made for these two numbers of marks."),
 ("picture-changes.txt", "(counts, not theorems: nothing says"),
 ("picture-changes.txt", "nobody has looked there for worse markings."),
]
for f, old in OLDS:
    t = open(D + f, encoding="utf-8").read()
    print(t.count(old), f, "|", old[:70])
