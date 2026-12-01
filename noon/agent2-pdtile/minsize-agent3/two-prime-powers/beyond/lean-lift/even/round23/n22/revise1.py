"""N22, after the report: exact replacements in the part files (each old string must stand exactly once), and the new pieces."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:70], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
F = open('add_remark_f.md').read()
for a, b in [('"crude on purpose"', 'in O23\'s words "Crude on purpose"'),
             ("for the higher levels O23 adds 2240 for every structure, where", "for the higher levels O23 adds at most 2240, where"),
             ("(its part 0), on moduli without 11: as Lemma N22 (e) has it.", "(its part 0; on Z_105, by my referee's reading, where 11 is absent): as Lemma N22 (e) has it."),
             (" The largest value met: mine 3848, O23's 3830.", "")]:
    assert F.count(a) == 1, a; F = F.replace(a, b)
O6S = open('add_o6_statement.md').read(); O6P = open('add_o6_proof.md').read(); P8 = open('add_part8.md').read()
rep('part1.md', [
 ("*Given: Lemma C22 with its proof and its lists; Lemma A22; Remark R16; Fact E; Fact E14; (F1), (F2), (8.2) to (8.8), Lemma N, Lemma N12, Lemma N14.*",
  "*Given: Lemma C22 with its proof and its lists; Lemma A22; Remark R16; Fact E; Fact E14; (F1), (F2), Lemma G (i), (8.2) to (8.8), Lemma N, Lemma N12, Lemma N14; for the number 7128 only: R14a's Fact E16.* (\"Lemma G (i)\" was missing as returned: the referee's change 4.)"),
 ("where T″(B) is empty unless the list is (12,4,2,2,2) (at most 8 signings: twelve equal signs t on the class of twelve, −t on the three classes of two, sum −2t on the class of four) or (14,2,2,2,2) (at most 80 signings).",
  "where T″(B) is the set of the signings of N′(B) that are bad at 5^i·e″ for some e″ > 1 prime to 15 and lie in none of the other three sets (as returned T″(B) was given only by its numbers: the referee's change 4); it is empty unless the list is (12,4,2,2,2) (at most 8 signings: twelve equal signs t on the class of twelve, −t on the three classes of two, sum −2t on the class of four) or (14,2,2,2,2) (at most 80 signings by Remark R16; at most 64 given R14a's Fact E16)."),
 ("6006 + 544 + 80 + 514 = 7144 for (10,4,4,2,2), (10,6,2,2,2), (12,4,2,2,2), (14,2,2,2,2).",
  "6006 + 544 + 80 + 514 = 7144 for (10,4,4,2,2), (10,6,2,2,2), (12,4,2,2,2), (14,2,2,2,2) (7128 in place of 7144 given R14a's Fact E16)."),
 ("The four numbers for the lists with a class of at least ten are bounds.)",
  "Of the four numbers for the lists with a class of at least ten, **7522 and 7134 are attained** (the referee's multisets on Z_1925, counted by me: part 3 (7); as returned this sentence called all four \"bounds\": the referee's change 5); for (12,4,2,2,2) and (14,2,2,2,2) the numbers 7242 and 7144 are bounds, and the largest values met are the referee's 7234 and 7032.)"),
 ("on a modulus prime to 5 every multiset has |N′(B)| ≤ 3898 (Lemma C22; crude);",
  "**on a modulus prime to 5, and whenever 5 has no live level for B, N′(B) = A(B) and |N′(B)| ≤ 514, which occurs on Z_77** (changed after the report, its change 1, in its words: \"Whenever 5 has no live level for B, every divisor with all levels live is prime to 15, so N′(B) = A(B) and |N′(B)| ≤ 514 by Lemma A22.\" As returned: \"|N′(B)| ≤ 3898 (Lemma C22; crude)\", true and weaker than what the text itself proves; the 3898 of Lemma C22's last line has another hypothesis and stays);"),
 ("(Crude; T16's Lemma N16 has finer statements for sixteen elements that I did not hold this against.)",
  "(Crude. **This is, with 10 in place of 8, Fact E16 of R14a** (`rows18/r14a/result.final.md`), a refereed text: \"at most 8 signings of A outside F_0(A) are bad at some e prime to 15: at most 8 of kind (7), at most 2 of kind (11), and the two kinds exclude each other\". As returned I gave the remark as mine and did not know that fact: the referee's change 2 (a). The proof here does not show that the two kinds exclude each other, and keeps 10. Where Fact E16 is taken as given, T″ under (14,2,2,2,2) has at most 8·8 = 64 signings and the 7144 of Lemma N22 (b) becomes 7128.)"),
 ("**|N′(B)| ≤ 3466 + 330 + 92 + 8 + 2 = 3898** (crude; 3848 occurs: part 3, C15).",
  "**|N′(B)| ≤ 3466 + 330 + 92 + 8 + 2 = 3898** (crude; 3848 occurs: part 3, C15). (The argument is T13's (E5), as T19's Lemma C18 and T21's Lemma D21 carry it for a multiset less one element; the wider hypothesis and the sum 3898 are this text's: the referee's change 2 (b).)"),
 ("In every other case |A(B)| ≤ 512.\n", "In every other case |A(B)| ≤ 512. (Proposition O6, added after the report, has 422 and 450 in place of the sums 512 and 510 of the clause before, and says who has exactly 512.)\n\n" + O6S.rstrip('\n') + "\n"),
 ("and 8204 occurs (one full group (6,4,4,4,4) at 5 and one full group (4,4,4,4,2,2,2) at 7, on Z_35).",
  "and 8204 occurs (one full group (6,4,4,4,4) at 5 and one full group (4,4,4,4,2,2,2) at 7, on Z_35). (Who has exactly 8204, and the next value 8174: Proposition O6 (iii), added after the report.)"),
])
s = open('part1.md').read()
if 'Remark F (how the four texts' not in s: open('part1.md', 'w').write(s.rstrip('\n') + '\n' + F.rstrip('\n') + '\n')
rep('part2b.md', [
 ("*A modulus prime to 5:* 5 has no live level, N_5(B) = ∅.",
  "*A modulus prime to 5, or 5 without a live level for B* (changed after the report, its change 1): every e′ > 1 prime to 3 all of whose levels are live for B is then prime to 5, hence prime to 15; so by (F2) N′(B) = A(B), and |N′(B)| ≤ 514 by Lemma A22; 514 occurs on Z_77 (part 3 (7))."),
 ("at most 10·8 = 80 signings: T″(B).", "at most 10·8 = 80 signings: T″(B) (with the 8 of R14a's Fact E16 in place of the 10 of Remark R16: at most 8·8 = 64)."),
])
s = open('part2b.md').read()
if 'Proof of Proposition O6' not in s: open('part2b.md', 'w').write(s.rstrip('\n') + '\n' + O6P.rstrip('\n') + '\n')
rep('part3b.md', [
 ("- **Lemma S22 (ii)** (nothing above the first live level of 11):", "- **Lemma S22 (ii)** (no signing at a live level of 11 above the first; as returned this short form dropped \"live\": the referee's change 3):"),
 ("288 and 320 by no built multiset.", "288 and 320 are met since the report, on Z_25 (`craft22d.out`; the referee's observation, its change 5; as returned: \"by no built multiset\")."),
 ("8206, 7714 and 7682 are met (the run `top7`);", "8206, 7714 and 7682 are met (the run `top7`), and since the report 7522 and 7134 (the referee's multisets, asserted in `craft22d.py`);"),
 ("(e): 7694 on moduli prime to 7: ASSERTED by `testr16.py`, mode e (line below); met on Z_55.", "(e): 7694 on moduli prime to 7: ASSERTED by `testr16.py`, mode e (line below); met on Z_55. 514 on moduli prime to 5 (since the report): met on Z_77 (asserted in `craft22d.py`); every run of (3) asserts (a) ≤ 514, the searches of (5) on Z_1001 and Z_17017 met nothing above 512, and `testo6.py` asserts (a) ≤ pure7 + 2 on moduli prime to 5."),
 ("so they probe these sums only weakly.", "so they probe these sums only weakly. Since the report: Proposition O6, which has 450 and 422 in place of these sums, is ASSERTED by `testo6.py` (lines of (7)), and 422, 450, 452, 482, 514 are met (`craft22d.out`)."),
])
print('revise1: replacements made')
