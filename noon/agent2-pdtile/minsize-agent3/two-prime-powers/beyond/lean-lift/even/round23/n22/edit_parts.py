"""N22: exact replacements in the part files (each old string must stand exactly once)."""
import sys
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue          # already made
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part1.md', [
 ("in the seven cases that are not heavy |N_5(B) \\ F_0(B)| ≤ 3552.", "in every case that is not heavy |N_5(B) \\ F_0(B)| ≤ 3552."),
 ("and more exactly, with l the first live level of 7:", "and more exactly, with l the first live level of 7 (if 7 has no live level, A_7(B) is empty and the cases below that name l do not occur):"),
 ("- (A13) |A_13(B)| ≤ 22. If A_13(B) ≠ ∅, the full group of 13 has at least ten single elements, and either all of them are congruent modulo 7^l, or: the level of 13 is one full group ((10,1^12); 0), B is one full group (12,1^10) at a level of 11 whose class of twelve is the set of the twelve single elements of 13, and A_13(B) is the set of the two signings with one sign on those twelve and the other sign on the ten other elements (sum ±2).",
  "- (A13) |A_13(B)| ≤ 22, attained. If A_13(B) ≠ ∅, the full group of 13 has at least ten single elements. A signing of A_13(B) is bad at some 13^c·7^b·11^a with all levels live; if b ≥ 1 for one such divisor, the single elements are congruent modulo 7^l. The signings of A_13(B) that are bad at such a divisor with b = 0 are at most 2; if there is one, then the level of 13 is one full group ((10,1^12); 0), B is one full group (12,1^10) at a level of 11 whose class of twelve is the set of the twelve single elements of 13, and they are the two signings with one sign on those twelve and the other sign on the ten other elements (sum ±2)."),
 ("- (A11) |A_11(B)| ≤ 70.", "- (A11) |A_11(B)| ≤ 70, attained."),
 ("- (11) |N_11(B) \\ F_0(B)| ≤ 330 (crude; the largest value met is 322).", "- (11) |N_11(B) \\ F_0(B)| ≤ 330 (crude; the largest value met is 322, in a built multiset: part 3)."),
 ("on a modulus prime to 5 every multiset has |N′(B)| ≤ 3898 (Lemma C22), on a modulus prime to 7 at most 7692 + 70 + 22 + 2 = 7786 if heavy with (6,4,4,4,4) (crude) and at most 7998 in general.",
  "on a modulus prime to 5 every multiset has |N′(B)| ≤ 3898 (Lemma C22; crude); on a modulus prime to 7, |A(B)| ≤ 2 and every multiset has |N′(B)| ≤ 7692 + 2 = 7694, which occurs on Z_55."),
])
rep('part2b.md', [
 ("(`tab22.py`, function `nosingle7`, for the 57 structures):", "(`tab22.py`, function `nosingle7`; the number of structures is at the end of the first line):"),
 ("`tab22.out`; the structure ((1^11); 11) is there with the eleven others in groups that are not full)", "`tab22.out`; for the structure ((1^11); 11) the table takes the eleven others in groups that are not full or as a second full group (1^11), whichever gives more)"),
 ("So |A(B)| ≤ 2, and |N′(B)| ≤ 7692 + 2 = 7694 for (6,4,4,4,4), at most 7200 + 2 + 0, …, and at most 6006 + 544 + 80 + 2 for the other heavy lists, and at most 4100 + 0 + 330 + 92 + 8 + 2 = 4532 if B is not heavy:",
  "So |A(B)| ≤ 2, and |N′(B)| ≤ 7692 + 2 = 7694 for (6,4,4,4,4); for the nine other heavy lists the numbers of (b) with 2 in place of 514, the largest of them 7200 + 2 = 7202; and at most 4100 + 0 + 330 + 92 + 8 + 2 = 4532 if B is not heavy:"),
])
rep('part4.md', [
 ("6. The tests meet 8206, 8204, 7692, 4100, 3432, 322, 92, 8, 2, 128, 514 and the heavy numbers, but NOT 3466, 1458, 330, 70 (kind 11), 22 (kind 13), 60, 7998: these are bounds probed from below only (part 3 says how far below).",
  "6. The tests meet 8206, 8204, 7694, 7692, 4100, 3432 (level of 7), 92, 8, 2 (levels of 13, 17, 19), 128 (Lemma F22), 514, 70 and 22 (kinds 11 and 13 at divisors prime to 15) and the ten heavy numbers, but NOT 3466, 1458, 330 (322 is met), 60, 7998, nor the second numbers of Lemma N22 (b): these are bounds probed from below only (part 3 says how far below)."),
])
print('replacements made')
rep('part1.md', [
 ("**What this gives to the roles T23 and O23 (a reading aid, not a new statement).** For a multiset B of twenty-three elements with first split (21, 1, 1), the class C of twenty-one with one single element u is a multiset D of twenty-two elements, and Lemma N22 gives |N′(D)| ≤ 8206 for every such D. If B has the single structure at 5 (structure ((19,1^4); 0) at level i_5), then D has the classes (18,1,1,1,1) or (19,1,1,1) modulo 5^(i_5), so no signing of D is bad at 5^(i_5) (Tool 1: sizes of both parities, or no full group); the finer numbers for such D are then those of Lemma C22 (7), (11), (13), (17), (19) and, if no other level of 5 has a signing outside F_0(D), |N′(D)| ≤ 3898.",
  "**Remark D (a class of one element modulo 5).** *Given: (F1), (F2), Tool 1, Lemma C22.* Let B have twenty-two elements, lie in one class modulo 5^(i−1) and have at least two classes modulo 5^i, one of them with exactly one element. Then a signing of B that is bad at a power of 5 has sum 0 (N_5(B) = ∅), and so **|N′(B)| ≤ 3466 + 330 + 92 + 8 + 2 = 3898** (crude; 3432 occurs: part 3).\n\n**What this gives to the roles T23 and O23 (a reading aid, not a new statement).** For a multiset B of twenty-three elements with first split (21, 1, 1), the class C of twenty-one with one single element u is a multiset D of twenty-two elements, and Lemma N22 gives |N′(D)| ≤ 8206 for every such D, whatever the structure of B. If B has the single structure at 5 (structure ((19,1^4); 0) at level i_5: B lies in one class modulo 5^(i_5 − 1)), then D, which is B without one element, lies in that class and has the classes (18,1,1,1,1) or (19,1,1,1) modulo 5^(i_5): Remark D applies, and |N′(D)| ≤ 3898. The numbers for the single primes are those of Lemma C22 (7), (11), (13), (17), (19): 3466, 330, 92, 8, 2; a prime q ≥ 23 does nothing for D (Lemma S22), though 23 can be live for B itself."),
])
rep('part2b.md', [
 ("**Proof of Lemma N22.** *(a)* is Lemma A22.",
  "**Proof of Remark D.** Let ε be bad at 5^k, k ≥ 1. By (F2) it is bad at 1 or at 5^(k′) for a live level k′ ≤ k. No level below i is live (B lies in one class modulo 5^(i−1)). Level i: B is its only group; with fewer than five classes it is not full; with five classes, one of them of one element, the sizes are not all odd (five odd sizes have an odd sum, and 22 is even), so they have both parities and no signing is bad at 5^i (Tool 1). A level k′ > i: the class of one element is a group of one element at level k′, which is not flat, so by (F1) no signing is bad at 5^(k′). So ε is bad at 1. Then N_5(B) = ∅ and Lemma C22 gives the sum of the five other numbers. ∎\n\n**Proof of Lemma N22.** *(a)* is Lemma A22."),
])
print('second set of replacements made')
rep('part4.md', [
 ("Lemma A13 (252): NOT read in place; taken as T20's and T21's \"Given\" lists quote it; `tab22.py` recomputes 252 as the largest Tool 1 number for thirteen elements, which is not its proof (the proof needs \"one level only\").",
  "Lemma A13 (252): the statement read in place (\"|P5(A)| ≤ 252, and at most one level k has a signing bad at 5^k\"), its proof not; `tab22.py` recomputes 252 as the largest Tool 1 number for thirteen elements, which is not its proof (the proof needs \"one level only\")."),
 ("\"|N_5(B)| ≤ 3432; at most one level i has Pure_i(B) ≠ ∅\": the statement and the first lines of its proof read by a search for the number; not checked line by line. `tab22.py` recomputes 3432 as the largest Tool 1 number for seventeen elements.",
  "\"|N_5(B)| ≤ 3432; at most one level i has Pure_i(B) ≠ ∅\": the statement and its proof (one paragraph: one level only, then the first tool) read in place; nothing else of T17. `tab22.py` recomputes 3432, 2772, 2520, 2450 as the largest Tool 1 numbers for seventeen elements, the numbers that its proof quotes."),
 ("which I did not read line by line, and on 4100", "and on 4100"),
])
rep('part3.md', [
 ("It is held against the count from the definition (all signings, whole vectors) and against three known counts:", "It is held against the count from the definition (all signings, whole vectors) and against two known counts (219190 for a multiset of twenty elements on Z_2835 and 15210 for one of sixteen on Z_135, both from the test list of T20's `fast20.py`):"),
 ("One of them: [13, 59, 68, 105, 124, 137, 141, 209, 217, 241, 246, 248, 252, 272, 275, 276, 278, 313, 315, 328, 359, 375] on Z_385.", "The first of those on Z_385 (the line of `build22.out`):\n\n```\n@@build22.out|E385-0@@\n```"),
])
print('third set of replacements made')
