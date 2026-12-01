"""W18, after the reports: the changes of the part files (statements, proofs, parts 4 to 7).  Every replacement asserts that its target stands."""
import re
d = 'parts/'; din = 'parts.as-returned/'
def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:80])
    return s.replace(old, new)
def blocks(fn):
    out = {}; cur = None
    for line in open(fn, encoding='utf-8').read().split('\n'):
        m = re.fullmatch(r'@@(\w+)@@', line)
        if m: cur = m.group(1); out[cur] = []
        else: out[cur].append(line)
    return {k: '\n'.join(v).strip('\n') for k, v in out.items()}
NS = blocks(d + 'new_statements.md'); NP = blocks(d + 'new_proofs.md')
def cut(s, a, b, new):
    i = s.index(a); j = s.index(b, i + 1)
    return s[:i] + new + s[j:]

# ---------- part 0
open(d + 'p0.md', 'w', encoding='utf-8').write(open(d + 'p0.new.md', encoding='utf-8').read())

# ---------- part 1
s = open(din + 'p1.md', encoding='utf-8').read()
s = rep(s, '"III" the set III \\ F_0); Lemma 666',
        '"III" the set III \\ F_0) (**after the second referee\'s report, its 2.6:** what Theorem A18 itself claims is its column "row"; that each column bounds its set, for every multiset of the split, is T18\'s Rules (R1) to (R6) with the numbers of its table, with its Lemma 666, T16\'s Lemma P86 and T18\'s Lemmas L153 (a), P106, P88; so what is given is "T18\'s Rules with the numbers of its table"; I read the proof of the Rules); Lemma 666')
i = s.index('- **Two remarks of referees, each used for ONE number and named where it is used:**'); j = s.index('\n', i)
s = s[:i] + ('- **Three remarks of referees, each named where it is used** (**changed after the second referee\'s report, its 2.1:** as returned "Two remarks of referees, each used for ONE number"): T16\'s Remark N16′ ("|N′(B)| ≤ 96 if N_5 = ∅", sixteen elements; "read since by the first referee, whose argument it is"); T14\'s Remark N14′ ("|N_7x| ≤ 20" and "|N′(B)| ≤ 22 if N_5 = ∅", fourteen elements; the same standing); and T16\'s Remark P86′ (208 pairs, so |III \\ F_0| ≤ 1248 for (8,6,4); "ADDED AFTER THE REPORTS: the third referee\'s … read since by the third referee, whose argument it is"); without it the row (8,6,4) reads 8400 + s_C. Without the first the row (14,2,2) has 8444 for 8430; without the second the row (10,4,4) has 8488 for 8458, Statement 6⁺ has 158 for 126, and Theorem 8\'s last sentence 8488 for 8468; without the third 8526 there. Theorems 9, 11 and Proposition 7 use none of the three.') + s[j:]
s = rep(s, 'T12: Lemma N12 (the statement, with its sentences on the four structures of N_5 and on N_7).',
        'T12: Lemma N12 (the statement, with its sentences on the four structures of N_5 and on N_7; their standing: at Lemma M).')
s = rep(s, '- (a) a signing of N_7x of a multiset has a sum ≡ ±2 modulo 5 (so not ±6, ±10, ±14);',
        '- (a) a signing of N_7x of a multiset of fourteen elements has a sum ≡ ±2 modulo 5 (that is ±2, ±8 or ±12; so not ±6, ±10, ±14);')
s = rep(s, "R10's Theorem R⁺⁺: part 3).\n",
        "R10's Theorem R⁺⁺: part 3). (**After the second referee's report, its 2.3:** in the case of two different classes of six the proof as returned took |S′| ≤ 74 from R10's Lemma S⁺, a lemma of R10's referees; for s_C Remark 5⁺ does without it.)\n")
s = cut(s, '**Proposition 6 (the 3-split (8,6,4)).**', '**Lemma M (twelve elements', NS['R5P'] + '\n\n' + NS['P6'] + '\n\n')
s = rep(s, '(β^m is β with the sign at m changed).', '(β^m is β with the sign at m changed).' + NS['MCRED'])
s = rep(s, '*Given: Lemma 1; Lemma 666; Lemma E666 (1); Lemma N12 (with its four structures of N_5);',
        '*Given: Lemma 1; Lemma 666; Lemma E666 (1), and from its PROOF the first paragraph and the count for one class c; Lemma N12 (with its four structures of N_5; standing: at Lemma M);')
s = rep(s, "**Theorem 8 (the table).** *Given: Lemma 1; Theorem A18 with its columns (its rows (15,3), (10,6,2), (8,8,2) rest on T18's Lemmas L153 (a), P106, P88, as that theorem says); Propositions 4 to 7.*",
        NS['P7CRED'] + '\n\n' + NS['E123'] + "\n\n**Theorem 8 (the table).** *Given: Lemma 1; T18's Rules (R1) to (R6) with the numbers of its table (its Theorem A18; the rows (15,3), (10,6,2), (8,8,2) rest on T18's Lemmas L153 (a), P106, P88, as that theorem says); Propositions 4 to 7, and through them the three remarks of the \"Given\" above.* (\"T18's Rules with the numbers of its table\": the second referee's 2.6; as returned \"Theorem A18 with its columns\".)")
s = rep(s, '| (8,6,4) | 8304 + s_C ≤ **8468** | Proposition 6 | 8424 |',
        "| (8,6,4) | 8304 + s_C ≤ **8462** given T16's Remark P86′ (8400 + s_C without it); ≤ **8430** by Statement 6⁺, given also T14's Remark N14′ | Proposition 6; Statement 6⁺ | 8424 |")
i = s.index('So **|Z(C)| ≤ 8468 for every C, given T14'); j = s.index('\n', i)
s = s[:i] + ("So **|Z(C)| ≤ 8468 for every C, given T14's Remark N14′ and T16's Remark P86′; without the first 8488, without the second 8526** (8558 without both; with the multiset of Proposition 7 the largest |Z(C)| is exactly 8468 given the two). (**Changed after the second referee's report, its 2.1, in its words but for the last number:** as returned \"given T14's Remark N14′\" alone, and \"Without that remark: |Z(C)| ≤ 8488\"; the report's \"8564\" reads 8526 here, because without Remark P86′ the row (8,6,4) is now 8400 + 126.) Neither number uses Remark N16′. **And |Z(C)| > 8432 only if the 3-split is (6,6,6) with s_C > 0 or (10,4,4) with s_C > 104**, given Remark N16′ (without it also (14,2,2), up to 8444) and Statement 6⁺ with its remarks (without it also (8,6,4), up to 8462). The table as it stands after the reports, with what each row is given and who has read it, is at the end of this part.") + s[j:]
s = rep(s, '(This statement does not use the two remarks.)',
        '(This statement uses none of the three remarks. **After the reports, the first referee\'s change 4 and the second\'s 2.1:** the 8304 of its proof for (8,6,4) is 7056 + 1248 and uses T16\'s Remark P86′ through R8; with T18\'s column 1344 that row reads 8400, so "8432" and "8412 unless (6,6,6)" stand without it. As returned: "does not use the two remarks".)')
s = rep(s, '*Given: Lemma 10; Theorem 9.*',
        "*Given: Lemma 10; Theorem 9, and through Theorems 9 and 8 T18's Rules with the numbers of its table, with T18's Lemmas L153 (a), P106, P88 (added after T18's reports) for C of first split (15,3), (10,6,2), (8,8,2); none of the three remarks.* (**\"Given\" changed after the first referee's report, its change 4.**)")
s = cut(s, '**Proposition 12 (C one full group with five even sizes).**', '**Remark 13 (', NS['E4'] + '\n\n' + NS['P12'] + '\n\n')
s = rep(s, 'So I expect, and do not prove: (8,6,4) never exceeds 8432.',
        '(As returned this remark ended: "So I expect, and do not prove: (8,6,4) never exceeds 8432." After the reports that is Statement 6⁺, the second referee\'s, given its remarks.)')
s = s.rstrip('\n') + '\n' + NS['R15'] + '\n'
open(d + 'p1.md', 'w', encoding='utf-8').write(s)

# ---------- part 2
p = open(din + 'p2.md', encoding='utf-8').read()
p = rep(p, '*a ≠ b.* Let c ∈ Y with θ(c) ∈ N_5(A) and θ′(c) ∈ N_5(A′)',
        '*a ≠ b.* (**After the second referee\'s report, its 2.2:** this case is R14a\'s proof of its Lemma H1 (b), "Two different classes of four", step by step, read with the witness: where R14a ends with "ε ∈ N′(B), against ε ∈ S", this ends with "bad at 5^i, a divisor of e".) Let c ∈ Y with θ(c) ∈ N_5(A) and θ′(c) ∈ N_5(A′)')
p = rep(p, '(a) Let η ∈ N_7x(A′′) for a multiset A′′:', '(a) Let η ∈ N_7x(A′′) for a multiset A′′ of fourteen elements (that is where Lemma N14 defines N_7x; the argument does not use the number):')
p = rep(p, 'σ(η) = 6v, and there are at most two such η (|N_11| ≤ 2). Then η′ ∈ N′(A′) has sum 6v: it does not have fourteen equal signs, is not in N_5(A′) (sum ±10) and not in N_7x(A′) (by (a)); so, in the same way, it is one of the at most two signings of N_11(A′) that are bad at 11^(a′)·5^(i_1′), which are negatives of each other: η′ is determined by v, and ε by η.',
        'σ(η) = 6v; by Statement N14⁺ alone η is determined by v, so there are at most two such η. Then η′ ∈ N′(A′) has sum 6v: it does not have fourteen equal signs; it is not bad at 5^(i_1′) (a signing of N_5(A′) has sum ±10: for η this step was "N_5(A) = ∅", for η′ it is the sum); and it is not bad at 7^(l′)·5^(i_1′) with its levels live (it would lie in N_7c(A′) or in N_7x(A′), against its sum, by (a)); so by Statement N14⁺ it is bad at 11^(a′)·5^(i_1′) and is one of two signings that are negatives of each other: η′ is determined by v, and ε by η. (Reworded after the second referee\'s report, its 2.7; as returned "so, in the same way" and "(|N_11| ≤ 2)".)')
p = rep(p, 'If a ≠ b, C is one full group (6,6,2,2,2) and |S′(C)| ≤ 74 (Lemma S⁺).',
        "If a ≠ b, C is one full group (6,6,2,2,2) and |S′(C)| ≤ 74 (R10's Lemma S⁺, a lemma of R10's referees; for s_C, which is what (d) needs, Remark 5⁺ gives 2 without it: the second referee's 2.3).")
p = cut(p, '**Proof of Proposition 6.**', '**Proof of Lemma M.**', NP['PR5P'] + '\n\n' + NP['PP6'] + '\n\n')
p = rep(p, '**Proof of Lemma M.** *N_5 gives eleven equal signs.*',
        '**Proof of Lemma M.** (As returned. By the first referee\'s change 1 the first two clauses also follow in two lines from the last paragraph of T12\'s proof of Lemma N12, which I had not read.) *N_5 gives eleven equal signs.*')
p = rep(p, "**Proof of Theorem 8.** By Lemma 1, |Z(C)| is at most the column III of T18's table",
        NP['PE123'] + "\n\n**Proof of Theorem 8.** By Lemma 1, |Z(C)| is at most the column III of T18's table")
p = rep(p, 'The largest of the four first rows: 8468, 8468, 8458, 8430 given the remarks; 8468, 8468, 8488, 8444 without them. ∎',
        "The four first rows: 8468, 8462 (8430 by Statement 6⁺), 8458, 8430 given the three remarks; without Remark N14′: 8468, 8462, 8488, 8430; without Remark P86′: 8468, 8526, 8458, 8430 (8558 for the second without both); without Remark N16′ the last is 8444. (That each column of T18's table bounds its set itself is T18's Rules with their proof, which I read: the second referee's 2.6. Changed after the reports; as returned: \"8468, 8468, 8458, 8430 given the remarks; 8468, 8468, 8488, 8444 without them\".) ∎")
p = rep(p, 'S′(C) = ∅, |Z(C)| ≤ 7056 + 1248 = 8304.',
        "S′(C) = ∅, |Z(C)| ≤ 7056 + 1248 = 8304 (with T18's column 1344 in the place of R8's 1248, which uses T16's Remark P86′: 8400, still at most 8412).")
p = rep(p, '**Proof of Theorem 11.**', NP['PE4'] + '\n\n**Proof of Theorem 11.**')
p = rep(p, 'The other splits: at most 8412. ∎\n\n**Proof of Remark 13.**', 'The other splits: at most 8412.' + NP['PP12ADD'] + ' ∎\n\n**Proof of Remark 13.**')
open(d + 'p2.md', 'w', encoding='utf-8').write(p)

# ---------- parts 4 to 7
q = open(din + 'p4.md', encoding='utf-8').read()
q = rep(q, "- Programs of others that I ran:",
        "- **Added after the reports.** The two reports on this text (`round22/report-referee-w18a.md`, `round22/report-referee-w18b.md`): read whole, each once. I ran none of the referees' programs and opened none of their files. I read nothing new of the earlier texts: T12's proof of Lemma N12 (whose last paragraph has the sums ±2, ±12), T18's proofs of Remark E666′ and of Lemma E666 (4), (5), and the heads of the remarks N16′, N14′, P86′ are cited as the referees quote them; R14a's proof of its Lemma H1 I had read in the first sitting. T16's Statement N10⁺ (used in Statement 6⁺): statement read in the first sitting, proof not. The second referee's counts of twenty-two elements (Remark 15) are its own and not counted again.\n- Programs of others that I ran:")
q = rep(q, "Proposition 4 (b), (c) (the count of the signings constant on P: 64, 56, 60, 52; 8430 for every C);",
        "of Proposition 4 (b), (c): \"the case a ≠ b of Proposition 4 (b) is R14a's Lemma H1 (b) read with the witness; mine are the step i_A = i, the case a = b with its counts 64, 56, 60, 52, and (c)\" (**the second referee's 2.2, in its words;** as returned \"Proposition 4 (b), (c)\" stood here whole);")
q = rep(q, "Lemma M (its three clauses); Proposition 7 (b), (d), (e), (f) with the bounds by the sets M_c, M′_c, and so |S′| ≤ 36 for (6,6,6), where T18's Lemma E666 (1) has 96;",
        "of Lemma M: \"the sums ±2, ±12 stand in T12's proof of Lemma N12 (its last paragraph); mine are the third clause (the shape β^m) and the use\" (**the first referee's change 1, in its words;** as returned \"Lemma M (its three clauses)\"); of Proposition 7: the first half of (b) and all of (c) stand in T18's proof of its Remark E666′ (its second referee's), and the argument for \"M_3 = ∅\" in (d) is that of T18's proof of Lemma E666 (4), (5); mine are the counts 36, 32, 24 and everything below 80, that is (d), (e), (f) with the bounds by the sets M_c, M′_c, and so |S′| ≤ 36 where T18 has 96 and 80 (**the first referee's change 2;** as returned (b) stood here as mine and neither proof was named);")
q = rep(q, "\n## 6. What I am least sure of",
        "- **The referees', added after the reports** (each named where it stands): Statement 6⁺, Remark 5⁺, Remark 12⁺, Remark 15 and the numbers 158, 120, 124 of Proposition 6 are the second referee's (5.4 by its report its copy A's, 5.2 and 5.5 its copy B's); Remarks E1 to E4 and the multiset on Z_3675 are the first referee's. Mine in them: the writing out; in Statement 6⁺ (4) the count \"at most 5\" for a part ξ that is not constant; in Remark E1 the step (A) from Statement N12⁺ instead of T12's proof; in Remark E2 the case (6,6,0,0,0) by the argument of Lemma 10. By the second referee's search (R14a, R10, R8, T18, R16a, R16b for 8430, 8458, 8462, 8444, 8468 and \"constant on P\": \"no line has any of them\") the numbers themselves are new.\n\n## 6. What I am least sure of")
q = rep(q, "1. **Proposition 7 (d), (e), (f) with Lemma M**",
        "0. **(After the reports.) What is added now and has been read by nobody,** most doubtful first: Statement 6⁺ (its case (3), case A with n_X = 2, which leans on T16's Statement N10⁺, and its case (4), which my runs meet only at |S′| ≤ 6); Remark E1 (B) and Remark E2 (the list of vectors of the third union and the case (6,6,0,0,0)); the changed numbers 158 and 120 of Proposition 6 with the new sentences of its proof; Remark E4; Remark 5⁺. The items below are as returned; since then the first referee has read what items 1, 6 name and the second what items 2 to 5 name, and neither found a gap.\n1. **Proposition 7 (d), (e), (f) with Lemma M**")
i = q.index('- **Not done: (8,6,4) at most 8432**'); j = q.index('\n', i)
q = q[:i] + ('- (As returned: "Not done: (8,6,4) at most 8432 (|S′| ≤ 128 when n_X = 2)".) **After the reports this is Statement 6⁺**, the second referee\'s, given Remarks P86′ and N14′. Not done: the largest |S′| for (8,6,4), between 120 and 126. (For (10,4,4) the like question, 130 against 132, was settled by Proposition 5 (b).)') + q[j:]
q = rep(q, "what that costs in the piece S is the row texts' matter, not a statement here.",
        "what that costs in the piece S is the row texts' matter, not a statement here. (After the reports: the second referee counted 155 such multisets, none above 836930: Remark 15; its counts.)")
q = q.rstrip('\n') + "\n- **After the reports, not done:** the second referee's multisets of twenty-two elements were not counted again by me; the failure of Remark E4 at ten was not counted; I did not read T12's proof of Lemma N12 nor T18's proofs of Remark E666′ and of Lemma E666 (4), (5) (the credits are made on the first referee's quotations); no multiset of mine has three unions with a signing of N′ of sum other than ±10 except the first referee's and its neighbours; Proposition 5 (b) is asserted by no program of mine apart from its consequence s_C ≤ 130; whether the branch of Proposition 4 (b) that needs Remark N16′ is empty is not decided. **Process after the reports:** one process at a time; the docstring of `test_w18.py` was corrected in two places after its runs (\"8460\" and \"the statement has 132\", the second referee's 2.7), nothing else of it.\n"
open(d + 'p4.md', 'w', encoding='utf-8').write(q)
print('edited')
