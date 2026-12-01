"""N22: the lines of part 3 for the later runs (each old string must stand exactly once; a replacement already made is skipped)."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part3.md', [
 ("@@test-top7-5005.out|heavy lists met:@@\n", ""),
 ("@@test-two-13475.out|heavy lists met:@@\n", ""),
 ("@@srch-D-5005-best.out|END@@\n@@srch-E-17017-random.out|END@@\n@@srch-F-4235-few.out|END@@\n```\n\nNothing above 8206; nothing above 514 on the moduli prime to 5.",
  "@@srch-D-5005-best.out|END@@\n@@srch-E-17017-random.out|END@@\n@@srch-F-4235-few.out|END@@\n@@srch-G-1001-fix10.out|END@@\n@@srch-H-1001-fix8.out|END@@\n@@srch-I-1001-fix4.out|END@@\n@@srch-J-1925-nh.out|END@@\n```\n\nThe starts: `random`; `few` (few classes modulo each prime power); `best` (the structures of Lemma N22 (d) at 5, 7 and 11, the other primes random); `fix10`, `fix8`, `fix4` (the residues modulo 7 held at one full group (10,2^6), (8,4,2^5), (4,4,4,4,2,2,2), the other primes moved: these probe the sums 512, 510, 514 of Lemma A22); `nh` (the value of a heavy multiset is taken as 0: the largest |N′| among the multisets that are not heavy, to hold against 7998). The options `fix…` and `nh` were added to the program after the runs A, B, C; what those three ran is unchanged. Nothing above 8206; nothing above 514 on the moduli prime to 5; from random starts the search reached 8204 on Z_385 (run A) and not 8206, which needs every class modulo 11 to have exactly two elements."),
])
print('replacements of edit_parts4 made')
rep('part4.md', [
 ("I did not open them (of T19 only the line of Lemma B19's head, by a search).", "I did not open them (of T19 only the heads of Lemmas B19 and C18, by searches; of T16 the statement lines of Lemmas N16 and E664 and the proof lines that a search for \"(e)\" showed; of the account in `beyond-up-sets.md` the lines on twenty-two elements with the multiset of section 36)."),
])
print('part 4 line on T19 replaced')
rep('part3.md', [
 ("**(3) Random multisets with every clause asserted**",
  "- *Multisets that are not heavy* (`craft22c.py`, `craft22c.out`; the counts are asserted): C12, two multisets on Z_1925: ((4,4,4,4,4); 2) at the second level of 5, one full group (4,4,4,4,2,2,2) at 7 and (2^11) at 11: |N′| = 4614 = 4100 + 512 + 2: **the largest value I met for a multiset that is not heavy; the bound is 7998.** C13 on Z_385: one big class and single elements at 5, 7 and 11 (classes (18,1^4), (16,1^6), (12,1^10); the single elements of 5 and of 7 inside the class of twelve of 11, those of 5 inside the class of sixteen of 7): |N′| = 3754 = 3432 + 252 + 70 (bad first at 35, 55, 77). C14: the same with 13 in place of 11: 3522 = 3432 + 70 + 20. C15 on Z_1616615: C13 with 13, 17, 19 added: **3848 = 3432 + 252 + 70 + 70 + 20 + 2 + 2, the form of Remark D, whose bound is 3898**; there |N_7| = 3432, |N_11| = 322, |N_13| = 90, |N_17| = 2, |N_19| = 2.\n\n**(3) Random multisets with every clause asserted**"),
])
print('craft22c bullet added')
rep('part4.md', [
 ("- The search (part 3) is an annealing over residues;",
  "- Slips of process, none of which touched a count: a replacement script for the part files stopped half way at an old string that did not match (the first file was already changed); it was made safe to run again (`fix_edit.py`) and run again. The search program got further start options after its first three runs (`edit_srch.py`, `edit_srch2.py`); what those runs ran is unchanged. `craft22c.py` printed its four counts in a first run and asserts them since its second (`fix_c.py`). `testr16.py` was corrected before its first run (`fix_r16.py`).\n- The search (part 3) is an annealing over residues;"),
])
print('slips added')
rep('part1.md', [
 ("(The six numbers of the first line are attained:", "(The six numbers in bold are attained:"),
 ("**|N′(B)| ≤ 3466 + 330 + 92 + 8 + 2 = 3898** (crude; 3432 occurs: part 3).", "**|N′(B)| ≤ 3466 + 330 + 92 + 8 + 2 = 3898** (crude; 3848 occurs: part 3, C15)."),
 ("then |N′(D)| ≤ 3432 + 330 + 92 + 8 + 2 = 3864. The numbers for the single primes", "then |N′(D)| ≤ 3432 + 330 + 92 + 8 + 2 = 3864, and 3848 occurs for such a D (part 3, C15: 3432 + 322 + 90 + 2 + 2). The numbers for the single primes"),
])
print('part 1 touched up')
rep('part3.md', [
 ("@@test-two-13475.out|family few@@", "@@test-two-13475.out|family heavy@@"),
])
print('placeholder of the run on Z_13475 changed')
rep('part3b.md', [
 ("@@testr16-385.out|Remark R16@@\n", ""),
])
print('second line for Remark R16 dropped (that run was not made)')
rep('part4.md', [
 ("(e) with 7694 on moduli prime to 7.", "(e) with 7694 on moduli prime to 7; Remark D (its argument is T21's Remark S0 turned to the prime 5) with the counts 3848 and 4614; the count 836514 on Z_31185 (the multiset is section 36's with residues modulo 11 added; the count is by my program, which gives 836512 for section 36's multiset itself)."),
])
print('whose-is-what extended')
rep('part4.md', [
 ("but NOT 3466, 1458, 330 (322 is met), 60, 7998, nor", "but NOT 3466, 1458, 330 (322 is met), 60, 7998 (4614 is met), 3898 (3848 is met), 10 for sixteen elements (8 is met), nor"),
 ("Nothing on the bad signings at divisors divisible by 3, so nothing on β(22) itself.", "Nothing on the bad signings at divisors divisible by 3, so nothing on β(22) itself beyond the one count of part 3 (2) (836514)."),
])
print('section 6 and 7 touched up')
rep('part2b.md', [
 ("**T17's Lemma B17 (B5): 3432**, the one number that T21's list does not have);", "**T17's Lemma B17 (B5): 3432**, which is beyond T21's list; for thirteen elements this is T20's number, 252 by Lemma A13, where T21 takes 330);"),
 ("ω(1), …, ω(15) = 0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924. *For all divisors prime to 3*", "ω(1), …, ω(15) = 0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, **924** (the last by Lemma A15; beyond T21's list). *For all divisors prime to 3*"),
])
print('the numbers: wording on T21 corrected')
