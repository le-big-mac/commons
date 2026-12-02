# Cuts the statements and the standing sentences out of the four final texts (role J18).
# Nothing is typed: each block is the text between a start marker (found exactly once) and an end marker
# (the first after it), line breaks taken out.  Writes quotes.json (for the other programs) and quotes.md.
import json, hashlib, re
ROOT = "/home/agent3/lean/lift-check/even/"
F = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md",
     "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md"}
SHA = {"T18": "cb854ff78b1d46c1", "R14a": "0fe88cd3d57521f1", "R10": "71ebc4f5a337e097", "R8": "055903b597510e84"}
flat = {}
for k, p in F.items():
    raw = open(ROOT + p, "rb").read()
    assert hashlib.sha256(raw).hexdigest().startswith(SHA[k]), k
    flat[k] = " ".join(raw.decode("utf-8").split())
print("sha256 of the four final texts: each begins with the sixteen digits of the brief")
OTHER = {"T15": "fifteen/t15/result.final.md", "T12": "twelve/t12/result.final.md", "T16": "seventeen/t16/result.final.md",
         "T14": "fifteen/t14/result.final.md", "N1": "nine/n1/result.final.md", "Q3": "quarter/three/result.md",
         "T17": "seventeen/t17/result.final.md",
         "T18's second referee's second-look report": "round19/report-referee-t18b-2.md",
         "T18's third referee's first report": "round19/report-referee-t18c.md"}
for k, p in OTHER.items():
    F[k] = p
    flat[k] = " ".join(open(ROOT + p, encoding="utf-8").read().split())

B = [
 # key, text, start marker, end marker (exclusive), include the end marker?
 ("A18-head", "T18", "**Theorem A18 (the table).** *Given:", " | 3-split | equal sums |", False),
 ("A18-end", "T18", "So **every multiset of eighteen elements on every odd modulus has at most 48620 + 9278 = 57898", " **Corollary B18.**", False),
 ("M", "T18", "**Theorem M (the row (6,6,6) is closed).**", " **Remark E666′ (the last case", False),
 ("E666-given", "T18", "**Lemma E666 (the row (6,6,6): the signings of II whose three sums are not equal).** *Given:", " Let B have 3-split (6,6,6) with classes K_1", False),
 ("E666-7", "T18", "- (7) So, with Lemma N18: **|S′| + |N′(B)| ≤ 552", " **Theorem M (the row (6,6,6) is closed).**", False),
 ("N18-head", "T18", "**Lemma N18 (eighteen elements; divisors prime to 3).** *Given:", " More exactly: - (a)", False),
 ("Mprime", "T18", "**Corollary M′ (who can have 57604 with the first split (6,6,6)).", " **Lemma 15s (fifteen elements", False),
 ("N18prime-head", "T18", "**Remark N18′ (three things that Lemma N18 does not draw).", " - (i) |N_5(B) \\ F_0(B)| is never", False),
 ("N18prime-iii", "T18", "- (iii) |N′(B)| > 512 only if B is one full group", " **Lemma K6", False),
 ("E666prime-head", "T18", "**Remark E666′ (the last case of Lemma E666 (7) has room; 552 only under (4,4,4,4,2)).", " Let B have 3-split (6,6,6) and |N_5(B) \\ F_0| ≤ 168.", False),
 ("L153-head", "T18", "**Lemma L153 (the row (15,3)). ADDED AFTER THE REPORTS", " Let B have eighteen elements and 3-split (15,3)", False),
 ("L153-end", "T18", "So a multiset with 3-split (15,3) has at most 8316 + 544 = **8860**", " **Lemma P106", False),
 ("P106", "T18", "**Lemma P106 (a class of ten and a class of six bad at one divisor). ADDED AFTER THE REPORTS", " **Lemma P88", False),
 ("P88", "T18", "**Lemma P88 (two classes of eight bad at one divisor). ADDED AFTER THE REPORTS", " **Rules for the rows.**", False),
 ("15s", "T18", "**Lemma 15s (fifteen elements, by the sum of the signs; a crude one).**", " **Lemma L153", False),
 ("T18-values", "T18", "The values β(2) = 1/2 and β(3), …, β(17) as the brief states them.", " Each as it stands there and for the object named.", False),
 ("T18-values4", "T18", "- The brief's values β(2), …, β(17): taken as the brief states them (O(r) of Theorem A18).", " - Section 33 of", False),
 ("T18-first", "T18", "**The full statement does not close: β(18) = 14401/65536 is NOT proved here.**", " **Readings so far:**", False),
 ("T18-last", "T18", "**The last replacements, made after those second looks (the last item of part 8), have been read by nobody.**", " What is proved (on paper, with tests):", False),
 ("T18-nonumber", "T18", "No number of Lemmas C18, N18, K6, 666, E666 or of Theorem M changed", ".", False),
 ("T18-item7", "T18", "7. The numbers taken from the earlier texts (O, NP, NU, os): copied by me from the statements; a wrong copy would change rows.", " 8. **(Added after the first referee's report, its change 3.)**", False),
 ("T18-item1", "T18", "Lemma E666 leans on the SENTENCES of T12's Lemma N12", " The tests assert the conclusions", False),
 ("T18-room", "T18", "Room: (15,3) 124, (10,6,2) 28, (8,8,2) 262 below 8984;", " My tests met at most 864 pairs", False),
 ("R14a-R", "R14a", "**Theorem R (the row (14,2,2): at most 57594, attained).**", " **Corollary R′.**", False),
 ("R14a-first", "R14a", "**This is the full statement for the row, and more: the exact number. It is proved on paper and tested, and no gap is known.**", " **Readings so far**", False),
 ("R14a-last", "R14a", "**The last replacements, which I made after the second looks (part 8, its last section), and the sentence on 81 in Remark T (a) with its proof, as they stand in my words, have been read by nobody as made.**", " **A comparison, not a referee's look:**", False),
 ("R14a-nothing", "R14a", "Each as it stands there and for the object named. Nothing that a referee of T18 offers of its own is used in Theorem R; what is used of the referees of THIS text is marked where it stands.", " **Three small facts.**", False),
 ("R14a-uses", "R14a", "Theorem R uses none of the added statements; of the changes only the 8 for 10 of Fact E16 and Lemma V enters its chain (inside Lemma H1 (b), under the 16), and no number of Theorem R moves.", " 2. **Theorem R is exact", False),
 ("R14a-room", "R14a", "2. **Theorem R is exact, so there is no room at all for \"8974\"**", " 3. **What is taken from T18's final text:**", False),
 ("R14a-T18", "R14a", "- From T18, **now its final text**", " Each as it stands there and for the object named. Nothing that a referee of T18", False),
 ("R14a-N12", "R14a", "- From T12: Lemma N12, with |N′| ≤ 8 for twelve elements and four clauses of its statement", " - From T14: Fact Q;", False),
 ("R14a-T14", "R14a", "- From T14: Fact Q;", " - From T16: Lemma R16 (i), (ii);", False),
 ("R14a-10plus", "R14a", "**Statement 10⁺ (ten elements, II and III outside F_0, by the rows of N1's proof of Theorem 5).**", " A multiset D of ten elements has at most 38 signings", False),
 ("R14a-W", "R14a", "**Lemma W (the signings of III outside N′(B)).** *Given:", " |W| ≤ 4·X_W, where", False),
 ("R14a-H1", "R14a", "**Lemma H1 (the structure (4,4,4,4,2) of 5).** *Given:", " Let B (as in \"The row\"", False),
 ("R14a-I", "R14a", "**Lemma I (injectivity; T16's Claim for (12,2,2), for sixteen elements).**", " **Statement 10⁺", False),
 ("R14a-Rpp", "R14a", "**Remark R″ (8974 occurs only under (4,4,4,4,2)). ADDED AFTER THE REPORTS", " - (a) Let B be as in Theorem R (ii)", False),
 ("R14a-Rpp-c", "R14a", "- (c) For such a multiset moreover: P ∪ P′ is one of the classes of four modulo 5^i;", " **Remark T (the 3-tree", False),
 ("R14a-T-a", "R14a", "- (a) If C has 3-split (10,2,2) and its class of ten C_10 does not have 3-split (6,2,2),", " - (b) In case (i), by the 3-split of C:", False),
 ("R10-R", "R10", "**8. Theorem R (the row (10,4,4) is closed).**", " **9. Remark R′", False),
 ("R10-first", "R10", "- **8962 outside \"sum 0\", that is at most 57582 bad signings: Theorem R, the statement of the text as returned.**", " - **8954, that is 57574: Theorem R⁺**", False),
 ("R10-last", "R10", "*Read by nobody as made:* the last replacements, made after the second looks (part 8, its last block).", " Among them are one sentence of my own", False),
 ("R10-T18", "R10", "From T18 **as returned, held by its referees at a first look**:", " **1. Fact O", False),
 ("R10-O10", "R10", "**3. Statement O10⁺ (what T14's row (10,2,2) takes from the proof of N1's Theorem 5).**", " For a multiset X of ten elements,", False),
 ("R10-III", "R10", "**4. Lemma III (the column III outside N′).**", " **5. Lemma W", False),
 ("R10-W", "R10", "**5. Lemma W (the signings of II with unequal sums, by weights).** *Given:", " Let B have 3-split (10,4,4) and A = C ∪ Y.", False),
 ("R10-S", "R10", "**7. Lemma S (S′ under a heavy structure).** *Given:", " Let B have 3-split (10,4,4) and be heavy with sizes s. Then |S′| ≤ **82**", False),
 ("R10-H", "R10", "**6. Lemma H (fourteen of the eighteen elements under a heavy structure).** *Given:", " Let B be heavy with sizes s at level i of 5,", False),
 ("R10-Rprime1", "R10", "(1) Without Lemma H (b), (c) for the last three structures and without Lemma S for them,", " (2) In the other direction", False),
 ("R10-Rplus", "R10", "**12. Theorem R⁺ (8954, on this text's own inputs). ADDED AFTER THE REPORTS", " **13. Theorem R⁺⁺", False),
 ("R10-Rpp", "R10", "**13. Theorem R⁺⁺ (the exact maximum of the row: 8938, that is 57558). ADDED AFTER THE REPORTS", " **14. Remark V", False),
 ("R10-room", "R10", "The room of Theorem R against each number, one at a time:", " Fact E carries (U2).", False),
 ("R10-item5", "R10", "5. **Lemma III:** the step from \"bad at d\" to \"bad at e\" for a class of four (Fact Q), and Statement O10⁺,", " 6. **Fact O for eleven elements**", False),
 ("R8-R8", "R8", "**Theorem R8 (the row (8,6,4) is closed).**", " **Remark R8′ (the reduction", False),
 ("R8-first", "R8", "**It is the full statement for my row, not a smaller one: every multiset of eighteen elements whose first split is (8,6,4) has at most 57604 bad signings, and in fact at most 57586 = 48620 + 8966 (Theorem R8; unchanged by the reports).**", " *Standing.*", False),
 ("R8-last", "R8", "**(After the referees' second looks the last replacements were made:", " **It is the full statement for my row", False),
 ("R8-stands", "R8", "*What the row stands on* (unchanged):", " *What is proved, as returned:*", False),
 ("R8-P86", "R8", "**Remark P86′** (a class of eight and a class of six: at most 208 pairs", " - From T18, **the final text**", False),
 ("R8-T18", "R8", "- From T18, **the final text**", " - (F1) of Q3, in the form", False),
 ("R8-N12", "R8", "- From T12: the facts (G) and (H) of its part 2; Lemma N12 with sentences of its statement.", " - From T14 (`fifteen/t14/result.final.md`):", False),
 ("R8-proofs", "R8", "What I take from PROOFS and not from statements is written out with its proof:", " **Statement N14⁺⁺ (what I take", False),
 ("R8-N14pp", "R8", "**Statement N14⁺⁺ (what I take from the proof of T14's Lemma N14).** *Given:", " Let A have fourteen elements and let i_1 be", False),
 ("R8-E864-given", "R8", "**Lemma E864 (the row (8,6,4): the signings of II whose three sums are not equal; the trade with N′(B)).** *Given:", " Let B have 3-split (8,6,4). Then: - **(1)**", False),
 ("R8-E864-4", "R8", "- **(4)** So, with T18's Lemma N18: **|S′| + |N′(B)| ≤ 662", " **Theorem R8 (the row (8,6,4) is closed).**", False),
 ("R8-c", "R8", "- (c) *Without Remark P86′*", " - (d) *From below.*", False),
 ("R8-b", "R8", "- (b) *What the two inequalities of the reduction need, and no more:*", " If n_X = 0, (1) gives 136.", False),
 ("R8-carried", "R8", "The bound is carried by the sums 662, 660, 658 and 648 against the 680 that the row needs: each is one bound for |S′| (178, 178, 178, 136) plus ONE number of T18's Lemma N18 (b)", " From below the largest |S′| + |N′(B)| known", False),
 ("R8-item2", "R8", "2. **T16's Remark P86′ (208):** not mine; a remark added after T16's reports.", " 3. **T18's Lemma N18 (b), (c), (d) and Lemma C18 (5)**", False),
 ("666", "T18", "**Lemma 666 (three classes of six bad at one divisor).**", " **Lemma E666 (the row (6,6,6): the signings", False),
 ("B18", "T18", "**Corollary B18.** *Given: Theorem A18 and the count of part 3.*", " **Remark M (the pieces of the row (6,6,6)).**", False),
 ("T18-readings", "T18", "**Readings so far:** three referees, fresh instances,", " (At the second looks this read", False),
 ("R14a-readings", "R14a", "three referees, fresh instances, each alone and each briefed to assume that the text is wrong, have read the text as returned (`result.as-returned.md`), two looks each:", " (At the second looks this read", False),
 ("R10-readings", "R10", "**Readings so far.** Two referees, fresh instances,", " (At the second looks this read", False),
 ("R8-readings", "R8", "*Standing.* The text as returned was written by one instance in one sitting.", " *First looks.*", False),
 ("T18-proofs", "T18", "**What I take from PROOFS and not from statements** is written out with its proof as Tool 1 and Tool 2", " Lemma K6 is not of that kind", False),
 ("R10-0-as-returned", "R10", "Of the 186 that come off T18's 9148, 72 come from the column III", " The row closes by a second road too", False),
 ("R10-item3", "R10", "3. **Lemma W (2), the 170:** it leans on the statement of T14's Lemma N14", " 4. **Lemma H (b), (c) for (6,6,2,2,2)", False),
 ("R8-item1", "R8", "**The row itself needs neither (ii) nor (iii), nor (C), (C′), nor the count 20**", " (As returned this item reached", False),
 ("T18-item0", "T18", "0. **(Added after the reports.) Lemmas L153, P106 and P88, on which the rows (15,3), (10,6,2), (8,8,2) and the upper end 57898 now rest.**", " (Since then the first referee has read Lemma L153", False),
 ("P106-head", "T18", "**Lemma P106 (a class of ten and a class of six bad at one divisor). ADDED AFTER THE REPORTS", " Let C (ten elements) and K (six elements) be multisets on one odd modulus.", False),
 ("P88-head", "T18", "**Lemma P88 (two classes of eight bad at one divisor). ADDED AFTER THE REPORTS", " Let C and K be multisets of eight elements each on one odd modulus.", False),
 ("T18-item0-whole", "T18", "0. **(Added after the reports.) Lemmas L153, P106 and P88, on which the rows (15,3), (10,6,2), (8,8,2) and the upper end 57898 now rest.**", " My tests met at most 864 pairs", False),
 ("T18-item1-room", "T18", "Found in the last hour of the sitting and written once. There is almost no room:", " Lemma E666 leans on the SENTENCES of T12's Lemma N12", False),
 ("T18-claim", "T18", "*Claim (T16's Claim 2 in the proof of its Lemma E664, for this s; the proof is the same): if N′(A^c) ≠ ∅ then n_c = 8.*", " Now let ε ∈ S′ with the class K_c as above", False),
 ("T18-E666-7-proof", "T18", "*At most 168:* |N′(B)| ≤ 168 + 254 + 26 + 8 = 456", " ∎", False),
 ("T18-nottested", "T18", "**Not tested by any program of mine, of what was added:**", " **The grep for earlier occurrences**", False),
 ("T18-part0-readers", "T18", "The first read the eighteen elements at divisors prime to 3 (the two Tools, Fact E, Lemmas A13, C18, N18);", " its verdict, in its words:", False),
 ("T18-part0-reader2", "T18", "The second read the first split (6,6,6) (Lemmas K6, 666, E666, Theorem M, Remark M);", " in its words:", False),
 ("T18-part0-reader3", "T18", "The third read the table (the Rules, Lemma 15s, Theorem A18, Corollary B18, the open rows, the multiset with 57594);", " in its words:", False),
 ("T18-C18prime", "T18", "**Remark C18′ (252 at the level of 7). ADDED AFTER THE REPORTS", " **Remark N18′ (three things", False),
 ("T18-item3", "T18", "3. **Lemma C18:** the tables (the numbers n(r), ω(u), each taken from a statement named in the proof; n(9) = 127 and n(11) = 466 carry the 254 and are T17's)", " A referee should recompute the tables.", False),
 ("T18-K6-given", "T18", "Lemma K6 is not of that kind", " **Tool 1 (signings bad at a power of 5", False),
 ("T18-part4-T13", "T18", "- **T13**: Lemma A7 and Lemma B's last line:", " - **T14**:", False),
 ("T18-part4-FactE", "T18", "(8.2) to (8.8) and T12's Lemma N12 (the first report): as the report says, Fact E for 2, 4, 6, 8 elements is contained in them,", " T14's Lemma S6 (a), (b) and Remark 66 (a′)", False),
 ("T18-P106-largest", "T18", "By the thirteen 3-splits of C: (6,2,2): 2·22·2·2 + 20·40 = 176 + 800 = 976;", " In the row (10,6,2) the pair P has opposite signs", False),
 ("T18-P106-B", "T18", "Type B at most 20·o_C, o_C the number of N1's Theorem 5 for the 3-split of C.", " By the thirteen 3-splits of C:", False),
 ("T18-P88-proof", "T18", "Together at most 78·|O_C| + 8·M_C, and by Lemma S8 for the ten 3-splits of C:", " In the row (8,8,2) the pair has opposite signs", False),
 ("T15-S'", "T15", "**Remark S′ (sharper rows for the other first splits). ADDED AFTER THE REPORTS", " (2) For a 3-split with two classes,", False),
 ("T15-S'-largest", "T15", "With (1), (2), (3) the rows read as in the second table of the proof (part 2).", " Five rows are exact,", False),
 ("T15-555", "T15", "| (5,5,5) | 1202 | 2444 | 512 | 4158 | 4160 |", " (In the row (11,3,1)", True)[:4] + (False,),
 ("T15-B'", "T15", "**Proposition B′ (|N(B)| ≤ 1202). ADDED AFTER THE REPORTS", " For every multiset B of fifteen elements: |N(B)| ≤ 1202;", False),
 ("T12-N12", "T12", "**Lemma N12 (twelve elements; divisors prime to 3).**", " **Lemma X (two classes bad at one divisor).**", False),
 ("T16-S8-given", "T16", "**Lemma S8 (eight elements).** *Given:", " Let K be a multiset of eight elements on an odd modulus,", False),
 ("T16-P86'-given", "T16", "*Given: Lemma P86 and Lemma S8 with their proofs; T14's Lemma S6 (a), (b).*", " The pairs of Lemma P86 number at most", False),
 ("T16-N10", "T16", "**Statement N10⁺ (what I take from the proof of N1's Lemma N).**", " Let A have ten elements and η ∈ N′(A).", False),
 ("T14-N12plus", "T14", "**Statement N12⁺ (what the row (10,2,2) takes from the proof of T12's Lemma N12).", " Let A have twelve elements, η ∈ N′(A) bad at e,", False),
 ("N1-beta6", "N1", "in Theorem 5 the value β(10) = 73/256 needs β(6) = 11/32 exactly (row (6,2,2)),", " (the second referee's remark);", False),
 ("N1-T5-given", "N1", "**Theorem 5.** *Given:", " For every multiset B of ten elements on an odd modulus,", False),
 ("N1-L8-head", "N1", "**Lemma 8 (few elements; divisors prime to 3 of an odd modulus).**", " For a multiset A of r elements on an odd modulus:", False),
 ("Q3-claim", "Q3", "| β(m) | = 1/4 | = 3/8 | = 1/4 | = 11/32 | = 7/32 | = 39/128 |", " | largest share I know |", False),
 ("R8-footing", "R8", "(the same step stands in T16's Claim 2 and in T18's Claim; T18's Fact E with (F2) gives it too: proof of Lemma E864⁺ (3⁺))", ".", False),
 ("R8-proofs-whole", "R8", "What I take from PROOFS and not from statements is written out with its proof:", " **Statement N14⁺⁺ (what I take", False),
 ("R14a-part4-T14", "R14a", "Used: Fact Q; the last sentence of Statement N12⁺ (in Lemma W; its proof read: it rests on T12's proof of Lemma N12, which I did not read);", " the two columns of the table", False),
 ("t18b2-Mprime", "T18's second referee's second-look report", "**Corollary M′: holds; a proof as written.**", " The text does not say this", False),
 ("t18b2-1120", "T18's second referee's second-look report", "- Not a replacement: counted with K6's exclusions the 1200 is 1120, which would give 57476 for 57556. I have not written that out.", " ## (3) Lemmas P106 and P88", False),
 ("t18c-sources", "T18's third referee's first report", "- **Numbers at their sources**, each read in its statement:", " | NP(10), NP(12), NP(14), NP(16) = 2, 8, 34, 136 |", False),
 ("E666prime-end", "T18", "Lemma E666 (7) keeps its 552 for this case; with either road:", " **Corollary M′ (who can have 57604", False),
 ("N18-c", "T18", "- (c) always |N′(B)| ≤ |N_5(B) \\ F_0(B)| + 254 + 26 + 8 (Lemma C18);", " - (d) if 168 <", False),
 ("E666-1", "T18", "- (1) |S′| ≤ (n_1·n_2 + n_1·n_3 + n_2·n_3)/2 ≤ 96;", " - If at some level i of 5 the multiset B is one full group", False),
 ("T18-item1-whole", "T18", "1. **Theorem M through Lemma E666 (3) to (7) and Lemma N18 (d).**", " Lemma E666 leans on the SENTENCES of T12's Lemma N12", False),
 ("T18-part8-remarks", "T18", "No number of Lemmas C18, N18, K6, 666, E666 or of Theorem M changed; beside them now stand, in remarks:", " **The first referee's report**", False),
 ("T18-R0R1", "T18", "- (R0) Bad(B) \\ F_0 ⊂ N′(B) ∪ (II \\ F_0) ∪ (III \\ F_0).", " - (R2) Classes of even sizes:", False),
 ("T18-rules-proof", "T18", "**Proof of the Rules.** (R0) is Lemma T.", " (R2) A signing of III", False),
 ("T18-remarkM-cases", "T18", "The three cases of Lemma E666 (7) have the sums 552 (attained), at most 384, and at most 552 as proved there;", " (Changed after the second referee's report, its change 4:", False),
 ("T18-E666-1-proof", "T18", "if at most one n_c is 8 the others are at most 6 (Lemma N12: the values are 0, 4, 6, 8) and the sum is at most (48 + 48 + 36)/2 = 66.", " *Two facts for (2) to (6).*", False),
 ("T15-1204", "T15", "So |N(B)| ≤ 924 + 254 + 20 + 6 = 1204.", " **Lemma C14 (fourteen elements at divisors prime to 3).**", False),
 ("T15-table2", "T15", "The second table (`tables15r.py`, function `rowr`; printed in `tables15r.out`; the last column is the row of Lemma S as returned):", " (In the row (11,3,1) the numbers are those of a multiset heavy at 5;", False),
 ("T15-table2-note", "T15", "(In the row (11,3,1) the numbers are those of a multiset heavy at 5;", ")", True)[:4] + (False,),
 ("T15-S'-3", "T15", "(3) A multiset with 3-split (11,3,1) has at most 3992 bad signings:", " 3992 is attained:", False),
 ("t18b2-whole", "T18's second referee's second-look report", "**Corollary M′: holds; a proof as written.**", " ## (3) Lemmas P106 and P88", False),
 ("R14a-T-c", "R14a", "- (c) Case (i) is nearly met: T18's named multiset", " - (d) 6006 + 136 + 2320 + 544 = 9006", False),
]
out = {}
for key, k, s, e, inc in B:
    t = flat[k]
    n = t.count(s)
    assert n == 1, ("start marker found %d times" % n, key, s[:60])
    a = t.index(s)
    b = t.index(e, a + len(s))
    blk = t[a:b + (len(e) if inc else 0)].strip()
    out[key] = {"text": k, "file": F[k], "at": a, "block": blk, "start": s, "end": e}
json.dump(out, open("quotes.json", "w"), ensure_ascii=False, indent=0)
with open("quotes.md", "w", encoding="utf-8") as fh:
    for key, v in out.items():
        fh.write("[%s] %s, at character %d, %d words\n\n> %s\n\n" % (key, v["text"], v["at"], len(v["block"].split()), v["block"]))
for key, v in out.items():
    print("%-16s %-5s at %7d  %5d words  | %s … %s" % (key, v["text"], v["at"], len(v["block"].split()), v["block"][:50], v["block"][-40:]))
print("RESULT quotes:", len(out), "blocks cut; every start marker found exactly once")
