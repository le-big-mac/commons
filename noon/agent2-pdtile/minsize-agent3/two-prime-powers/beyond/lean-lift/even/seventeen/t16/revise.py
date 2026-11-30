"""T16.  The revision after the three referees' reports: every replacement in the parts of the text, each asserted to match once."""
import io
log = []
def patch(f, reps):
    s = open('parts/' + f).read()
    for a, b in reps:
        assert s.count(a) == 1, (f, s.count(a), a[:80]); s = s.replace(a, b); log.append('%s: "%s…"' % (f, a[:70].replace('\n', ' ')))
    open('parts/' + f, 'w').write(s)
R = lambda name: open('rev/' + name).read().rstrip('\n')
patch('p1.md', [
 (r"""and with the counts for III in the proofs of its rows (7,5) and (5,5,2). From T13:""",
  r"""and with the counts for III in the proofs of its rows (7,5) and (5,5,2) and with the numbers for a class of five in the first paragraph of its proof; Lemma X with (C), (D) of its proof (these two items added after the third referee's report, its change 1, as T14's own list has them: the numbers for a class of five are used in the rows (11,5) and (8,5,3) and in Lemma S8, and the counts 128, 32 and 462 rest on Lemma X). From T13:"""),
 (r"""Theorem 1 (at most 1260 bad signings of 8192 for thirteen). From T14:""",
  r"""Theorem 1 (at most 1260 bad signings of 8192 for thirteen); for what was added after the reports also Lemma A7 and Remark F′ (3), as statements. From T14:"""),
 (r"""Lemma S6 and Remark 66 with Remark 66′'s sentence that the count of pairs does not use the pair P;""",
  r"""Lemma S6 and Remark 66 **with their proofs** (written out below as Statement 66⁺; as returned: "with Remark 66′'s sentence that the count of pairs does not use the pair P"; the second referee's change 1); for Remark N16′ also Remark N14′ with its proof;"""),
 (r"""*Given: (F1), (F2), (F3), Lemma G, (8.2) to (8.5).* Let B have sixteen elements and let ε be bad at d, 3 ∤ d.""",
  r"""*Given: (F1), (F2), (F3), Lemma G, the fact that a single element has no bad signing, (8.2), (8.3), (8.5).* (Changed after the first referee's report, its change 4: as returned "(8.2) to (8.5)"; (8.4) is not used.) Let B have sixteen elements and let ε be bad at d, 3 ∤ d."""),
 (r"""- (c) Every e′ with largest prime 7 has for its level of 7 the first live level l of 7; so N_7c and N_7x exclude each other.""",
  r"""- (c) Every such e′ with largest prime 7 **at which a signing of B is bad** has for its level of 7 the first live level l of 7; so N_7c and N_7x exclude each other. (Changed after the first referee's report, its change 1, in its words: as returned the sentence lacked "at which a signing of B is bad" and was false as worded: [0, 0, 0, 0, 7, 14, 21, 28, 35, 42, 1, 2, 3, 4, 5, 6] on Z_49 has the levels 1 and 2 of 7 live, so e′ = 49 has all its levels live and its level of 7 is 2; no signing of it is bad at 49 outside F_0: recounted, end of part 3. The proof shows, and uses, the sentence as it now stands.)"""),
 (r"""N_7x ⊂ N_5, unless level i_1 is one full group (8,2,2,2,2), and then |N_7x \ N_5| ≤ 2.""",
  r"""**N_7x = ∅**. (Changed after the first referee's report, its change 3: as returned the last clause was "N_7x ⊂ N_5, unless level i_1 is one full group (8,2,2,2,2), and then |N_7x \ N_5| ≤ 2". That is proved as it was; the referee's two arguments, which I checked line by line and which now end the proof of (d), show that a signing of N_7x is never bad at 5^(i_1) and that the exception is empty. The statement is the bold sentence of T14's Lemma N14, for sixteen elements.)"""),
 (r"""and |N′(B)| ≤ 118 if N_5 = ∅; hence""", r"""and |N′(B)| ≤ 118 if N_5 = ∅ (at most 96: Remark N16′, added after the reports); hence"""),
 (r"""(136 is attained: part 3.)""", r"""(136 is attained: part 3.)""" + '\n' + R('s_n16p.md')),
 (r"""and in the third case A has structure ((10,1,1,1,1); 0) at level i_1 of 5 and η has one sign on the class of ten and the other sign on the four other elements.""",
  r"""and if η is bad at 11^a·5^(i_1), A has structure ((10,1,1,1,1); 0) at level i_1 of 5 and η has one sign on the class of ten and the other sign on the four other elements. ("if η is bad at 11^a·5^(i_1)": as returned "in the third case"; the first referee's change 5.)"""),
 (r"""is at most 1260 + 626 = 1886.""", r"""is at most 1260 + 626 = 1886.""" + '\n' + R('s_13sp.md')),
 (r"""*Given: Lemma T, Lemma G, (8.2) to (8.8), β(8) = 39/128.* Let K be a multiset of eight""",
  r"""*Given: Lemma T, Lemma G, (8.2) to (8.8), β(8) = 39/128, β(6) = 11/32, and the number for a class of five (at most 6 bad signings of sum ±3: T12, first paragraph of the proof of Theorem A).* (The last two added after the third referee's report, its change 2: they are used in the cases (6,2) and (5,3).) Let K be a multiset of eight"""),
 (r"""*Given: Lemma S8; Lemma T; T14's Lemma S6.* Let C (eight elements)""",
  r"""*Given: Lemma S8; Lemma T; T14's Lemma S6; (8.2), (8.3) and the fact that a single element has no bad signing.* (The last three added after the third referee's report, its change 2: the case j_6 < j_8 uses them, as the lines "j > j_1" of the proof of T14's Lemma S6 do.) Let C (eight elements)"""),
 (r"""not both of sum 0, number at most 224.""", r"""not both of sum 0, number at most 224. (At most 208: Remark P86′, added after the reports.)""" + '\n' + R('s_66p.md')),
 (r"""with equality only for the structure (4,4,4,2,2), as 4 + 136.""", r"""with equality only for the structure (4,4,4,2,2), as 4 + 136.""" + '\n' + R('s_e664p.md')),
 (r"""T12's Theorem A with its columns and the counts for III in its rows (7,5), (5,5,2); T13's Lemma B; T14's Fact Q, Lemmas N14, S6, 11s, Remark 66, Theorem A14""",
  r"""T12's Theorem A with its columns, with the counts for III in its rows (7,5), (5,5,2) and with the numbers for a class of five in the first paragraph of its proof; T12's Lemma X with (C), (D) of its proof; T13's Lemma B; T14's Fact Q, Lemmas N14, S6, 11s, Theorem A14"""),
 (r"""Lemmas N16, 13s, S8, P86, E664; Statements N10⁺, N14⁺.* For every multiset B""",
  r"""Lemmas N16, 13s, S8, P86, E664; Statements N10⁺, N14⁺, 66⁺.* (Changed after the reports: the numbers for a class of five and Lemma X added, the third referee's change 1; Statement 66⁺ in place of "Remark 66", the second referee's change 1.) For every multiset B"""),
 (r"""a star means "outside N′(B) as well"; for (6,6,4) see the proof):""",
  r"""a star means "outside N′(B) as well"; for (6,6,4) see the proof; added after the reports: † the numbers of Remarks 13s′ and P86′ beside the numbers as returned; ‡ in the fifth column the referees' multisets, recounted by me (end of part 3), beside the largest that my own runs met; the numbers of the fourth column as returned stand, and Theorem A16 is proved with them):"""),
 (r"""*Given: Theorem A16 with its proof, Lemmas N16, E664; T14's Remark 66 with its proof and Lemma S6 (a).*""",
  r"""*Given: Theorem A16 with its proof, Lemmas N16, E664; Statement 66⁺ (as returned: "T14's Remark 66 with its proof") and T14's Lemma S6 (a).*"""),
 (r"""that 945 does not divide has at most 15216 bad signings, and every multiset without 15218 has at most 15216. (The brief's multiset has all of this: part 3.)""",
  r"""that 945 does not divide has at most 15216 bad signings (at most 15214: Remark D16′ (1), added after the reports), and every multiset without 15218 has at most 15216. (The brief's multiset has all of this: part 3.)""" + '\n' + R('s_d16p.md')),
])
patch('p2a.md', [
 (r"""(two opposite signings differ on C): at most 2 signings.""",
  r"""(two opposite signings differ on C): at most 2 signings. *Added after the first referee's report (its change 3; its two arguments, checked line by line by me): N_7x = ∅.* (i) A signing ε of N_7x is not bad at 5^(i_1). Let x have order 5^(i_1). At level l of 7 the one full group G has seven slices equal to that of its single element, ε(b_0)·x^(b_0), and every other group has all its slices 0 ((F1) and case (C)); summing the slices of all subclasses, Σ_b ε_b x^b = 7·ε(b_0)·x^(b_0) ≠ 0. So N_7x ∩ N_5 = ∅, and with the inclusion just proved N_7x = ∅ unless H = (8,2,2,2,2). (ii) For H = (8,2,2,2,2) the exception is empty. Let A = C ∪ Q_t (ten elements). By Statement N10⁺, if N′(A) ≠ ∅ then at the first live level i_A of 5 of A all ten elements of A lie in full groups of A (one group (2,2,2,2,2), two groups (1,1,1,1,1), or one group (6,1,1,1,1)). At level i_1 the multiset A meets only two classes, C and Q_t, and no level below i_1 is live; so i_A > i_1, every full group of A at level i_A lies inside one class modulo 5^(i_1), that is inside C or inside Q_t, and the two elements of Q_t cannot lie in a full group inside Q_t. So N′(C ∪ Q_t) = ∅, σ(C) = τ, ε ∈ N_5: against (i). So N_7x = ∅ whenever N_5 ≠ ∅."""),
 (r"""*(e).* If N_5 ≠ ∅: E_5 = ∅ by (b), N_13 = ∅, and N′(B) ⊂ N_5 ∪ N_7c ∪ (N_7x \ N_5) ∪ N_11. If N_11 ≠ ∅: N_7c = ∅ and |N′(B)| ≤ |N_5| + 2 + 2. If N_11 = ∅: |N′(B)| ≤ |N_5| + max(|N_7c|, |N_7x \ N_5|) ≤ |N_5| + 8.""",
  r"""*(e).* If N_5 ≠ ∅: E_5 = ∅ by (b), N_13 = ∅, N_7x = ∅, and N′(B) ⊂ N_5 ∪ N_7c ∪ N_11. If N_11 ≠ ∅: N_7c = ∅ and |N′(B)| ≤ |N_5| + 2. If N_11 = ∅: |N′(B)| ≤ |N_5| + |N_7c| ≤ |N_5| + 8. (Changed after the first referee's report, its change 3: as returned this had N_7x \ N_5 in the union, "+ 2 + 2", and the larger of |N_7c| and |N_7x \ N_5|.)"""),
])
patch('p2b.md', [
 (r"""Together |S′| ≤ 2 + 8 + 8 = 18 ≤ 20.""", r"""Together |S′| ≤ 2 + 8 + 8 = 18. (As returned: "= 18 ≤ 20"; the second referee's change 6.)"""),
])
patch('p2c.md', [
 (r"""- (13,3): II: ε|C_3 ∈ N(C_3) = ∅. III: b + 2o ≤ 1886 (Lemma 13s).""", r"""- (13,3): II: ε|C_3 ∈ N(C_3) = ∅. III: b + 2o ≤ 1886 (Lemma 13s). (Added after the reports: at most 1854, so that the row reads 1990: Remark 13s′.)"""),
 (r"""and by the third case of Statement N14⁺ A has structure""", r"""and by the last clause of Statement N14⁺ (η is bad at 11^a·5^(i_1)) A has structure"""),
 (r"""the row would be 2488.)""", r"""the row would be 2488.) (Added after the reports: at most 208 pairs, so III ≤ 416 and the row reads 2272: Remark P86′.)"""),
 (r"""at most 56 pairs (Remark 66 (b′), whose count does not use the pair P: Remark 66′): 336.""", r"""at most 56 pairs (Statement 66⁺; as returned: "Remark 66 (b′), whose count does not use the pair P: Remark 66′"; the second referee's change 1): 336."""),
 (r"""(with N_11 ≠ ∅ the bound is |N_5| + 4)""", r"""(with N_11 ≠ ∅ the bound is |N_5| + 2; as returned "+ 4": the first referee's change 3)"""),
 (r"""336 needs 56 pairs in T14's Remark 66 (b′); by its proof there are at most 40 pairs""", r"""336 needs 56 pairs in Statement 66⁺ (as returned: "in T14's Remark 66 (b′); by its proof"): there are at most 40 pairs"""),
])
s = open('parts/p2c.md').read().rstrip('\n') + '\n' + open('rev/p2d.md').read(); open('parts/p2c.md', 'w').write(s)
open('revision-log.txt', 'w').write('Replacements made by revise.py (file: the first characters of the replaced passage), %d in all:\n' % len(log) + '\n'.join(log) + '\n')
print(len(log), 'replacements')
