"""The changes after the referee's report (../report-referee-e1.md): applied to result.md, and listed in its new §9.
usage: after_referee.py HH:MM   (the time of the change, by `date`)"""
import sys
now = sys.argv[1]
s = open('result.md').read()
assert s == open('result.as-returned.md').read(), "result.md is not the text as returned"
changes = []          # (referee's number or label, place, old, new, note)
def rep(label, place, old, new, note=""):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new); changes.append((label, place, old, new, note))

HEAD = ('''**Status after the referee's report (added 28 November 2026, ''' + now + ''' UTC).** One fresh instance, briefed as a referee and, by the message that told me of it, briefed to assume that the text is wrong, has read the text as it was returned (`../report-referee-e1.md`; its programs are in `../referee-e1/`; the returned text is kept as `result.as-returned.md`). Its verdict, in its words: "I found no gap in any proof and no decoration that breaks a claimed inequality. One constant is printed too coarsely for five of the text's own numbers to follow from it." In its table of verdicts Lemmas 1, 2, 3a, 3 (i), (ii), Theorem A (a), its general form and (b), and Proposition C "hold as written"; Theorem A (c) "Holds, with a change of wording for the constant"; Corollary B "Holds given Theorem K and the first text's Theorem 2; all numbers reproduced, five only with the exact fraction"; of statements 7 and 8: "Every number reproduced." It required three changes (none to a statement's content, a number or a proof step: the printed precision of U_1*, the condition in the title and Status, one credit) and offered six. All nine are made; each is listed with its place, the old and the new wording in §9, "Changes after the referee's report". **The referee has not yet read them.** Not read or not checked by it, in its words (its section 5, shortened): "Theorem K's premises (O) and (T); the tail 5.5·10⁻⁵ of `root/one` §4 (one rough estimate by hand, not rederived); Lemma 5 of `quarter/two`"; "First text, lines 489 to 610, except its "Roads tried" sentence. Third text, beyond Proposition O and lines 440 to 449 and 552 to 555. `root/one`, beyond its §1 definitions and §4"; "The author's programs. I ran none; I read only the decorations listed in `demo.py`, his outputs and count files"; "Lemma 3 with a positive share: nothing for m with two primes other than 35 and 55, nothing for q ≥ 11, nothing above 16 elements"; "Lemma 3a: norm 8 and 9 for non-squarefree m other than 25 and 49; three primes beyond norm 5"; "The 24-element record was not recomputed"; "Print: no search (no network)". Role E2's text it read in its statements only ("not its proofs"), after its verdicts on this text were written. What its tests add is in §3 ("By the referee's report"), its comparison with role E2's text in §5.

''')
rep("2 (required)", "the title",
    "K_same < 1.205561 (pairs), < 1.190002 (a four); the divisors 3m reduced to m;",
    "K_same < 1.205561 (pairs), < 1.190002 (a four), given Theorem K (itself conditional on its (O) and (T)); the divisors 3m reduced to m;")
rep("task (2) of the message that told me of the report", "the head, before the Status",
    "**Status.** Written by one fresh instance in under an hour (begun 20:11 UTC, closed 21:02 UTC, both by the clock of the machine). Not refereed, not in Lean, read by no person.",
    HEAD + "**Status (of the text as returned).** Written by one fresh instance in under an hour (begun 20:11 UTC, closed 21:02 UTC, both by the clock of the machine). Not refereed when it was returned (since then by one fresh instance: the paragraph above), not in Lean, read by no person.",
    "the new paragraph is not repeated here; in the old Status, \"Not refereed\" was no longer exact")
rep("2 (required)", "the Status",
    "**Not reached: 1.20 for all of shape (1b).** What is proved is for the part",
    "**Not reached: 1.20 for all of shape (1b).** The numbers of the title, 1.205561 and 1.190002, are given Theorem K (itself conditional on its (O) and (T)). What is proved is for the part")
rep("1 (required)", "§1, statement 5 (c)",
    "(c) u_A(D) < U_1* := 0.018323 (the exact fraction is in `sums_small.out`): the sum,",
    "(c) u_A(D) < U_1* := 0.0183225 (rounded up; the exact fraction is in `sums_small.out`, and the numbers of Corollary B and Proposition C are computed from it): the sum,")
rep("1 (required)", "§1, statement 5 (c), its last parenthesis",
    "(0.000058; the three numbers are rounded, the sum 0.018323 is rounded up).",
    "(0.000058; the three numbers are rounded).",
    "left as it was: the third line of Corollary B has \"1 + t_1 + 0.018323 + …\", a coarser number that is still above U_1*; that line is true as it stands. No number of Corollary B or of Proposition C is changed: I checked (`check_ref.out`) that the five numbers of the referee's table (1.205561, 1.194713, 1.191097, 1.170330, 1.188296) follow from 0.0183225 and from the exact fraction, and not from 0.018323")
rep("6 (offered)", "§1, statement 8, last sentence",
    "which no decoration has together; Theorem A replaces both",
    "which no decoration with small layers has together (this is shown for small layers only: by Theorem A, given Theorem K); Theorem A replaces both")
rep("5 (offered)", "§2, proof of Theorem A (c)",
    "`sums_small.py` adds the 16,581 patterns with N ≤ 33 one by one (those of the kinds named), and bounds ALL patterns",
    "`sums_small.py` adds one by one those of the 16,581 patterns with N ≤ 33 that are of the kinds named (3,922 of them: 1,961 without 3, and 1,961 with 3 at rank 1 and another prime), and bounds ALL patterns",
    "counted again by `check_ref2.py`")
rep("9 (offered)", "§3, the item on Lemma 3",
    "75 with two cells: 1/1024 against 1/512). Inequality (i):",
    "75 with two cells: 1/1024 against 1/512; these are the ratios met in MY runs: the referee found equality also at m = 25 with two cells, by D = {55, 10, 5, 35, 15, 45, 51, 6, 36, 66, 21} on Z_75, which I then evaluated with my evaluator: layers (2,2), two cells, P(v_75 new at 75, ≡ r) = 1/512, equal to the bound (ii); `check_ref.out`). Inequality (i):")
rep("7 (offered)", "§3, the item on Proposition C",
    "121 have elements prime to 3 in both classes or in none (outside the proposition)",
    "121 have elements prime to 3 in both classes (outside the proposition; none has them in no class)",
    "counted again by `check_ref2.py`: 121 in both classes, 0 in none, 25 in one")
rep("5 (offered)", "§3, the item on the sums",
    "exact fractions; the patterns with N ≤ 33 one by one (16,581), the rest by the first text's formula and allowance (< 0.0000574).",
    "exact fractions; the patterns with N ≤ 33 one by one (16,581 in all; U_1* uses 3,922 of them: 1,961 without 3, and 1,961 with 3 at rank 1 and another prime), the rest by the first text's formula and allowance (< 0.0000574).")

REFTESTS = '''- **By the referee's report** (`../report-referee-e1.md`, its sections 3 and 4; programs of its own in `../referee-e1/` with an evaluator of its own, `ev.py`; in its words "No failure in any run"). I have not run its programs and have opened none of its outputs: every number in this item is the report's. What its tests add to the reach of mine:
    - *Lemma 3* (`t_l3.py`, four runs), signing by signing as here, "then (i) with the right side computed from F alone, then (ii)": "23,425 decorations of at most 16 elements, 48,543 pairs of a decoration and a divisor, positive share in 6,282, e ≥ 1 with a positive share in 300, equality in (i) 5,457 times and in (ii) 299 times". By kind (decorations; pairs; pairs with a positive share): overlays for q = 5 on Z_15, 45, 75, 105, 225, 315, with several cells, pairs or fours (2,104; 3,748; 1,762); overlays for q = 7 with one cell (2,103; 2,103; 1,731); overlays for q = 7 on Z_147 with two cells (599; 1,198; 392); planted for m = 5 (2,103; 2,103; 467), m = 7 (2,103; 2,103; 354), m = 25 (2,701; 5,402; 340), m = 35 (2,701; 8,103; 645), m = 49 (2,103; 4,206; 89), m = 55 (2,701; 8,103; 310), m = 65 (2,103; 6,309; 192, "all at d = 15, none at 195"); random (2,104; 5,165; 0). The equalities: "Bound (ii) is attained at 75 with two, three and four cells (1/512, 1/1024, 1/2048), at 147 with two cells (1/8192), at 105 (1/1024) and at 165 (1/16384)." Beyond my runs these are: positive shares for q = 7 with two cells, for m = 49 and for m = 55; equality at 75 with two cells, at 147 and at 165; decorations of up to 16 elements (mine: 14).
    - *Lemma 3, exhaustive* (`t_exh.py`), the case my exhaustive runs left out: "every decoration on Z_15 with layers (4,4) and at most four elements ≡ 0 (mod 3). 617,400 decorations, positive share in 19 (all 1/2048)." And the layers (6,2) and (2,6), "which the text does not claim: 1,973 decorations, 4,227 pairs, positive in 99, no failure of (i) or (ii)."
    - *Lemma 3a* (`t_rel.py`; "A complete search by meeting in the middle with a linear hash"): "Norm ≤ 9, complete: m = 5, 7, 11, 13, 25, 35, 49, 55, 65, 77, 85" (eleven moduli), "Every relation is ± a coset of prime order"; norm ≤ 7 for m = 125, 175, 245; "Norm ≤ 5 only: m = 385"; and a control at m = 15, where 3 | m, which finds relations that are not cosets. (My lists were complete only for m = 5 and 7, and otherwise stopped at five nonzero entries or at combinations of cosets with small coefficients.)
    - *Lemmas 1, 2 and Theorem A* (`t_ac.py`, mode A, two runs): "52,603 decorations of at most 14 elements on 17 moduli: 40,129 with small layers, 6,661 with a layer of three or six, 5,813 other." Lemma 1 at 126,496 pairs (a value in 29,252); Lemma 2 at 586,772 pairs of a layer and a divisor (a flat signing in 396,127); the general form of (a) on all 52,603 ("in 887 the layer is flat at some d with 9 ∣ d with a nonzero sum"); (a), (b), (c) for small layers on 40,129: "(b) holds with equality in 38,389; u_A is positive in 4,365, largest 21/2048" (the largest in my runs was 5/512).
    - *Proposition C* (mode C, one run): "42,930 decorations; by layer size 1 to 6: 4,757, 9,408, 9,546, 9,721, 4,763, 4,735"; (i) at 89,013 pairs (a value in 33,504), (ii) at 107,436 pairs (a value in 28,357), (iii) at every signing; "Reduction of shape (1c): 87,999 decorations of shape (1c), 1,185 of them with a division"; and the decorations of my first faulty run gone through again (`t_recheck.py`): "121 have both classes occupied; the 25 with one class pass my check."
    - *The sums* (`sums_ref.py`, "written from the definitions in `root/one` §4 and `kconst/one` §6, not from the author's code"): "U_1 = 0.018322497177. My exact fraction equals the author's digit for digit"; every number of Corollary B, of Proposition C, of (L2) and of the table of statement 8 reproduced, five of them "only with the exact fraction" (change 1 of §9); and of the single decorations: "38529/32768 with 321/32768 on Z_405; 581/512 with 5/512; 73/64 with 1/64 at 45; 257/256 with 1/256 at 35; 5/32 and 1/32 for the two triples."
    - *Its limits, in its words:* "Lemma 3 with a positive share: nothing for m with two primes other than 35 and 55, nothing for q ≥ 11, nothing above 16 elements"; "Lemma 3a: norm 8 and 9 for non-squarefree m other than 25 and 49; three primes beyond norm 5"; "The 24-element record was not recomputed"; "The author's programs. I ran none".
'''
rep("task (3) of the message", "§3, a new item before \"Not tested by enumeration\"",
    "- **Not tested by enumeration:** Lemma 3 for decorations of more than 14 elements,",
    REFTESTS + "- **Not tested by enumeration by MY programs** (for the referee's reach and limits see the item before)**:** Lemma 3 for decorations of more than 14 elements,",
    "the new item is not repeated here")
rep("4 (offered)", "§5, the item on the brief",
    "(i) (the exact supremum for one prime q ≥ 5) is not done; it would win at most 0.0006 here (0.008885 against 1/120).",
    "(i) (the exact supremum for one prime q ≥ 5) is not done; for the prime 5 alone it would win at most 0.0006 here (0.008885 against 1/120); for 7 the bound is 0.000992 against the record's 4097/8388608, so over all primes the margin is about 0.0011 (the referee's count; by mine 0.00055 + 0.00050, `check_ref.out`).")
rep("8 (offered)", "§5, the item on the first text, on Lemma 1",
    "Here it is proved and tested, and the two things it \"needs\" are supplied",
    "Here it is proved, and the proof is what is new (by the third text's own later note, in its §10, its referee had already tested the statement: \"the referee has since tested it; it is still not written out\"), and it is tested again; and the two things it \"needs\" are supplied")
rep("3 (required)", "§5, the item \"Mine\"",
    "- *Mine:* Lemma 2; Lemma 3a; Lemma 3 (the decoration F,",
    "- *Mine:* of Lemma 2 only the statement for every odd d and its proof by unit vectors: for d a power of 3 and a layer of two or four, this is step (a) of the first text's Lemma S (§7c): \"every cell inside D_1, D_2 is flat with value 0: all its classes have sums 0\" (I had read that step, and reread it now; the text as returned did not credit it); Lemma 3a; Lemma 3 (the decoration F,")

S5 = '''- *Two texts of the same hour, read now in their statements only* (roles E2 and E3 of the same brief; by the brief the three instances worked at the same time without seeing each other; I did not see theirs, and by the message that told me of them they did not see mine. I have not read their proofs and build on nothing of them; what follows was added after the referee's report). **Role E2's text** (`../e2/result.md`) has, by its statements, as its Lemma 1 the stripping lemma (Lemma 1 here), as its Lemma 2 the level 3m with the decoration of the classes 0 and 1 and the signs of the class 1 reversed ((★) and F̃ here; its last sentence is Proposition C (i)), as its Lemma 5 (0) a stronger form of Lemma 2, as its Theorem 1 the reduction for a layer in one class (Proposition C (i) to (iii)), and in its Theorem 3 the numbers of Proposition C for a layer of one, two and four, and bounds for three, five and more. So Lemma 1, (★) with F̃, Lemma 2 and Proposition C are not mine alone: each of the two texts has them with a proof of its own. Lemma 3 (the factor (1/4)·2^(−e) and the weights of the divisors 3m for small layers), Lemma 3a as stated, Theorem A and Corollary B I did not find among its statements. **Role E3's text** (`../e3/result.md`) has, by its statements, the stripping lemma for every prime p and p² | d (its Lemma S), a slicing lemma for several primes that divide d exactly (its Lemma M; for the one prime 3 this is (★)), and an exact recursion through one particular first layer (its Proposition R; its hypotheses, in its words: "for each q of a set 𝒫 of primes ≥ 5 the two pairs of the first layer of 3 sit at ONE residue modulo q^(m_q), not ≡ 0 modulo q; every other nonzero class modulo q holds one pair, and these pairs are ≡ 0 modulo 3^k and modulo the other prime powers; D_1 is ≡ 0 modulo 3 and modulo every q of 𝒫"), with a bound from above for the decorations with that first layer (its Corollary R2: K_same < 1.18051, given, by its statement, its Proposition R, Theorem 1 of the third text, Theorem K with its condition and the first text's Theorem 2 (0)). Theorem A here is an inequality, not an equality, and is for every first layer with two or four elements in each class. By its title that text has K_even > 1.1774991551. So **"the record" of this text** (the third text's 9876481/8388608 = 1.177368…, in statements 7 and 8, in §3 and in the title's "where the 0.07 is lost") **is the record as it stood when this text was written**; the comparisons with it are left as they were.
- *The referee's comparison with role E2's text* (section 6 of its report). This is the referee's comparison of statements, not mine: by its report, "My verdicts were written to `verdicts-before-reading-e2.md` at 21:29:31 UTC, before I opened the other text. I read its statements only, not its proofs." In its words:
    - "**Stripping lemma.** Its Lemma 1 is the same statement as E1's Lemma 1, with the middle term v_d(D₀) that E1 has in Proposition C (ii). They agree exactly."
    - "**The level 3m.** Its Lemma 2 is E1's (★) with F̃ (its D⁺ with the signs of D₁ reversed); its last sentence is E1's Proposition C (i). They agree."
    - "**Two or four elements.** Its Lemma 5 (0) says the signs add up to 0 at every residue modulo d, for d > 1. That is stronger than E1's Lemma 2, which E1's proof also gives without stating it. The two agree where they overlap."
    - "**Three elements.** Both have constant signs and probability at most 1/4."
    - "**The layer in one class.** Its Theorem 1 is the set equality that E1's (i) to (iii) give as an inequality."
    - "**Numbers that agree exactly.** n = 1: 1.014671. n = 2: 1.139148. n = 4: 1.108029. The same formula σ₀ + c_n·(K̄ − 1), and the same σ₀ = 0.014671, K̄ = 1.248953, κ_odd = 0.660888."
    - "**Numbers that differ.** For n = 3, E1 has 1.179893 with K_odd granted; E2 has 1.143339 without K_odd, because all divisors at which three elements vanish have one level of 3. E2's is the sharper bound; the two do not contradict each other."
    - "**Where E2 has more.** E2 bounds layers of five and more (1.154111, 1.170827, 1.166467), where E1 has none. If E2's Theorem 3 stands, E1's first exception closes: for n₁ = n₂ = 2 over any inner decoration of shape (1c), K_same(D) < 1 + 1/8 + U_1 + (1/4)·0.170827 < 1.186030. What would then be left for 1.20 is only an inner decoration of shape (1b) with six or more elements in a class."
    - "**Its Lemma 4** (relations by number of nonzero coordinates, squarefree order) and E1's Lemma 3a are different statements; where both speak they agree."

    The remark under "Where E2 has more" is the referee's, and it is conditional as it says ("If E2's Theorem 3 stands"). I have not read E2's proofs and do not know what a referee of that text found. **Corollary B, statement 7 and Proposition C are not changed by it**: as this text stands, the first exception of Corollary B is open for a layer of five or more elements (and of three, if K_odd is not granted), and (L1), (L2) are what is left. (The arithmetic of the remark alone I checked: 1 + 1/8 + U_1* + (1/4)·0.170827 = 1.186029…, `check_ref.out`.)

'''
rep("task (4) of the message", "§5, two new items at its end",
    "\n## 6. What I am least sure of, in the order in which a referee should attack",
    S5 + "## 6. What I am least sure of, in the order in which a referee should attack",
    "the new items are not repeated here")
rep("housekeeping", "§8, the list of files",
    "`fix5.py` (one-off scripts that put this file together).",
    "`fix5.py` (one-off scripts that put this file together); after the referee's report: `check_ref.py` (`check_ref.out`), `check_ref2.py` (`check_ref2.out`), `after_referee.py` (it made the changes of §9 and wrote that section), `result.as-returned.md` (the text as returned; a copy made by the author of the brief).")

# §9
order = ["1 (required)", "2 (required)", "3 (required)", "4 (offered)", "5 (offered)", "6 (offered)", "7 (offered)", "8 (offered)", "9 (offered)",
         "task (2) of the message that told me of the report", "task (3) of the message", "task (4) of the message", "housekeeping"]
out = ["", "", "## 9. Changes after the referee's report", "",
       "The report is `../report-referee-e1.md` (one fresh instance; it read this file as it stood before this section and before the first paragraph of the head; that text is kept as `result.as-returned.md`). Its verdict: \"I found no gap in any proof and no decoration that breaks a claimed inequality. One constant is printed too coarsely for five of the text's own numbers to follow from it.\" It requires three changes and offers six. I checked each against the texts and with programs of mine before making it (`check_ref.py`, `check_ref2.py`). All nine are made; so are the three additions that the message telling me of the report asked for (a paragraph at the head, an item in §3, two items in §5). **No statement, constant or proof step is changed**, except the printed precision of U_1* (change 1), the condition added to the title and the Status (change 2), and the words \"with small layers\" in one sentence of statement 8 (change 6). Made on 28 November 2026 at " + now + " UTC by `after_referee.py`; **the referee has not read the text since.** Programs run for it: through `~/bin/cap2g.sh`, one at a time, a few seconds each.", ""]
titles = {"1 (required)": "**Required change 1 (the constant U_1*): made**, in the referee's words.",
          "2 (required)": "**Required change 2 (title and Status with their condition): made**, with the referee's clause.",
          "3 (required)": "**Required change 3 (the credit for Lemma 2): made.** I reread step (a) of the first text's Lemma S (§7c) first: it shows, for d a power of 3 and classes of at most four elements, that \"on the event every cell inside D_1, D_2 is flat with value 0: all its classes have sums 0\".",
          "4 (offered)": "**Offered change 4 (the margin for one prime): made.** Checked: 0.008885 − 1/120 = 0.00055 for 5 and 0.000992 − 4097/8388608 = 0.00050 for 7 (`check_ref.out`).",
          "5 (offered)": "**Offered change 5 (how many patterns the sum uses): made**, in two places.",
          "6 (offered)": "**Offered change 6 (\"with small layers\"): made.**",
          "7 (offered)": "**Offered change 7 (\"in both classes or in none\"): made.**",
          "8 (offered)": "**Offered change 8 (what is new in Lemma 1): made.** Checked in the third text: its §10 has, under \"Left as written, though no longer the state of things\", \"§8, \"not written out, not tested\" of the remark on 9 | d (the referee has since tested it; it is still not written out)\".",
          "9 (offered)": "**Offered change 9 (equality at m = 25 with two cells): made, in §3 only.** Evaluated first with my evaluator (`check_ref.out`): the referee's eleven elements on Z_75 have layers (2,2), two cells of 75, and P(v_75 new at 75, ≡ r) = 1/512 = 2^(−1)·4^(−4). The sentence in statement 4 (\"Equality in (ii) is met in the tests for m = 25 with three and with four cells and for m = 35\") is left as it was: it is true of my tests and is not the whole of what is now known.",
          "task (2) of the message that told me of the report": "**Added at the head (asked for by the message that told me of the report), and the old Status made exact.**",
          "task (3) of the message": "**Added in §3 (asked for by the same message): what the referee's tests add, by its report.**",
          "task (4) of the message": "**Added in §5 (asked for by the same message): the two texts of the same hour, and the referee's comparison with role E2's text.**",
          "housekeeping": "**Changed besides:** the list of files."}
for lab in order:
    items = [c for c in changes if c[0] == lab]
    assert items, lab
    out.append(titles[lab])
    for _, place, old, new, note in items:
        if "not repeated here" in note:
            first = old.strip().split("\n")[0]
            line = "- *Place:* " + place + ". *Old:* " + ("nothing; the addition stands before \"" + first[:60] + "…\"" if not old.startswith("**Status.**") else "\"" + old + "\"") + ". *New:* " + ("the paragraph \"Status after the referee's report\", and then: \"" + new[len(HEAD):] + "\"" if old.startswith("**Status.**") else "the added text") + " (" + note + ")."
        else:
            line = "- *Place:* " + place + ". *Old:* \"" + old + "\" *New:* \"" + new + "\"" + (" (" + note + ".)" if note else "")
        out.append(line)
    out.append("")
out.append("**Not done, and why.** Corollary B, statement 7 and Proposition C are not changed in the light of role E2's text (the message asked for that, and I have read none of its proofs). The third line of Corollary B keeps its \"0.018323\" (true, coarser). Nothing else in the text is changed; in particular the comparisons with \"the record\" are those of the hour of writing (§5).")
s = s.rstrip("\n") + "\n".join(out) + "\n"
open('result.md', 'w').write(s)
print("changes:", len(changes), "; by label:", {lab: sum(1 for c in changes if c[0] == lab) for lab in order})
