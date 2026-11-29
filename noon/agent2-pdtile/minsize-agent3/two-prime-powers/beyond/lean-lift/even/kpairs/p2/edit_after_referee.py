"""Makes the changes after the referee's report in result.md.  Every replacement must find its old wording exactly once.
The referee's sentences are taken from its report by program, not retyped.  usage: python edit_after_referee.py HH:MM"""
import sys
NOW = sys.argv[1]
R = open('../report-referee-p2.md', encoding='utf-8').read().splitlines()
def rl(prefix):
    c = [x for x in R if x.strip().startswith(prefix)]
    assert len(c) == 1, (prefix, len(c))
    x = c[0].strip()
    return x[2:] if x.startswith("- ") else x
s = open('result.md', encoding='utf-8').read()
CH = []     # (number, place, old, new)
def rep(num, place, old, new, show=True):
    global s
    assert s.count(old) == 1, (num, place, s.count(old), old[:60])
    s = s.replace(old, new)
    if show: CH.append((num, place, old, new))

# ---- change 1
rep("1", "\"Not proved, said plainly\", last sentence",
    "Without the hypothesis the pattern 25 costs 1/1024 where the chain has 1/2048, and 1/1024 IS attained there (§7).",
    "Without the hypothesis the weight of the pattern 25 is 1/1024 where the chain has 1/2048: P(N_25) = 1/1024 is attained (level 1 silent), but there the divisor 25 adds 1/2048 to K_same, as in the chain; whether P(M_25) can exceed 1/2048 is open here (§7; M_d as in §2.7).")
rep("1", "§7, third item, (1)",
    "(1) the pattern 25 at 1/1024 is attained with the parity of r, by {5, 10, 15, 20} ∪ {1, 6, 11, 16, 21} ∪ {2, 2, 3, 3, 4, 4} on Z_25 (15 elements, K_same = 2049/2048), whose level 1 of 5 is silent: so a joint bound for the levels of one prime is needed (P1's subject), not a better weight.",
    "(1) P(N_25) = 1/1024 is attained (level 1 silent), but there the divisor 25 adds 1/2048 to K_same, as in the chain; whether P(M_25) can exceed 1/2048 is open here. The example is {5, 10, 15, 20} ∪ {1, 6, 11, 16, 21} ∪ {2, 2, 3, 3, 4, 4} on Z_25 (15 elements, K_same = 2049/2048). What I counted, over all 32,768 signings (`checks_ref.out`): the share of N_25 is 1/1024; the share of the signings of N_25 at which v_25 = v_1 is 1/2048, half of it; the share of M_25 (v_25 exists with the parity of r and differs from v_5 and from v_1) is 1/2048; v_5 exists at no signing. The sentence \"so a joint bound for the levels of one prime is needed (P1's subject), not a better weight\" is withdrawn.")
# ---- change 2
rep("2", "§2.4, before the sentence on monotony",
    "·(9/8) ) = W′_α(k). W′_α(2) < W′_α(1),",
    "·(9/8) ) = W′_α(k); this is case (α). In case (β), W_β(k) = 2^(−(k−1))/8192 < (9/16)·H_6·2^(−(k−1)) ≤ W′_α(k) for k ≥ 2. (Checked here by exact fractions for k = 2, …, 200, `checks_ref.out`; for every k ≥ 2 it follows because the three terms carry the factor 2^(−(k−1)): 1/8192 < (9/16)·H_6 = 36873/134217728 does not depend on k, and W′_α(k) − (9/16)·H_6·2^(−(k−1)) = (9/16)(k − 1)·H_7·2^(−(k−2)) ≥ 0.) W′_α(2) < W′_α(1),")
# ---- change 3
rep("3", "Lemma J, the line \"Given\"",
    "The proof does not use p, q ≥ 5, but nothing with the prime 3 was tested, so I do not claim it.",
    "The proof of the inequality does not use p, q ≥ 5; the monotony in k uses p ≥ 5. (For p = 3: W_α(2) = (9/8)·W_α(1), `checks_ref.out`.) Nothing with the prime 3 was tested by me, so I do not claim it.")
# ---- change 4
rep("4", "the paragraph \"Status\" (of the text as returned)",
    "Proofs by hand; every lemma tested by exact counts over all signings with programs written here from the definitions (§3).",
    "Proofs by hand. Tested by exact counts over all signings, with programs written here from the definitions (§3): Lemma J (i); Lemma J (ii) with J′, on planted and hand-built decorations (the exhaustive run of J (ii) has no positive case, so it tests (i) only); the values of Statement 3 (a), (c), (d). Not tested by counts: Lemma E7 (through its constant only) and Theorem 2 (by arithmetic only).")
# ---- change 5
rep("5", "the title",
    "from below 1.0088354; nothing exact",
    "from below 1.0088354 by the second text's Theorem A with 𝒫 = {5, 7, 11}; nothing exact")
rep("5", "Statement 3 (b)",
    "(b) *Given* the third text's Proposition C (the chain formula) and the second text's Proposition P with the argument of its Theorem A (products without coincidences): K′ ≥ (1 + κ_5)(1 + κ_7)(1 + κ_11) = 11621040299/11519262720 = **1.0088354247…**; I did not read those proofs, and checked the formula by all signings only for 5 at depths 1 and 2 (129/128, 2065/2048), 7 at depth 1 (2049/2048) and the product (a).",
    "(b) By the second text's Theorem A with 𝒫 = {5, 7, 11}: K′ ≥ (1 + κ_5)(1 + κ_7)(1 + κ_11) = 11621040299/11519262720 = **1.0088354247…** (*Given:* that theorem, in `kconst/two/result.md`: for a finite set 𝒫 of odd primes no nonempty subset of which has a vanishing signed sum, the product of the chains of pairs of depth a for the primes of 𝒫 has K_same = ∏ (1 + κ_p(a)) exactly; the third text's Proposition C is then not needed. What I read of it, the statement and the lemma on the chain once more after the referee's report: its statement, its lemma on the chain with the proof, and its own proof, a few sentences on top of Proposition P; the proof of Proposition P I did not read.) By all signings I checked the formula only for 5 at depths 1 and 2 (129/128, 2065/2048), 7 at depth 1 (2049/2048) and the product (a).")
rep("5", "§4, the item of `kconst/two/result.md`",
    "Used: Proposition P and Theorem A's argument, for statement 3 (b) only; the proof of Proposition P not read.",
    "Used: Theorem A with 𝒫 = {5, 7, 11}, for statement 3 (b) only (its statement, its lemma on the chain with the proof, and its own proof read; the proof of Proposition P, on which it rests, not read).")
rep("5", "§4, the item of `kconst/three/result.md`",
    "- `kconst/three/result.md`: not opened; Proposition C (chains) as the brief states it.",
    "- `kconst/three/result.md`: not opened for the text as returned (Proposition C as the brief states it; since change 5 it is not needed). After the referee's report: the remark on Hölder's inequality in its §8, three lines.")
rep("5", "§5, the item on Statement 3",
    "- Statement 3: the chain formula and the product are the third and second texts'; the overlay is the third text's Proposition O moved to (5, 7); the computations are mine.",
    "- Statement 3: (b) is the second text's Theorem A with 𝒫 = {5, 7, 11}; the overlay is the third text's Proposition O moved to (5, 7); the computations are mine.")
rep("5", "§6, point 7",
    "7. **Statement 3 (b)** rests on two texts whose proofs I did not read. The conjecture is a guess.",
    "7. **Statement 3 (b)** is the second text's Theorem A for {5, 7, 11}; I read its proof, not the proof of Proposition P behind it. The conjecture is a guess.")
# ---- change 6
rep("6", "Statement 3 (c)",
    "it adds 1/131072 at 35 and loses 1/16384 at 7.",
    "it has 1/131072 at 35 (the product: 1/262144) and 7/16384 at 7 (the product: 8/16384).")
# ---- change 7
rep("7", "§5, the item on Lemma E7 and Hölder",
    "- Lemma E7 and the Hölder step of J′: the first text's Lemma E5, for 7.",
    "- Lemma E7: the first text's Lemma E5, for 7. The Hölder step for any number of sequences, with the tail by a power of c*, is in `kwall/w2/result.final.md`, Lemma 2 (a) (read after the referee's report, its statement and its proof; stated there for a prime q ≥ 5 as the number of sequences: \"By Hölder for q sequences, Σ_(w ≠ 0) ∏_x P_(n_x)(w) ≤ max_x h_q(n_x), h_q(n) := Σ_(w ≠ 0) P_n(w)^q, and h_q(n) ≤ (1/4)^(q−5)·h_5(n)\", with the constant 4^(−(q−5))·1025/524288). Read for six and seven sequences, the bound of its proof is 1025/2097152 and 1025/8388608; H_6 = 4097/8388608 and H_7 = 16385/134217728 here are smaller, by 3/8388608 and by 15/134217728 (`checks_ref.out`): here the sixth and seventh powers are summed, there a power of 1/4 times the fifth. There is also the remark of `kconst/three` §8 (\"by Hölder's inequality for p − 1 functions, the main term … is at most the largest of its diagonal values\"). So of the Hölder step of J′ only the two constants are new here.")
rep("7", "§5, the item on Lemma J, the sentence on (i)",
    "(i) is the first text's criterion for silence, there for 3. The additive form is in the first and second texts.",
    "Of (i): the first text's criterion for silence (its §6b) is the zero-cell half, there for 3; the other blocks' half is the parity line of its §5. The additive form is in the first and second texts.")
rep("7 and offered, first", "§2.2, the bracket after the proof (the two halves: change 7; the converse: offered)",
    "(For p = 3 this is the first text's criterion for silence, §6b.)",
    "(The zero-block half is, for p = 3, the first text's criterion for silence, §6b; the half for the other blocks is the parity line of its §5, \"n^c_y ≡ u_c for all y\".) *The converse.* Let NS(p, a) hold. Sign every subclass of a block other than the zero block, and every subclass of the zero block other than the class of 0, so that its sum is 1 if it holds an odd number of elements and 0 if an even number. By NS (1) every block c ≠ 0 has equal subclass sums; by NS (2) the zero block has the common sum w ∈ {0, 1} with w ≡ F_o; so v_(p^a) exists and v ≡ r by (5.1). (In my runs every pair (D, p^a) with NS had such a signing: 10,889 pairs in the exhaustive run, 10,313 and 25,609 in the planted ones, the lines \"NS true and the level not silent\" of the outputs.)")
rep("7", "§5, the item on Lemma J, the bracket on the factor 2^(−(p−2))",
    "(which is what makes the bound useful: without it the term at 35 would be 1/512 again)",
    "(which is what makes the bound useful: without it the term at 35 with one cell would be 4·4^(−5) = 1/256 in the form W_α, which is Lemma C's weight, and 4·H_6 = 4097/2097152, about 1/512, in the form of Lemma J′)")
rep("7", "§4, the last item (the text of W2 added)",
    "- `keven/e1/result.final.md`: its statement 7, (L3), one paragraph. The other texts: not opened.",
    "- `keven/e1/result.final.md`: its statement 7, (L3), one paragraph.\n- `kwall/w2/result.final.md`: after the referee's report, its statement 3 (Lemma 2) and the proof of its Lemma 2, one paragraph each; used for a credit only, in no proof.\n- The other texts: not opened.")
# ---- change 8
rep("8", "§2.7, the constant of Theorem 2",
    "the whole sum is c₅ + 0.000946709 (`sums_joint2.out`:",
    "the whole sum is at most c₅ + 0.000946710 (as in §1; the program has c₅ + 0.0009467087…; `sums_joint2.out`:")
rep("8", "the Conjecture, the upper end",
    "and ∏ over q ≥ 5 of (1 + κ_q) = 1.0088355455. I have not determined it",
    "and ∏ over q ≥ 5 of (1 + κ_q) < 1.0088355456. I have not determined it")
# ---- offered points
rep("offered, first", "Lemma J (i)",
    "> (i) If NS(p, a) fails, no signing has v_(p^a) existing with the parity of r; in particular N_(p^a) is empty.",
    "> (i) If NS(p, a) fails, no signing has v_(p^a) existing with the parity of r; in particular N_(p^a) is empty. (Conversely, if NS(p, a) holds, some signing has v_(p^a) existing with the parity of r: NS is exactly that condition. The converse is the referee's offered point; it is not used in Theorem 1 or 2.)")
rep("offered, second", "§2.6, the sentence on the two branches",
    "In every group that matters the second branch is the larger: for (5, 1)",
    "In all 24 groups the second branch is the larger (`checks_ref.out`): for (5, 1)")
rep("offered, third", "\"Not proved, said plainly\", the list",
    "the patterns {25, 7} 0.000052 and {5, 49} 0.000018, the patterns with three primes",
    "the patterns {25, 7} 0.000052, {5, 49} 0.000018 and {25, 49} 0.000018 (the same weight as {5, 49}; `checks_ref.out`), the patterns with three primes")
# ---- the referee's remark on the tail (a lead)
TAIL = rl("- The text's 2.4·10⁻⁶ is the tail over all patterns")
rep("the referee's remark (a lead)", "§2.6, last sentences",
    "(its `sums3.out`: 0.014670; here 0.0146695, `sums_p2.out`). ∎",
    "(its `sums3.out`: 0.014670; here 0.0146695, `sums_p2.out`). ∎ (A remark of the referee's copy A, under its table; it is a lead and has not been refereed: \"" + TAIL + "\" Theorem 1 and its numbers are not changed.)")
# ---- section 3: by the referee's report
i0 = [i for i, x in enumerate(R) if x.startswith("| Cells | Kind |")]
assert len(i0) == 1 and R[i0[0] + 1].startswith("|---|---|---|---|")
tbl = R[i0[0]:i0[0] + 7]
assert all(x.startswith("|") for x in tbl) and not R[i0[0] + 7].startswith("|"), tbl
TABLE = "\n".join(tbl)
REF = ("**By the referee's report** (`../report-referee-p2.md`, its §3 and §4; its programs are in `../referee-p2/main/` and `../referee-p2/copyB/`; I ran none of them; every count and ratio in this part is the report's, in its words where quoted, except the one recount marked as mine).\n\n"
 "- *Its method* (main copy): \"" + rl("**Method.**").replace("**Method.** ", "") + "\"\n"
 "- *The validation of that engine against the definitions* (copy B's engine, all signings): \"" + rl("- 904 planted decorations") + "\" And: \"" + rl("- Lemma J (i) on the same 904") + "\" And: \"" + rl("- 11 hand-built and 29 random small cases") + "\"\n"
 "- *The attack on the constants*: \"" + rl("**Attack on the constants**").replace("**Attack on the constants** ", "") + "\" Its table:\n\n" + TABLE + "\n\n"
 "- *The nearest cases, as the report gives them, and what was recounted from the definitions.* One cell: \"" + rl("- **One cell:**").replace("**One cell:** ", "") + "\" (the report does not list those 30 elements). Two cells, not constant: \"" + rl("- **Two cells, not constant:**").replace("**Two cells, not constant:** ", "") + "\" Three cells, not constant: \"" + rl("- **Three cells, not constant:**").replace("**Three cells, not constant:** ", "") + "\" Two cells, all constant: \"" + rl("- **Two cells, all constant:**").replace("**Two cells, all constant:** ", "") + "\" For the largest ratio with three cells, all constant (0.013887 of W′_α(3)), the report does not say whether it was recounted. And: \"" + rl("- Z_385 was not run separately") + "\" *My recount of one of them* (`checks_ref2.out`, all 1,048,576 signings, my engine): the 20 elements on Z_245 have NS(5, 1), two cells of 245, not all constant, and P(N_245) = 1/131072, which is 1/8 of W_β(2) = 1/16384, as the report says.\n"
 "- *Why nothing came nearer where all cells are constant*, in its words: \"" + rl("**Why nothing came nearer in case (α).**").replace("**Why nothing came nearer in case (α).** ", "") + "\"\n"
 "- *Outside the claim*: \"" + rl("**Outside the claim:**").replace("**Outside the claim:** ", "") + "\"\n"
 "- *Copy B's tests*: \"" + rl("- Lemma E7 one-cell formula") + "\" \"" + rl("- Lemma E7 from the definition") + "\" \"" + rl("- Statement 3 (d): the 340 + 340 neighbours") + "\" And of the values (its §3): \"" + rl("- **Copy B**").replace("**Copy B** ", "") + "\"\n"
 "- *What this adds to the reach of my tests.* Where cells are not constant: 1/8 of W_β with two and with three cells (mine: 1/16). Where all cells are constant: 1/32 of W′_α(1) with one cell, 0.018520 of W′_α(2) and 0.013887 of W′_α(3) against my 128/4097 = 0.031242…, 8192/442449 = 0.018515… and 4096/294957 = 0.013886…: the same to within 0.00001, the first two a little nearer than mine, and the second of them is the case that the report says was not recounted from the definitions. The moduli Z_77, Z_605 and Z_1225, and a stated ratio for the pair (5, 11) (1/64 of W_α(1) on Z_55), which my counts do not have. Lemma E7 tested by enumeration (I had only its constant). The first half of Statement 3 (d) reproduced. Not in its reach, by its section 5: \"" + rl("- Lemma J with four or more cells") + "\" \"" + rl("- Theorem 2 by counts") + "\"\n")
rep("(3) of the message", "§3, a new part at its end", "\n## 4. What is used from the texts, and whether I read its proof\n", "\n" + REF + "\n## 4. What is used from the texts, and whether I read its proof\n", show=False)
# ---- files line
rep("files", "the last line of §7 (the list of files)",
    "`patch_w.py` (the change of the weights) and their `.out` files;",
    "`patch_w.py` (the change of the weights), `checks_ref.py`, `checks_ref2.py` (the checks made for the changes after the referee's report) and their `.out` files; `edit_after_referee.py` (the program that made those changes, run from `result.before-referee-changes.md.txt`, a copy of the text as returned; `fix_tbl.py`, `fix2.py`, `fix3.py`, `fix4.py` are corrections of that program made before its last run; `check_changes.py` with its output checks the old and new wordings of §8, the statements' numbers and the quotations of the report);", show=False)
# ---- head paragraph
VERDICT = rl("**I found no gap in any proof")
HEAD = ("**Status after the referee's report (added 29 November 2026, " + NOW + " UTC).** One fresh instance, briefed as a referee and, by the message that told me of it, briefed to assume that the text is wrong, has read the text as it was returned, on 29 November 2026 (the date of its report file, `../report-referee-p2.md`; its programs are in `../referee-p2/`; the returned text is kept as `result.as-returned.md`). By its report it worked with two copies of itself: \"" + rl("- **Main copy:**").replace("**", "") + "\" \"" + rl("- **Copy A:**").replace("**", "") + "\" \"" + rl("- **Copy B:**").replace("**", "") + "\" Its verdict, in its words: \"" + VERDICT.replace("**", "") + "\" "
 "In its table of verdicts: Statement 3 (d), hill-climb half: \"Not reproduced.\"; Conjecture: \"Not assessed.\" Not read or not checked, in its words (its section 5, whole): \"" + rl("- The author's programs: none read or run.") + "\" \"" + rl("- `first-version/` and the brief to the author") + "\" \"" + rl("- Proofs in the quoted texts: only statements were used.") + "\" \"" + rl("- Lemma J with four or more cells") + "\" \"" + rl("- Theorem 2 by counts") + "\" \"" + rl("- Copy B grepped the `keven` and `kwall` texts") + "\" And of its own tests with the prime 3, which are outside the claim: \"The engine was not validated against the definitions for the prime 3.\" "
 "**Its eight required changes are made, and its three offered points are taken; they are listed, each with its place, the old wording and the new wording, in the new last section \"Changes after the referee's report\". No number of a statement, no constant and no step of an existing proof is changed.** Added to statements and proofs: the line for case (β) in the proof of Lemma J′ and the corrected side clause of Lemma J (both required), and the converse in Lemma J (i) with its proof in §2.2 (offered by the referee; not used in Theorems 1 and 2). Withdrawn: one sentence on the pattern 25. What its tests add to mine is in §3, \"By the referee's report\". **The referee has not yet read the changes.** The paragraph \"Status\" below is that of the text as returned, with change 4 made in it.")
assert "The engine was not validated against the definitions for the prime 3." in "\n".join(R)
assert any("Statement 3 (d), hill-climb half | Not reproduced." in x for x in R) and any("| Conjecture | Not assessed. |" in x for x in R)
rep("(2) of the message", "the head, a new paragraph before \"Status\"", "\n\n**Status.** Written by one fresh instance", "\n\n" + HEAD + "\n\n**Status (of the text as returned).** Written by one fresh instance", show=False)
# ---- the last section
out = ["", "## 8. Changes after the referee's report", "",
       "Made on 29 November 2026 by the program `edit_after_referee.py`, which requires each old wording to occur exactly once and takes the referee's sentences from its report. The numbers are those of the report's list of required changes; a change with several places has several entries. The referee has not read them. The text as returned is `result.as-returned.md`.", ""]
for num, place, old, new in CH:
    out += ["- **%s; place: %s.**" % (("Change " + num) if num[0].isdigit() else num[0].upper() + num[1:], place), "    - Old: " + old.replace("\n", " ⏎ "), "    - New: " + new.replace("\n", " ⏎ "), ""]
out += ["- **Added, with no old wording:** the paragraph \"Status after the referee's report\" at the head (the label of the next paragraph changed from \"Status.\" to \"Status (of the text as returned).\"); the part \"By the referee's report\" at the end of §3; in the list of files, the programs and copies of this round; this section.",
        "- **Not changed:** the statements and numbers of Theorems 1 and 2, the constants of Lemmas J, J′, E7 and every proof step, beyond the entries above. In particular the referee's remark on the tail is given as a remark (§2.6) and Theorem 1's sum is not lowered.",
        "- **Sentences of the text as returned that the referee's tests go beyond, left as they stand because they describe my tests:** \"The tests of Lemma J (ii) never come nearer than a factor 16 to its bounds\" (Status) and \"none nearer than 1/16 to its bound\" (§6, point 1): the referee came to 1/8 where cells are not constant (§3).", ""]
s = s.rstrip("\n") + "\n" + "\n".join(out)
open('result.md', 'w', encoding='utf-8').write(s)
print("changes listed:", len(CH), "; entries by number:", {n: sum(1 for c in CH if c[0] == n) for n in dict.fromkeys(c[0] for c in CH)})
