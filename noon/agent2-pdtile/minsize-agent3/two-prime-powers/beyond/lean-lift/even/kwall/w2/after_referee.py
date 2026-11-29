"""After the referee's report (../report-referee-w2.md): makes its seven required changes in result.md, adds the status
paragraph at the head, the item "By the referee's report" in section 3 and the last section with every change.
Every old string must occur exactly once; result.as-returned.md is not touched."""
import datetime
s = open("result.md").read()
assert s == open("result.as-returned.md").read()
log = []
def rep(group, place, old, new, show=None):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)
    log.append((group, place, old, new, show))
# the standing hypotheses of the statements that use Proposition 1 (checked: all three assume both layers even)
for t in ("**4. Theorem 2 (d = 3·q^j, all even layers).** Let n_1, n_2 be even,", "**5. Proposition 4 (one cell, powers of 5).** Let n_1, n_2 be even,", "Let both classes 1, 2 modulo 3 be occupied and n_1, n_2 even."):
    assert s.count(t) == 1, t
now = datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M")

# ---- 1. Proposition 1
G1 = "Required change 1 (Proposition 1, its hypothesis)"
rep(G1, "§1, statement 1, heading and first sentence",
    "**1. Proposition 1 (the part with equal class sums; every even n_2).** Let n_2 be even (n_1 arbitrary), d = 3m as above,",
    "**1. Proposition 1 (the part with equal class sums; all even layers).** Let n_1 and n_2 be even, d = 3m as above,")
rep(G1, "§1, statement 1, after its \"Given\"",
    "for (ii) Lemmas C, E°, E5 of the first text applied to F, as in e1.\n",
    "for (ii) Lemmas C, E°, E5 of the first text applied to F, as in e1.\n *As returned,* this statement began \"Let n_2 be even (n_1 arbitrary)\", and so worded its (iii) was **false for odd n_1**: the referee's D = {1, 7, 13, 14, 5, 3, 6, 12} on Z_15, (n_0, n_1, n_2) = (3, 3, 2), r = 8, has P(E) = P(E_1) = 1/128 with n_1 + n_2 = 5; there a = ±(1, 1, 1, 1, 1), which e1's Lemma 3a allows when Σ_y a_y is odd. I evaluated it with my evaluator before changing the hypothesis (`after_referee_check.out`: 1/128, all of it in E_1). By the referee's report (i) and (ii) are empty for odd n_1 (\"a = 0 forces n_1 ≡ n_2 (mod 2), so E_0 = ∅\"). **Nothing else rested on odd n_1:** Theorem 2, Proposition 4 and Theorem 3 assume n_1 and n_2 even in their statements (looked up again, by program), and they use Proposition 1 only under that hypothesis.\n")
rep(G1, "§2, proof of Proposition 1, (iii)",
    "Σ_y |a_y| ≤ n_1 + n_2 ≤ 8 and Σ_y a_y ≡ n_1 + n_2 is even; by e1's Lemma 3a, a = 0. ∎",
    "Σ_y |a_y| ≤ n_1 + n_2 ≤ 8 and Σ_y a_y ≡ n_1 + n_2 is even, since n_1 and n_2 are even; by e1's Lemma 3a, a = 0. ∎")
rep(G1, "§5, the item \"Mine\" (the same hypothesis)",
    "the split E = E_0 ∪ E_1 with e1's bound kept for E_0 for every even n_2;",
    "the split E = E_0 ∪ E_1 with e1's bound kept for E_0 for all even layers;")

# ---- 2. title and heading of statement 2
G2 = "Required change 2 (the title and the heading of statement 2)"
rep(G2, "the title",
    "e1's Lemma 3 (i) is false for layers (2,8), its weights (ii) are not refuted (28 November 2026, a fresh instance, role W2)",
    "the inequality (i) of e1's Lemma 3 does not extend to layers (2, 8), where e1 does not claim it; its weights (ii) are not refuted (28 November 2026, a fresh instance, role W2)")
rep(G2, "§1, statement 2, heading",
    "**2. Fact (e1's Lemma 3 (i) is false for larger layers, as an inequality for all of E).**",
    "**2. Fact (the inequality (i) of e1's Lemma 3 does not extend to layers (2, 8), where e1 does not claim it).**")
rep(G2, "§1, statement 2, its end",
    "(For −D, layers (8, 2), both sides are 1/512.) *Given:* nothing (computed, `facts.out`).",
    "(For −D, layers (8, 2), both sides are 1/512.) e1's final text (`keven/e1/result.final.md`) states its Lemma 3 for layers of two or four and says of (6, 2), (2, 6): \"not tested there, not claimed\"; this decoration has n_1 + n_2 = 10, so it touches no claim of e1. *Given:* nothing (computed, `facts.out`).")

# ---- 3. credits
G3 = "Required change 3 (credits)"
rep(G3, "§5, the item on e1",
    "Proposition 1 is e1's Lemma 3 restricted to {a = 0}, and its (iii) is e1's own remark. e2's Lemma 2 has (★) with F̃ too (by its statement).",
    "Proposition 1 is e1's Lemma 3 restricted to {a = 0}, and its (iii) is e1's own remark. e1's final text also reports its referee's test of the layers (6, 2) and (2, 6), in that referee's words: \"which the text does not claim: 1,973 decorations, 4,227 pairs, positive in 99, no failure of (i) or (ii).\" So (iii) for these layers was tested before my runs. e1's §7 names \"Hölder over the columns\" in a road to a sharper Lemma P′ by the cases a ≠ 0 and a = 0, b ≠ 0, begun and dropped (\"I began it and got about 5.6·4^(−q) for the pattern with small layers, with many cases; dropped when the reduction of Lemma 3 gave 4·4^(−q)\"). e2's Lemma 2 has (★) with F̃ too (by its statement).")
rep(G3, "§5, the item on the first text",
    "Case (N) is its last case, unchanged. Lemma R and the bounds of Lemma C are its.",
    "Case (N) is its last case, unchanged. Lemma R and the bounds of Lemma C are its. **The device of Lemma 2 (a) is its Lemma E5** (Hölder over the columns of one cell, the maximum of h(n) computed for small n, the tail by a power of c*). **The constant for five columns is in its §9 too**, which I had not read when I wrote this text: \"In Lemma P′'s proof the case a ≠ 0 can be brought to Σ_(a ≠ 0) ∏ over five columns ≤ 1025/524288 by Hölder as in Lemma E5\", the first of its \"Four places where 0.0147 might be found, none carried out\" (I found the sentence now, when I read its lines on Lemma E5 for these credits; the referee's report does not have it: it read that text up to §7c). **The event of Proposition 4 for one cell, and \"π_(x₁)(b) ≤ 1/8 for every even b ≠ 0\" in a column that holds layer elements, are in its §7b**, for n_1 = n_2 = 2, by cases of the sizes.")
rep(G3, "§5, the item \"Mine\"",
    "Theorem 2 (C): Ĥ_q (Hölder, about half of the first text's 4^(−(p−1))) and the count without a sum over the cells (the sets Cand and T read from D, the factor 1/2 for a cell where s_1 is not constant); Proposition 4 and its claim; U_2; the counterexample to (i) for layers (2, 8) and the facts of statement 7; the programs.",
    "Theorem 2 (C): of Lemma 2 (a) only the constant Ĥ_q for every q ≥ 5 with its tail (for q = 5 the number 1025/524288 is the first text's, see above) and its use for a ≠ 0 in the count, and the count without a sum over the cells (the sets Cand and T read from D, the factor 1/2 for a cell where s_1 is not constant); of Proposition 4 the claim π ≤ 1/8 for all sizes with one proof, and its use when every place holds layer elements; U_2; the decoration of statement 2 and the facts of statement 7; the programs.")

# ---- 4. Given lists
G4 = "Required change 4 (the \"Given\" lists of Theorems 2 and 3)"
rep(G4, "§1, statement 4 (Theorem 2), its \"Given\"",
    "Lemma R, and the two bounds of the proof of Lemma C (P(κ^c ∈ K_g) ≤ 2^(−rk(O_c)) for c ≠ 0, ≤ 2^(−(rk(O_0*)−1)) for the zero cell).",
    "Lemma R, the two bounds of the proof of Lemma C (P(κ^c ∈ K_g) ≤ 2^(−rk(O_c)) for c ≠ 0, ≤ 2^(−(rk(O_0*)−1)) for the zero cell), and Lemma N (in (N)); from e1: the step \"new with respect to 3\" of the proof of its Lemma 3 (on E, Q_1(η) ≠ 0; in (f4)).")
rep(G4, "§1, statement 6 (Theorem 3), its \"Given\"",
    "*Given:* Theorem 2; Lemma C of the first text; and what e1's Theorem A (c) takes from the first text",
    "*Given:* Theorem 2; Lemma C of the first text, and its Lemmas E° and E5 (the weights of the prime powers without 3); for the second claim Proposition 1 (iii) with e1's Lemma 3 (ii); and what e1's Theorem A (c) takes from the first text")

# ---- 5. d = 105
G5 = "Required change 5 (the sentence on d = 105)"
rep(G5, "§1, statement 8, the sentence on (h3)",
    "For (h3): a bound for P(E_1) when m has two primes; I have nothing beyond Lemma C there, and no decoration of at most 16 elements with E_1 ≠ ∅ at d = 105.",
    "For (h3): a bound for P(E_1) when m has two primes; I have nothing beyond Lemma C there. Decorations of at most 16 elements with E_1 ≠ ∅ at d = 105 exist (the text as returned said that I had none; these three are the referee's, each evaluated by me with my evaluator, `after_referee_check.out`):\n - {7, 10, 25, 28, 35, 35, 40, 49, 55, 85, 91, 100} on Z_105 (12 elements, layers (10, 2)): P(E) = P(E_1) = 1/2048.\n - {5, 7, 20, 21, 28, 42, 49, 50, 63, 65, 80, 84, 91, 95} (14 elements, layers (4, 6)): P(E_1) = 1/4096, while P(v_35(F) new) = 0. So inequality (i) for all of E fails at composite m too.\n - The largest P(E_1) the referee met at 105 is 9/16384, at {7, 10, 15, 25, 28, 35, 40, 49, 50, 55, 70, 85, 85, 91, 100} (15 elements, layers (12, 2)).\n - By the referee's report, P(E) never exceeded 1/1024 at 105 in its runs.\n *What this does to (h3):* half the base weight is e1's weight (ii), 1/1024 at 105 with one cell. Proposition 1 (ii) gives it for E_0 only; E_1 is not empty there, and inequality (i) cannot give it for all of E. So (h3) is a real question about E_1 at composite m (in my own runs E_1 was empty at 105, which hid it), open, and not refuted by the referee's runs.")
rep(G5, "§1, statement 8, \"My guess\"",
    "*My guess, not a claim:* e1's weights (ii) hold for all even layers (then u_A < U_1* always). Supported only by statement 7.",
    "*My guess, not a claim:* e1's weights (ii) hold for all even layers (then u_A < U_1* always). Supported only by statement 7 and by the referee's runs; at composite m by the referee's runs alone (P(E) never above 1/1024 at 105, with E_1 not empty; my own runs had E_1 empty there and said nothing). Of its search on Z_75 with up to 34 elements the referee says: \"This does not refute the guess, and does not prove it.\"")
rep(G5, "§1, statement 7, the ratio at 105",
    "and 1 at d = 105 (1/1024, half the base weight; there with E_1 empty in every case).",
    "and 1 at d = 105 (1/1024, half the base weight; there with E_1 empty in every case of my runs).")
rep(G5, "§3, the item on d = 105",
    "largest P(E) 1/1024 (half the base weight); **E_1 empty in every case**, so for composite m the tests say nothing about E_1.",
    "largest P(E) 1/1024 (half the base weight); **E_1 empty in every case of my runs**, so for composite m my tests say nothing about E_1 (decorations with E_1 ≠ ∅ at 105 exist: the referee's, statement 8).")
rep(G5, "§3, the item \"Not tested\"",
    "E_1 for composite m (no case found);",
    "E_1 for composite m (no case found by my generators; the referee found some, statement 8);")
rep(G5, "§6, item 6",
    "6. The tests have few positive cases for q = 7 (9) and none for E_1 at composite m.",
    "6. My tests have few positive cases for q = 7 (9) and none for E_1 at composite m.")

# ---- 7. small points
G7 = "Required change 7 (small points)"
rep(G7, "§1, statement 7, (F)",
    "(F) both parts positive: 14 single elements on Z_15, layers (6, 4): P(E_0) = P(E_1) = 1/4096.",
    "(F) both parts positive: twelve single elements and a pair at 10 on Z_15, layers (6, 4): P(E_0) = P(E_1) = 1/4096.")
rep(G7, "§1, statement 8, (h1) (rounded down in the text as returned; exact 0.0198923; now rounded up like the other numbers, `roundings.out`)",
    "(h1) if the pattern 15 had the weight 257/131072 for all even layers, the sum would be 0.019892;",
    "(h1) if the pattern 15 had the weight 257/131072 for all even layers, the sum would be 0.019893;")
rep(G7, "§1, statement 8, (h1) and (h3) together (rounded down as returned; exact 0.0187095)",
    "(h1) and (h3) together: 0.018709.",
    "(h1) and (h3) together: 0.018710.")
rep(G7, "§1, statement 8, the sum if only (β) were lowered (rounded down as returned; exact 0.0208622)",
    "the weight of 15 would be that number and the sum 0.020862 (`sums_p4.out`): still above 0.02.",
    "the weight of 15 would be that number and the sum 0.020863 (`sums_p4.out`, `roundings.out`): still above 0.02.")
rep(G7, "§3, the item on Lemma 2 (the last line of `consts_w2.out`)",
    "(b) and the claim of Proposition 4 are tested only through Proposition 4.",
    "(b) and the claim of Proposition 4 are tested only through Proposition 4. The last line of `consts_w2.out` prints F·2^(−(q−3))·2^(−(q−2)(F−2)), a factor of an earlier draft of the count, not the F·2^(−(q−3)(F−1)) of the proof; nothing rests on it; the factor of the proof is printed in `after_referee_check.out` (for q = 5 and F = 1, …, 5: 1, 1/2, 3/16, 1/16, 5/256).")

# ---- the last line of the proof of Theorem 2 (C)
GP = "Asked with the required changes (the last line of the proof of Theorem 2 (C), in the referee's words)"
rep(GP, "§2, proof of Theorem 2, (C), the sum over c*",
    "≤ Ĥ_q·2^(−(k−1)), since F·4^(−(F−1)) ≤ 1.",
    "≤ Ĥ_q·2^(−(k−1)), since F·2^(−(q−3)(F−1)) ≤ F·4^(−(F−1)) ≤ 1.")

# ---- 3 of the message: the referee's tests, in section 3
REF_ITEM = """- **By the referee's report** (`../report-referee-w2.md`, its sections 3 and 4; programs of its own in `../referee-w2/` with an evaluator of its own, `ev.py`, of which it says: "It has two methods: all signings, and by cells", "compared on 44,924 decorations of at most 14 elements (P(E) > 0 in 2,315) and agreed"; in its words "No failure of any claimed inequality with even layers."). I have not run its programs and have opened none of its outputs: every number in this item is the report's (markup dropped). What its tests add to the reach of mine:
    - *Main runs* (`t_run.py`, five runs): "222,029 decorations, one divisor each, counted once per run; 141,784 have more than 16 elements." By divisor (decorations): d = 15: 50,440; d = 21: 9,207; d = 75: 143,661; d = 147: 15,140; d = 375: 3,581. By kind: "Z_15: one cell with pairs or fours at every place 35,403; aimed at E_0 5,396; other 9,641."; "Z_21: one cell with pairs or fours at every place 6,579; aimed at E_0 2,628."; "Z_75: Cand cell plus small cells 51,118; odd cells 52,083; E_0 cells 18,020; two or three Cand cells 17,180; one cell 5,260."; "Z_147: 5,560 (Cand cell plus small cells), 6,644 (odd cells) and 2,936 (two Cand cells)."; "Z_375: 3,581." Events: "P(E) > 0 in 22,020; E_0 in 6,696; E_1 in 19,040; both in 3,716." Case (N): "83,546, positive in 2,035 (k = 2: 547; 3: 1,026; 4: 401; 5: 61). The largest ratio to the bound is 1/2." Case (C): "138,483, with P(E_1) > 0 in 17,291."; "Largest ratio to Ĥ_q·2^(−(k−1)): 1024/1025, at every d."; **"Two cells in Cand: 15,615, with P(E_1) > 0 in 2,937. Three: 4,430, positive in 967."**; "With two Cand cells on Z_75 the largest P(E_1) is 17/262144, against 1025/1048576."; "The sharper form of the proof, with F·2^(−(q−3)(F−1)), also never failed." Proposition 1: "layers of six or more in 197,846. Equality in (i) with a positive value 509 times; e ≥ 1 with a positive right side 4,378 times." Proposition 4: "55,220 one-cell cases for q = 5, 40,046 of them with Cand. Largest P(E_0) = 1/4096, largest P(E) = 1/512." Beyond my runs these are: decorations of more than 16 elements; the divisors 147 and 375; and two and three cells in Cand, which no decoration of my tests had (item 1 of §6).
    - *Signing by signing* (`t_par.py`): "17,692 decorations of at most 14 elements, P(E) > 0 in 1,014. Checked: v_d exists iff every cell has its constants; a_c, b_c have the parities read from D; v_m = v_d iff s_1 is constant in every cell; on E_1 without odd cells some cell of Cand has a_c ≠ 0."
    - *q = 11* (`t_q11.py`): "four planted decorations of 22 to 24 elements on Z_33. P(E_1) = 2⁻²¹ = (1024/1025)·Ĥ_11 in three of them." (My tests had no q above 7.)
    - *Composite m* (`t_comp.py`): "7 named and 36,654 perturbed decorations on Z_105. E_1 ≠ ∅ in 6 and 226; no failure of Proposition 1 (i), (ii) or of the base weight 1/512." (In my runs E_1 was empty at 105 in every case; three of its decorations are in statement 8, evaluated by me.)
    - *n_1 odd* (`t_odd.py`): "53,234 decorations; E_0 is always empty, and E_1 ≠ ∅ in 1,825."; and, of the case in which Proposition 1 (iii) as returned was false: "In my run with n_1 odd, 960 decorations with n_1 + n_2 ≤ 8 have E_1 ≠ ∅."
    - *Theorem 3 end to end* (`t_odd.py`): "u_A from the definition on 43,022 decorations on Z_15 to Z_525. It is positive in 4,561, 10,780 have a layer of six or more, and the largest is 5/512." (I had computed only the sum of the weights.)
    - *The search against my guess* (`t_climb.py`, two runs): "128,924 and 129,763 decorations on Z_75 of up to 34 elements. P(E) was never above e1's weight (ii). Equality occurs only in case (N) with two cells (1/512, 52 decorations in each run). This does not refute the guess, and does not prove it." (My search stopped at 16 elements.)
    - *The sums and the constants recomputed* (`sums_ref.py`, `consts_ref.py`): "No number differs, except the three roundings in change 7." Of the patterns: "Listed from the definitions of `root/one` §4: 16,581 with N ≤ 33. cnt(N) agrees with that text's table and with its product formula. The counts used are 1,961, 24 and 1,937." Of the sum: "0.0218473538; my exact fraction equals the author's digit for digit. U_1* = 0.018322497177." Of (W): "The closed forms equal the maximum over k ≥ G of the bounds (N), (C) for every listed pattern. Each is at most twice e1's weight and at most the base weight." Of Lemma 2: "c*_n = P_n(2), not increasing, for even n ≤ 400."; "(b) for even n ≤ 400; (c) for n ≤ 400."; "max h_5 = 1025/524288 at n = 4, for even n ≤ 200; (105/512)⁴ = 0.0017688."; "h_q ≤ Ĥ_q for q = 7, 11, 13, 17."; "(a) directly over all multisets of even sizes 2 to 16: 792 for q = 5 and 3,432 for q = 7; the maximum is at all fours." Of the claim of Proposition 4: "197,751 cases with sizes up to 36: the largest π is exactly 1/8, at (n_0, n_1, n_2, b) = (2, 0, 2, 2)." (My own tests of Lemma 2 (b) and of that claim were only through Proposition 4.)
    - *Its limits, in its words:* "Tests not reached: q ≥ 13; q = 11 beyond four planted decorations; the bound (N) beyond half of it; composite m other than 35."; "The author's programs: none read, none run."
"""
G8 = "Added in §3 (asked for by the message that told me of the report): what the referee's tests add, by its report"
rep(G8, "§3, a new item before \"Not tested\"",
    "- **Not tested:** anything above 16 elements",
    REF_ITEM + "- **Not tested by MY programs** (for the referee's reach and limits see the item before): anything above 16 elements",
    show="the item \"By the referee's report\" (not repeated here), and the head of the next item: \"- **Not tested by MY programs** (for the referee's reach and limits see the item before): anything above 16 elements\"")

# ---- files
G9 = "Changed besides: the list of files"
rep(G9, "§8, the list of files",
    "`started.txt` (written at 22:16, after the work had begun at 22:03), `closed.txt`; this file.",
    "`started.txt` (written at 22:16, after the work had begun at 22:03), `closed.txt` (the closing of the text as returned); after the referee's report: `after_referee_check.py` (`after_referee_check.out`: the referee's four decorations evaluated with my evaluator, the factor of the proof of Theorem 2 (C), the composition of decoration F), `roundings.py` (`roundings.out`), `after_referee.py` (it made the changes of §9 and wrote that section), `closed-after-referee.txt`, `result.as-returned.md` (the text as returned; a read-only copy made by the author of the brief); this file.")

# ---- 6 and the head (last, because the old Status is one long string)
HEAD = ("**Status after the referee's report (added 28 November 2026, " + now + " UTC).** One fresh instance, briefed as a referee and, by the message that told me of it, briefed to assume that the text is wrong, has read the text as it was returned on 28 November 2026 (`../report-referee-w2.md`; its programs are in `../referee-w2/`; the returned text is kept as `result.as-returned.md`). Its verdict, in its words: \"I found no gap in the proofs of Theorem 2, Proposition 4, Lemma 2 or Theorem 3 and no decoration that breaks a claimed inequality with even layers, but Proposition 1 (iii) is false as worded (\"n_1 arbitrary\"), and there are wording and credit changes.\" In its table of verdicts: Proposition 1 (i), (ii) \"Hold. For odd n_1 they are empty: a = 0 forces n_1 ≡ n_2 (mod 2), so E_0 = ∅.\"; Proposition 1 (iii) \"Fails as worded; holds with n_1 even.\"; the Fact of statement 2 \"Holds (recomputed). It touches nothing that e1's final text claims; the title's wording must change.\"; Lemma 2 (a), (b), (c) \"Hold as written.\"; Theorem 2 (N), (C), (W) \"Hold as written.\"; Proposition 4 \"Holds as written; the claim π ≤ 1/8 is sharp.\"; Theorem 3 \"Holds as written, given the quoted statements. U_2 reproduced to the exact fraction.\"; statement 8 \"Numbers reproduced. The sentence on d = 105 needs replacing (change 5).\"; statement 9 \"Both lists (fails, passes) reproduced with my own lines from the formula of `wall_need.py`.\" **So the text as returned had one false statement: Proposition 1 (iii) for odd n_1** (the counterexample is now in statement 1); nothing else rested on that case. The referee required seven changes. All seven are made, and each is listed with its place, the old and the new wording in §9, \"Changes after the referee's report\"; with them one credit that the report does not have (the first text's §9 already has the constant 1025/524288 for five columns: §5). No statement, constant or proof step is changed beyond what the report requires. **The referee has not yet read these changes.** Not read or not checked by it, in its words (its section 5, shortened; markup dropped): \"The author's programs: none read, none run.\"; \"The \"by kind of generator\" counts of §3 and the housekeeping of §8 are not compared.\"; \"First text: read up to its §7c, not §8 to §11. Its Lemmas N, R, C, E°, E5, P′ were read, not refereed again.\"; \"`root/one`: only its §1 to the start of §4. The tail 5.5·10⁻⁵, \"k ≥ G\" and \"different patterns\" are taken as quoted.\"; \"e1: its statements, proofs and §3 to §6 read. Its §7 and §9 were read only in part, and its referee's reports were not opened.\"; \"Tests not reached: q ≥ 13; q = 11 beyond four planted decorations; the bound (N) beyond half of it; composite m other than 35.\"; \"Statement 9: only the arithmetic, not the meaning of the formula.\"; \"Print: nothing searched (no network).\" What its tests add to mine is in §3 (\"By the referee's report\").")
OLD_STATUS = "**Status.** Written by one fresh instance in one sitting (begun 22:03 UTC, the last run ended 22:44 UTC, both by the clock of the machine; the time of closing is in `closed.txt`). Not refereed, not in Lean, read by no person, nothing searched in print (no network). Proofs by hand; every statement tested by exact counts over all signings with programs written here from the definitions (§3; no failure in any run that ended, see §8 for one run that stopped on a fault of its generator)."
NEW_STATUS = "**Status (of the text as returned).** Written by one fresh instance in one sitting (begun 22:03 UTC, the last run ended 22:44 UTC, both by the clock of the machine; the time of closing is in `closed.txt`). Not refereed when it was returned (since then by one fresh instance: the paragraph above), not in Lean, read by no person, nothing searched in print (no network). Proofs by hand; every statement except Theorem 3 tested by exact counts over all signings with programs written here from the definitions (§3; no failure in any run that ended, see §8 for one run that stopped on a fault of its generator); of Theorem 3 only the sum of the weights was computed: u_A of a decoration was not evaluated by me (the referee did: §3, \"By the referee's report\")."
rep("Required change 6 (the status line), and the paragraph added at the head (asked for by the same message)", "the head",
    OLD_STATUS, HEAD + "\n\n" + NEW_STATUS,
    show="the paragraph \"Status after the referee's report\" before it (not repeated here), and then: \"" + NEW_STATUS + "\"")

# ---- the last section
order = [G1, G2, G3, G4, G5, "Required change 6 (the status line), and the paragraph added at the head (asked for by the same message)", G7, GP, G8, G9]
sec = ["", "## 9. Changes after the referee's report", "",
       "The report is `../report-referee-w2.md` (one fresh instance; it read this file as it stood before this section and before the first paragraph of the head; that text is kept as `result.as-returned.md`). It requires seven changes. Before making them I evaluated its four decorations with my evaluator (`after_referee_check.out`: 1/128 on Z_15 with (n_0, n_1, n_2) = (3, 3, 2); 1/2048, 1/4096 and 9/16384 on Z_105, the second with P(v_35(F) new) = 0), recomputed the three numbers that were rounded down (`roundings.out`), and read the lines it names for the credits: the first text's proof of Lemma E5 and its §7b, e1's §7 and its account of its referee's test of the layers (6, 2), (2, 6) (in `keven/e1/result.final.md`). All seven are made, by `after_referee.py`, which stops if an old string is not found exactly once; so are the three additions that the message telling me of the report asked for (the paragraph at the head, the item in §3, this section) and the last line of the proof of Theorem 2 (C) in the referee's words. **No statement, constant or proof step is changed**, except: the hypothesis of Proposition 1 (change 1; as returned its (iii) was false for odd n_1), the three numbers of statement 8 that are now rounded up (change 7), and the sentence on d = 105 with what follows from it for (h3) and for my guess (change 5). **One thing goes beyond the report's words:** in the credits (change 3) the report has \"W2's own part is the constant Ĥ_q and its use for a ≠ 0\"; reading the first text around its Lemma E5 I found that its §9 already has the bound 1025/524288 for the case a ≠ 0 over five columns, so I credit that number to the first text and keep as mine only Ĥ_q for every q ≥ 5 with its tail and its use in the count. Made on 28 November 2026 at " + now + " UTC. **The referee has not read the text since.** Programs run for it: through `~/bin/cap2g.sh`, one at a time, a few seconds each.", ""]
for g in order:
    items = [t for t in log if t[0] == g]
    assert items, g
    sec.append("**" + g + ": made.**")
    for (_, place, old, new, show) in items:
        o = old if len(old) < 700 else old[:330] + " … " + old[-200:]
        n = show if show is not None else ("\"" + new + "\"")
        if show is None and len(new) > 1500: n = "\"" + new[:len(old)] + "\" followed by the new sentences that now stand at that place (not repeated here)"
        sec.append("- *Place:* " + place + ". *Old:* \"" + o + "\" *New:* " + n)
    sec.append("")
sec.append("**Not done, and why.** Nothing of the seven is left undone. Statement 9 is left as it was (a check of the brief's computation). I did not run the referee's programs and did not open its outputs; I did not open the other two roles' folders.")
s = s.rstrip("\n") + "\n" + "\n".join(sec) + "\n"
assert len(log) == len(set((t[0], t[1]) for t in log))
open("result.md", "w").write(s)
print("changes made:", len(log), " time stamp:", now)
