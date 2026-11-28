# edit_after_referee.py -- makes result.md from result.as-returned.md: the referee's seven required changes, the additions the
# coordinator asked for, and the last section listing them.  Reads the counts it writes from order_*.out.  Safe to rerun.
import re, subprocess, sys
src = open('result.as-returned.md').read()
s = src
log = []   # (referee's change or kind, place, old, new)
def rep(ref, place, old, new, note=""):
    global s
    assert s.count(old) == 1, (place, s.count(old))
    s = s.replace(old, new)
    log.append((ref, place, old, new, note))
def insert_before(ref, place, anchor, text, first_words):
    global s
    assert s.count(anchor) == 1, (place, s.count(anchor))
    s = s.replace(anchor, text + anchor)
    log.append((ref, place, None, first_words, ""))

# counts by command
a32 = open('order_all32.out').read()
m = re.search(r"graphs (\d+) ; excluded with order 0: (\d+) ; order 1 needed: (\d+) ; excluded by neither: (\d+)", a32)
g32, ok32, sec32, no32 = map(int, m.groups()); assert (g32, ok32, sec32, no32) == (1261, 1261, 0, 0)
parts = []
for i in range(3):
    t = open('order_29_%d.out' % i).read()
    m = re.search(r"graphs (\d+) ; excluded with order 0: (\d+) ; order 1 needed: (\d+) ; excluded by neither: (\d+) ; seconds ([\d.]+)", t)
    parts.append((int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), float(m.group(5))))
g29 = sum(p[0] for p in parts); sec29 = sum(p[2] for p in parts); no29 = sum(p[3] for p in parts)
assert g29 == 262143 and no29 == 0
sec29_list = ", ".join(str(p[2]) for p in parts[:-1]) + " and " + str(parts[-1][2])
secs_runs = "%.0f to %.0f s" % (min(p[4] for p in parts), max(p[4] for p in parts))
two = open('two_primes.out').read()
assert two.count("equal: True") == 3 and "K_other by all signings = 5/8" in two and "K_other by all signings = 17/32" in two
now = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()

# ---- change 7: the title
rep("7", "title",
    r"shared elements never help on the sets of primes checked (up to 29)",
    r"shared elements never help on the 34 sets of primes checked ({3, 5, 11, 13}, the 32 sets of U6, and {3, …, 29})")

# ---- status
rep("status", "Status paragraph, second sentence",
    r"Refereed by nobody, read by no person, nothing in Lean, nothing searched in print (no network).",
    r"Refereed by one fresh instance (the next paragraph), read by no person, nothing in Lean, nothing searched in print (no network).")
refereed = r"""**Refereed.** One fresh instance refereed the text as returned (`result.as-returned.md`) on 28 November 2026, briefed to assume that it is wrong (its report: `../report-referee-u.md`; its programs: `../referee-u/`). Its verdict, in its words: "I found no gap, no wrong step and no decoration that breaks a claimed bound. Every decisive number recomputes with programs of my own; one rounding is off. The required changes are wording and credits; none changes a statement or a constant." What it did not read or check is in section 5 of its report; in short, in its words: "Proofs of the quoted texts. Not re-refereed. I read the statements used and the places of use: base text §1, §4, §5, §6, §7; Road A §1, §2 and the remark in §6; night text §1; Road C's head and C1 (d)."; of my programs, "Read whole: `lb.py`, `lb_all.py`, `ushare.py`, `omega_cut.py`, `omega29.py`.", "Read in part: `enum_share.py`, `test_split.py`.", "Not read: `ulib.py`, `test_share.py`, `second2145.py`, `kinds2145.py`, `more.py`, `test_u5.py`, `lb_pairs.py`, `omega29b.py`, `fam2145.py`.", "None rerun, except `lb.bound` imported read-only for the one graph."; and "Not counted by signings by me:" "K_other on multiples of 2145 (only U1 (c) on Z_6435 at up to 18 elements);" "any decoration with a prime ≥ 17;" "the 24 lines of the "kinds" table one by one;" "the split of U8 (b) (checked by reading only);" "the texts' bounds for the terms (Theorem A, Lemma C, Corollary Y)." It required seven changes. All seven are made and are listed in the new last section, "Changes after the referee's report" (§9: each with its place, the old wording and the new wording), together with what the coordinator asked to be added (this paragraph; in §3 what the referee's own recomputations and tests add, by its report; in §5 its comparison with role S's text). **The referee has not yet read the changes.** They were made between 19:02 and NOWTIME UTC on 28 November 2026, by the machine's clock; the text as returned is kept, untouched, as `result.as-returned.md`.

""".replace("NOWTIME", now)
insert_before("status", "head, after the Status paragraph", "Notation of the texts: D a decoration of r elements", refereed, "**Refereed.** One fresh instance refereed the text as returned …")

# ---- change 4: U2 (iii)
rep("4", "§1, Corollary U2 (iii)",
    r"(iii) If no element is shared, K_other(D) = K_fam(𝒫).",
    r"(iii) If no element is shared, K_other(D) = K_fam(𝒫); with a shared element K_other = K_fam can hold; it does whenever W_non(G) = 0, as for two primes (the referee's three decorations, recounted by all signings with `two_primes.py`: [1, 3, 5, 9, 12] and [1, 2, 3, 9] on Z_15 have 5/8 = K_fam({3, 5}), and [1, 3, 6, 9, 12, 14, 18] on Z_21 has 17/32 = K_fam({3, 7}); each is single at both primes and has a shared element).")

# ---- change 2: U5
rep("2", "§1, Proposition U5, the sentence after the display",
    r"The right side depends on G only (not on how many elements are shared), and is computable exactly.",
    (r"The right side depends on G and on the order chosen for the maximal unshared sets (not on how many elements are shared), and is computable exactly; every order gives a valid bound, and the bounds differ. The order of my programs (`lb.py`, `lb_all.py`), so that a reader can make the same numbers: first by decreasing size, ties by the increasing list of the primes of the set (the lists compared prime by prime from the smallest); and only if that order does not give W_ind(G) − LB(G) < K_fam(𝒫), by increasing size with the same tie-breaking; the margin reported is that of the first order when it is positive, otherwise the larger of the two. In the runs of U6 the first order sufficed for all G32 graphs; in the run of U6′ it did not for SEC29 of the G29 graphs (SEC29LIST in the three parts), and the second order excluded each of them (`order_count.py`, run after the referee's report: `order_all32.out`, `order_29_*.out`).")
    .replace("G32", "{:,}".format(g32)).replace("SEC29LIST", sec29_list).replace("SEC29", str(sec29)).replace("G29", "{:,}".format(g29)))

# ---- change 1: U8, the list of what is given; the rounding
rep("1", "§1, Theorem U8, first sentence",
    r"""*Given* the base text's Theorem 2, its Lemma T and the accounting in the proof of its Proposition S (its paragraph "A composite e"), the first text's Lemma C with the facts on patterns quoted in the base text's §1, and Road A's Theorems A and B and Corollary E.""",
    r"""*Given* the base text's Theorem 2, its Lemma T and the accounting in the proof of its Proposition S (its paragraph "A composite e"), the base text's Lemma X and Corollary Y, which enter through the paragraph "A composite e", the first text's Lemma C with the facts on patterns quoted in the base text's §1, the definitions of live level and rank in the night text's §1, Road A's Theorems A and B and Corollary E, Road A's Lemma 1, for D\*, and the computations of U6 and U6′ (U2, U4, U5; 1,023 and 262,143 graphs).""")
rep("1", "§1, Theorem U8 (b)",
    r"< 0.660887260980380652 = c\* + 4.85·10^(−14);",
    r"< 0.660887260980380652 < c\* + 4.85·10^(−14) (the value of B_23 − c\* is 4.8405·10^(−14));")
rep("1 (the same rounding at its other place)", "§2.8 (d)",
    r"f_p/4 > B_23 − c\* = 4.85·10^(−14).",
    r"f_p/4 > B_23 − c\* (which is 4.8405·10^(−14), less than 4.85·10^(−14)).")
rep("1", "§2.8 (b), the sentence on D\\*",
    r"For D\*: v is new at e, counted by B_e, with the factor 1/2 of ε_1 = ε_2.",
    r"""For D\*: v is new at e, counted by B_e, with the factor 1/2 of ε_1 = ε_2; for D\*, v ≠ v_1(D\*) because v_1(D\*) is the value of D at 3, which divides L_0; that is what makes v "new" at a prime e.""")

# ---- change 2: U8 (e)
rep("2", "§1, Theorem U8 (e), the opening parenthesis",
    r"> (e) (The reduction of the question; the induction is the argument of (c), and one estimate in it is NOT proved for all P.)",
    r"""> (e) (The reduction of the question; the induction is the argument of (c), and one estimate in it is NOT proved for all P. The induction carries more than "K_other ≤ B_P": it carries "a decoration with K_other ≥ c\* is, after division, single at every prime ≤ P", and it uses c\* ≤ B_P.)""")
rep("2", "§1, Theorem U8 (e)",
    r"(U6 and U6′: true for P ≤ 29)",
    r"(true for P ≤ 29: for P = 3 and 5 it is U2 (ii) directly, not U6; for the primes P from 7 to 29 it is U6 and U6′)")
rep("2", "§1, Theorem U8 (e), last sentence",
    r"By U5 the hypothesis follows from an inequality about the family alone: W_non(G) > Loss(𝒫) − LB(G) for every nonempty graph G on 𝒫 = {3,…,P}.",
    r"By U5 the hypothesis follows from an inequality about the family alone: W_non(G) > Loss(𝒫) − LB(G), for some order of the maximal unshared sets, for every nonempty graph G on 𝒫 = {3,…,P}.")
rep("2", "§2.8 (e), first sentence",
    r"*(e)* Induction on P as in (c): given the bound B_P and the hypothesis at the next prime P′, a decoration without the single structure at P′ has K_other ≤ B_P − f_(P′)/4, which is below c\* if B_P − c\* < f_(P′)/4",
    r"""*(e)* Induction on P as in (c). It carries more than "K_other ≤ B_P": it carries "a decoration with K_other ≥ c\* is, after division, single at every prime ≤ P", and it uses c\* ≤ B_P (my reason for that, added with this change: the accounting of (b), cut after P, applies to the family's members, which are single at every prime of their moduli, and c\* is the supremum of their values; at P = 23 and 29 it is also seen in the numbers). Given this at P and the hypothesis at the next prime P′: a decoration with K_other ≥ c\* is single at every prime ≤ P; without the single structure at P′ it would have K_other ≤ B_P − f_(P′)/4, which is below c\* if B_P − c\* < f_(P′)/4""",
    "the words in quotation marks are the referee's; the reason in parentheses is mine and new")

rep("2", "§2.8 (e), the end of the same sentence",
    r"); otherwise the argument of (b) gives B_(P′).",
    r"); so it has the single structure at P′ as well, and the argument of (b) with the cut after P′ gives K_other ≤ B_(P′) for it; a decoration with K_other < c\* is below B_(P′) because c\* ≤ B_(P′).")

rep("2", "§1, Proposition U6′",
    r"for each of the 262,143 nonempty graphs on them W_ind(G) − LB(G) < K_fam(𝒫) in exact fractions;",
    r"for each of the 262,143 nonempty graphs on them W_ind(G) − LB(G) < K_fam(𝒫) in exact fractions (with the first order of U5, or, for 16 of the graphs, the second);")

# ---- change 5: U7
rep("5", "§1, Observation U7, last sentence",
    r"and makes those in which they stand on opposite sides more frequent (by 2^(m−1) for m shared elements); it never restores a composite value.",
    r"and makes those in which they stand on opposite sides more frequent: each surviving coincidence is 2^m times as frequent as in the family, for m shared elements (2^(m−1) is the loss kept in the example 11–13, as a multiple of the family's whole loss: half of its four coincidences survive); it never restores a composite value.")

# ---- change 2: the referee's graph on ten primes, recorded as its finding
rep("2", "§1, Not proved (1)",
    r"(for one edge pq it is the second difference of Loss, at most 0.054 of f_p f_q W_all(𝒫∖{p,q}) in the 45 cases); I did not make it.",
    r"""(for one edge pq it is the second difference of Loss, at most 0.054 of f_p f_q W_all(𝒫∖{p,q}) in the 45 cases); I did not make it. And the order of the maximal unshared sets matters there. The referee's finding, by its report (its change 2; its runs, not rerun by me): for the ten primes up to 31, which are not claimed here, it "ran 190,000 random graphs on the 27 pairs U4 leaves, plus all 3,304 graphs with one to three edges or all 27. With my two orders (by size, ties by my rule, and its reverse) one graph was not excluded: edges 11–23, 11–29, 13–17, 13–19, 17–23, 17–29, 17–31, 29–31, margin −3.97·10^(−9). The author's `lb.bound`, with its own tie-breaking, does exclude it (margin 1.2795·10^(−8)), as do 128 of 300 random orders. For this graph Loss − LB ranges over orders up to 1.69·10^(−8)." Its remark: "A run for P = 31 must therefore search orders. All 2^27 − 1 graphs would take roughly two days on one thread at my program's speed." By its section 4, on the ten primes "every graph is excluded for a suitable order" (the graphs of its runs, which are not all graphs).""")

# ---- change 3: Road C's C5
rep("3", "§2.3, last sentence of the paragraph on the shapes other than (S11)",
    r"On Z_2145 itself Road C's C5 (c) gives the same with room 0.0413, but by its head it is refereed by nobody.)",
    r"""On Z_2145 itself Road C's C5 (c) gives the same with room 0.0413; as Road C's file now stands, its head says of C5: "Since then C5 has been refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made." Nothing here leans on C5.)""")

# ---- change 4: the sentence in section 3
rep("4", "§3, U1 and U2 signing by signing, last sentence",
    r"Every decoration with a shared element was strictly below the family's value for its primes; every one without had exactly that value.",
    r"Every decoration with a shared element was strictly below the family's value for its primes (the moduli of these runs all have three primes or more; on a modulus with exactly two primes a shared element costs nothing, U2 (iii)); every one without had exactly that value.")

# ---- change 6
rep("6", "§3, one edge among the ten primes up to 31",
    r"at least 0.9466 of the first term (smallest at 17, 19).",
    r"at least 0.9465 of the first term (smallest at 17, 19: 0.946564 in `lb_pairs.out`).")

# ---- change 2, in section 3 and section 6: the order
rep("2", "§3, the checks of U6, U6′",
    r"`crit.out`: Loss, SQ − K_fam and the pairs left by U4 for eight sets).",
    r"`crit.out`: Loss, SQ − K_fam and the pairs left by U4 for eight sets). Which order of the maximal unshared sets these runs used is counted by `order_count.py` (`order_all32.out`, `order_29_*.out`; run after the referee's report; the counts are with U5 in §1).")
rep("2", "§6, item 3",
    r"the program orders the maximal unshared sets by size and tries the reverse order if the first fails (either order gives a valid bound).",
    r"the program orders the maximal unshared sets by decreasing size, ties by the increasing list of their primes, and tries the order by increasing size (the same ties) if the first fails (every order gives a valid bound; the bounds differ: U5 in §1, and the referee's graph on the ten primes in \"Not proved\").".replace('\\"', '"'))

# ---- the referee's recomputations and tests, in section 3
ref3 = r"""**What the referee's recomputations and tests add, by its report** (`../report-referee-u.md`, its sections 3 and 4; its programs are in `../referee-u/`; I have not rerun them, and every number in this paragraph is copied from its report). By its report, "No number differs except the 0.9466 of change 6", and its tests, "All exact, written from the definitions (values through remainders modulo Φ_d in integers)", had "No failure." What they add to the reach of the tests above:

- *The family's values by other routes.* K_fam({3, 5, 11, 13}) "by listing coincidence classes, by conditioning on shared groups, and by all 2^27 signings on Z_2145"; K_fam({3, …, 23}) and K_fam({3, …, 29}) "by classes, by conditioning, and by the subset-sum formula" (the fractions of `crit.out` and `lb_29_0.out`).
- *U6 and U6′ with a second program and other orders.* All 32 sets: "the same pairs left by U4 (19 sets with none), 1,261 graphs, none failing", the smallest margins equal to those of `lb_all.out`. "All 262,143 graphs on the same 18 pairs, none failing", the smallest margins of the three thirds equal to mine. "My orders differ from the author's in tie-breaking, so two order choices both pass."
- *Exact values behind two margins.* "One element shared 19–23 on eight primes: K_fam − K_other = 2.403999·10^(−12)"; "One element shared 23–29 on nine primes: 2.347905·10^(−15), which sits between U5's 2.347180 and W_non = 2.347941, as it must." (My runs have no exact value of a decoration with a shared element on the nine primes.)
- *The numbers of U8 with its own truncation* ("primes ≤ 257, G ≤ 401, tails below 10^(−76)"): Ω″ beyond 23 and beyond 29, B_23 and B_29 to the digits given here, Ω beyond 23, and ρ_23 = 3.429874·10^(−17). *c\* without Road C's enclosure:* "K_fam({3, …, 61}) = 0.660887260980332245908305934…, with a tail of mine of 3.98·10^(−20). So 9.546975·10^(−15) < B_29 − c\* < 9.547014·10^(−15), below the claimed 9.6·10^(−15)."
- *The numbers of U3* ("0.6252745 for (OO) and the like, 0.6141710 for (M0), 0.5933191 for (S1n). SQ({5, 11, 13}) − K_fam = 2^(−25) exactly.") and *all 6,317 patterns of types for 3, 5, 11, 13* with a program of its own (49 values, the same largest and smallest, the six single-edge values of the table).
- *U1 (a), (c) and U2 signing by signing where my runs do not go.* "26,554 decorations of at most 17 elements (19,186 with a shared element, 7,368 without), in 31 combinations of (primes with singles, modulus) on 23 moduli from Z_15 to Z_1155. The moduli include squares and primes at which D is not single." (In my runs D is single at every prime of its modulus, and every modulus has three primes or more.) "30,651 (decoration, divisor with a square of a single prime) pairs: never a value."; "111,356 (decoration, squarefree divisor) pairs, 39,309 of them with a shared pair inside: existence and value as U1 (c) says at every signing; 52,863,904 (signing, divisor) values, each predicted."; "19,585 decorations single at every prime of the modulus: K_other by all signings equals the formula by types. 15,805 of these have a shared element; 9,163 of those equal the family's value, all on two-prime moduli." (the equality case now in U2 (iii)). "The same on four-prime moduli (Z_1155, Z_5775, Z_1365, Z_2145, Z_6435). 1,141 decorations of at most 18 elements, all with shared elements, 8,806,297 values predicted, all strictly below the family."
- *K_other by all signings on Z_2145 with its own program* ("matching two halves, every candidate checked on the full coefficient vector; self-checked on six known values"): "29 decorations of 27 to 29 elements": the family, 21058579/33554432; "one element shared 11–13: 21058559/33554432, values at exactly the eleven divisors of the text's table"; "one element shared 3–13: 5264385/8388608"; "26 random changes of the family (8 removals, 7 double moves, 5 extras, 4 merges, 1 move, 1 class sum): all below the family; the closest are two 11–13 merges at 20 units of 2^(−25) below."
- *Beyond what is claimed here:* its runs on the ten primes up to 31 (recorded under "Not proved" in §1).

Their limits, in its words (its sections 4 and 5): "A first 40-second trial (2,137 decorations, no failure) went to the screen only."; and "Not counted by signings by me:" "K_other on multiples of 2145 (only U1 (c) on Z_6435 at up to 18 elements);" "any decoration with a prime ≥ 17;" "the 24 lines of the "kinds" table one by one;" "the split of U8 (b) (checked by reading only);" "the texts' bounds for the terms (Theorem A, Lemma C, Corollary Y)." So the split of U8 (b) is tested by my `test_split.py` alone, the 24 lines of the table of kinds by my counts alone, and no decoration with a prime ≥ 17 has been counted by signings by me or by this referee.

"""
insert_before("3 of the coordinator's message", "§3, new last paragraph", "## 4. What is used from the texts, by name and place, and whether I read its proof", ref3, "**What the referee's recomputations and tests add, by its report** …")

# ---- section 4 (consequences of change 1, and what was read after the report)
rep("1 (the list of §4 made to agree)", "§4, base text",
    r"""**Lemma T** and the paragraph "A composite e" of the proof of **Proposition S** (read), in U8 (b), (c);""",
    r"""**Lemma T** and the paragraph "A composite e" of the proof of **Proposition S** (read), in U8 (b), (c), and through that paragraph its **Lemma X** and **Corollary Y** (statements and proofs read once, not refereed by me);""")
rep("1 (the list of §4 made to agree)", "§4, Road A",
    r"Its Lemma 1 is U1 (a), proved here again from Lemma S.",
    r"Its Lemma 1 is U1 (a), proved here again from Lemma S; in U8 (b) it is used for D\* as well.")
rep("4 of the coordinator's message", "§4, last item",
    r"Nothing from Road B. Nothing from the other two instances of this round (their folders were not opened).",
    r"Nothing from Road B. Nothing from the other two instances of this round (their folders were not opened before the referee's report; after it, and for §5 only, I read the statements of role S's text, its lines 1 to 40 as they now stand, and of role T's text its head and its items (6) and (11); no proofs, and nothing here is built on them).")

# ---- section 5: the comparison
rep("4 of the coordinator's message", "§5, last sentence of the first paragraph",
    r"U2 (i)–(iv), U3, U4, U5 (the supermodular loss), U6, U6′, U7, U8 with its numbers, the programs.",
    r"U2 (i)–(iv), U3, U4, U5 (the supermodular loss), U6, U6′, U7, U8 with its numbers, the programs. (That sentence was written before the comparison in the next paragraph: U1 (b), (c), U2 (ii), (iii) and the bound of U8 (b) are also in role S's text, and a statement like U3 for shape (S11) is in role T's.)")
cmp5 = r"""**After the referee's report: its comparison with role S's text** (`../s/result.md`). The two texts, and role T's, were written at the same time from the same common brief, which names the road (i)–(iv) and Road A's remark; by the coordinator's word neither of the other two instances saw this text, and I opened neither of their folders before the referee's report. What follows is the referee's comparison of statements (section 6 of its report; by its account it "read only the statements of the other text (its lines 1–40), no proofs"), not mine.

- "Structure: the two agree exactly where they overlap." In its words: "Its Theorem 1 (c) at level 0 is U1 (c): "pairwise compatible" (no element is a single of both) is "unshared"; same existence condition, same value v_1 + Σ e_p·p, same parity rule."; "Its Theorem 1 (b) for one prime at level 0 is the same equation as U1 (b); I checked the algebra."; "Its Theorem 1 is stated more widely: single structures at any level j_p, several primes at once with a cofactor. U reaches levels by division."; "Its Corollary 2 (a), (b) are U2 (iii), (ii), with the same bound (the sum over odd sets of pairwise compatible primes is W_ind(G))."
- ""Sharing never helps": different inequalities. U5 is the supermodular loss over maximal unshared sets; its Proposition 5 sets one prime against its neighbours. For a single edge both give K_fam(𝒱∖p) + K_fam(𝒱∖q) − K_fam(𝒱∖{p, q}). Its Conjecture N (every system on a set containing 3) is U8 (e)'s first hypothesis extended from the segments {3, …, P} to all sets. If U4, U5 and the graph checks are right, Conjecture N is proved for U's 34 sets."
- "Numbers: close but not identical at the cut 23." In its words: "Its Theorem 6 bound is SQ − G(S_7) = 0.6608872609803806168…, with G(S_7) = 350156715564427853/2^83. That fraction equals SQ({5, …, 23}) − K_fam({3, …, 23}) with my K_fam, exactly."; "U's B_23 is larger by exactly ρ_23 = 3.429874·10^(−17). The other text drops the patterns with a prime above 23 at rank ≥ 2 (through Road A's Theorem B); U keeps them."; "Both give 4.84·10^(−14) for K_odd − c\* (4.8371 against 4.8405)."; "U goes on to the cut at 29 (9.6·10^(−15)); the other text does not."; "Its 19/2^29 for {5, 7, 11, 13} agrees with U's `crit.out`."
- "A difference you should have refereed. Its Theorem 7 states "Conjecture N implies K_odd = c\*" with no further hypothesis. U8 (e) needs in addition B_P − c\* < f_(P′)/4 for every P, which U says it did not prove. I did not read how the other text avoids that estimate."
- "Different inputs. The other text uses Road B's Corollary Y⁺ and a case list; U uses nothing of Road B, and uses Road A's Corollary E plus the graph checks."

What I add, from the statements of role S's text as they now stand (its lines 1 to 40, read after the report; no proofs): its head now says that Corollary Y⁺ "is no longer used by Theorem 6 or Theorem 7"; its Theorem 7 goes on "More precisely, for every D of shape (S11) and every odd P ≥ 5, Conjecture N gives K_other(D) ≤ c\* + 0.008·(4/3)·2^(−P)", which is an estimate of the kind that U8 (e) leaves unproved (I have not read its proof). So, of what §5 calls mine: U1 (b), (c) and U2 (ii), (iii) are role S's as well, there in a wider form; the bound of U8 (b) is role S's Theorem 6 as well, there sharper by ρ_23 and by another case analysis; U5, U6, U6′ (the graph checks), U7 and U8 (c) have, by the referee's comparison, no counterpart there; and the reduction U8 (e) asks less of the decorations made of singles than role S's Theorem 7 (only the sets {3, …, P}) and more otherwise (the estimate B_P − c\* < f_(P′)/4, which role S's Theorem 7 as stated does not need).

Role T's text (`../t/result.md`), which the referee of this text did not open: by its statements as they now stand (its head and its items (6) and (11), read by me after the report; no proofs), it has, in shape (S11), the values at the single primes for "aligned" sets (the sets of singles pairwise disjoint) with the family's formula, and for the moduli whose primes are among 3, 5, 11, 13 that every decoration of shape (S11) has at most the family's value, a decoration with a shared single being "below it by at least 2^(−21) − 2^(−25)"; of the other shapes on a multiple of 2145 that is not squarefree it says that they "are NOT excluded by anything I know" (here they are treated in 2.3, by the base text's proofs with the sums over the primes of the modulus). By the coordinator's word, the referees report that all three texts state the same structure at the single primes. I have not compared role T's statements with mine line by line.

"""
insert_before("4 of the coordinator's message", "§5, new passage at its end", "## 6. What I am least sure of, in the order in which a referee should attack", cmp5, "**After the referee's report: its comparison with role S's text** … and the paragraph on role T's text")

# ---- section 7 and 8: runs and files of this round
rep("records", "§7, last item",
    r"within the fifteen minutes. Nothing is left running.",
    (r"within the fifteen minutes. After the referee's report: `order_count.py` three times at once for the nine primes (SECS each) and once for the 32 sets, `two_primes.py`, and the two scripts that make and check this text; nothing else was run. Nothing is left running.").replace("SECS", secs_runs))
rep("records", "§8",
    r"`table_kinds.md`, `table_second.md` (made from the outputs); `result.md` (this text).",
    r"`table_kinds.md`, `table_second.md` (made from the outputs); `result.md` (this text). After the referee's report: `result.as-returned.md` (the text as returned, the coordinator's copy, untouched); `order_count.py`, `order_all32.out`, `order_29_0.out`, `order_29_1.out`, `order_29_2.out`; `two_primes.py`, `two_primes.out`; `edit_after_referee.py` (it makes this text from the text as returned); `check_quotes.py` (it looks up in their sources the passages given here as the words of the referee's report, of roles S and T and of Road C).")

# ---- the last section
out = ["", "## 9. Changes after the referee's report", "",
       "The referee's report is `../report-referee-u.md`; its seven required changes are numbered as there. Each item gives the place, the old wording and the new wording; where words are in the referee's report they are taken from it. No statement, constant or step of proof is changed beyond these; inside change 2 there is one addition of my own (item 11: why c\\* ≤ B_P), marked there. New passages, as the coordinator asked: the paragraph \"Refereed\" at the head; at the end of §3 the passage on the referee's recomputations and tests; at the end of §5 the passage on its comparison with role S's text and on role T's text; and this section. The referee has not yet read any of it. Made between 19:02 and %s UTC on 28 November 2026 (by the machine's clock) with `edit_after_referee.py`." % now, ""]
order = ["1", "1 (the same rounding at its other place)", "1 (the list of §4 made to agree)", "2", "3", "4", "5", "6", "7", "status", "3 of the coordinator's message", "4 of the coordinator's message", "records"]
head = {"status": "The status (the coordinator's point 2)", "3 of the coordinator's message": "The coordinator's point 3", "4 of the coordinator's message": "The coordinator's point 4", "records": "Records of this round"}
n = 0
for key in order:
    items = [x for x in log if x[0] == key]
    assert items, key
    for ref, place, old, new, note in items:
        n += 1
        label = head.get(ref, "Referee's change " + ref)
        if old is None:
            out.append("%d. **%s; %s.** New (nothing replaced): %s" % (n, label, place, new))
        else:
            out.append("%d. **%s; %s.** Old: “%s” New: “%s”%s" % (n, label, place, old, new, (" (" + note + ")") if note else ""))
assert n == len(log)
s = s.rstrip("\n") + "\n" + "\n".join(out) + "\n"
open('result.md', 'w').write(s)
print("replacements and insertions:", len(log), "; characters before", len(src), "after", len(s), "; written at", now)
