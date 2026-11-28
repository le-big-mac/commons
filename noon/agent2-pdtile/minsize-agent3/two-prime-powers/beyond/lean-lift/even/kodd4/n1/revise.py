"""revise.py -- the changes after the referee's report, applied to a copy of the text as returned (result.as-returned.md);
writes result.md.  Every old wording must occur exactly once.  Section 9 is generated from the same list."""
import time, hashlib
src = open('result.as-returned.md').read()
assert hashlib.sha256(src.encode()).hexdigest() == open('result.as-returned.sha256').read().split()[0]
now = time.strftime("%H:%M", time.gmtime())
s = src
changes = []   # (label, place, old, new)

HEAD = ("**Status after the referee (added " + now + " UTC, 28 November 2026).** Refereed by one fresh instance on 28 November 2026, briefed to assume that the text is wrong (its report: `../report-referee-n1.md`; its programs: `../referee-n1/`). Its verdict, in its words: \"I found no gap in the proofs of Theorem 1, Corollary 2 or Lemmas 1 to 5, and no system above the family or above either claimed bound. One statement fails as worded: Observation 3 (b), which the theorem does not use. The other changes are wording.\" "
"What it did not read or check (its section 5, in its words, shortened). Author's programs: \"I read `const.py` and `order4.py` whole. I did not read `chk.py`, `lex.py`, `sysn.py`, `sysall.py`, `big.py`, `order_bad.py`, `ex313.py`, `patch*.py` or `part*.md`; I only compared their outputs with the tables. I reran none of them.\" Not opened: \"`kodd4/n2/`, `kodd3/t/`, the referees' folders, any `expect*` or `score*` file, `brief-kodd4-n2.md`, `report-n1.md`.\" Of `kodd3/u`: \"head, U2, U5 with its proof, and a grep of its changes\"; of `kodd3/s`: \"head, the definition of systems, Conjecture N, the statement of Theorem 7, and 2.5.\" The credit \"mine\" for the lex order and Lemmas 2 and 3: \"checked only by a grep of u and s for the words; `kodd3/t` cannot be checked by me. Nothing was searched in print.\" Reach of its tests: \"no system on more than seven primes; Lemma 3 by signings up to eight vertices; Lemma 5's sums in floating point and on finite ranges. For all primes the estimate stands on my reading of the hand proof.\" And: \"Not checked: the text's clock times, run lengths and its §8.\" "
"**Its seven required changes are made in this version** and listed, each with its place, the old wording and the new wording, in the new last section 9 (\"Changes after the referee's report\"), together with the additions that the coordinator asked for; **the referee has not yet read them** (at the time above). No statement of Theorem 1, Corollary 2 or Lemmas 1 to 5, no constant and no proof step was changed beyond what the report requires (section 9 says exactly what was touched there: changes 5 and 6). The text as returned is kept, untouched, as `result.as-returned.md`.")
a = "\n\n**Status.** Found, proved, tested and written by one instance;"
assert s.count(a) == 1; s = s.replace(a, "\n\n" + HEAD + a)

def ch(label, place, old, new):
    global s
    assert s.count(old) == 1, (label, s.count(old), old[:70])
    s = s.replace(old, new); changes.append((label, place, old, new))

ch("Head (the coordinator's request, with the status paragraph above)", "the paragraph \"Status\", its second sentence",
   "**Refereed by nobody, read by no person, nothing in Lean, nothing searched in print (no network).**",
   "**When it was returned (18:53 UTC) it was refereed by nobody; since then it has had one referee (the paragraph above). Read by no person, nothing in Lean, nothing searched in print (no network).**")

ch("Referee's change 1, first place", "§1, Observation 3 (b) and the sentence after it",
   "(b) For two disjoint edges, EVERY one of the 24 orders of the four maximal independent sets misses coinciding pairs whose union contains no edge (`order4.out`). So the brief's thought (a), \"everything that the right side counts contains an edge pq together with at least two further primes of a relation\", is not true of Loss − LB for any order; what is true with the lex order is Lemma 2: a missed pair",
   "(b) For two disjoint edges, every one of the 24 orders leaves pairs of independent sets T, T′ with independent union uncompared (`order4.out`). They are missed coincidences when a relation joins them. On some sets of primes every order then misses coinciding pairs without an edge (for instance {3, 5, 7, 11, 13, 17, 19} with the edges 11–17, 13–19); on the set of (a), 16 of the 24 orders miss none. So the brief's thought (a) is not true of Loss − LB in general, whatever the order. "
   "(The wording of (b) up to here is the referee's. Its two claims, what it found and what I found with a program of my own, `obs3chk.py`, which for each of the 24 orders counts the pairs of odd independent sets T, T′ with independent union and a relation on T △ T′ that the order leaves uncompared, and computes Loss − LB exactly. On the set of (a), {3, 5, 11, 13, 23, 29} with the edges 11–23 and 13–29: the referee found that 16 of the 24 orders, the lex order among them, miss no coinciding pair without an edge, that those 16 give Loss − LB = 0.000026·W_non and the other 8 give 25.479·W_non; I found the same (`obs3chk_6.out`): 16 orders leave no such pair uncompared, the lex order among them, and all 16 have Loss − LB = 17826561/1180591620717411303424 = 0.000026·W_non; the other 8 leave some, and all 8 have 17592203870977/1180591620717411303424 = 25.479018·W_non. On {3, 5, 7, 11, 13, 17, 19} with the edges 11–17 and 13–19: the referee found that all 24 orders miss such pairs, that lex gives 0.000177·W_non and that the largest is 0.401957·W_non; I found the same (`obs3chk_7.out`): all 24 orders leave such pairs uncompared (the lex order eight of them), and Loss − LB takes six values, four orders each: 0.000177 (the smallest; the lex order has it), 0.001649, 0.005834, 0.007403, 0.401858 and 0.401957 (the largest) times W_non.) "
   "The brief's thought (a) reads: \"everything that the right side counts contains an edge pq together with at least two further primes of a relation\". What is true with the lex order is Lemma 2: a missed pair")

ch("Referee's change 1, second place", "§5, the bullet \"The brief's\"",
   "is not correct for Loss − LB (Observation 3); the plan itself works once the order is chosen.",
   "is not correct for Loss − LB in general (Observation 3); the plan itself works once the order is chosen.")

ch("Referee's change 1, a sentence that leaned on the old (b) (not named by the referee)", "§7, the fourth bullet",
   "does not exist for two disjoint edges (Observation 3 (b)); and a careless order ruins the bound (Observation 3 (a)).",
   "does not exist in general (Observation 3 (b): for two disjoint edges every order leaves pairs of independent sets with independent union uncompared, and on {3, 5, 7, 11, 13, 17, 19} with the edges 11–17, 13–19 every order misses coinciding pairs without an edge; on the set of Observation 3 (a), 16 of the 24 orders miss none); and a careless order ruins the bound (Observation 3 (a)).")

ch("Referee's change 1, the test line (not named by the referee)", "§3, the paragraph \"Observation 3\"",
   "**Observation 3** (`order_bad.py`, `order_bad.out`; `order4.py`, `order4.out`): the numbers given there, exact.",
   "**Observation 3** (`order_bad.py`, `order_bad.out`; `order4.py`, `order4.out`): the numbers given there, exact. `order4.py` has four bare vertices and no primes (the referee's remark): it shows pairs of independent sets left uncompared, not coincidences. After the referee's report: `obs3chk.py` (`obs3chk_6.out`, `obs3chk_7.out`), all 24 orders on the two sets named in (b), exact fractions; its numbers are in (b).")

ch("Referee's change 2", "§1, \"Not proved / limits\" (1)",
   "and the true K_fam − N is larger still than W_non − X (for one element shared between 11 and 13 on {3, 5, 11, 13} it equals W_non exactly).",
   "and the true K_fam − N can be larger than W_non − X (for one element shared between 11 and 13 on {3, 5, 11, 13} it equals W_non), but is often equal: the first inequality of Theorem 1 is an equality in 6,238 of the 6,316 systems on {3, 5, 11, 13} (in the other 78 the left side is larger), in all 39 on {3, 5, 7}, and in 19,346 of the 19,468 on {3, 7, 13, 17} (these are the referee's counts; my recount with `eqcount.py`, every system on each set, finds the same three, and equality also in all 2 on {3, 5}, all 39 on {3, 5, 11} and all 174 on {5, 7, 11}: `eqcount.out`, `eqcount_3_7_13_17.out`). Example (the referee's): one element shared between 3 and 13 on {3, 5, 11, 13} gives 1039/2^25 on both sides.")

ch("Referee's change 3", "§4, first sentence",
   "Both texts are unrefereed (by the brief and by their own heads).",
   "Both texts were unrefereed when I read them (by the brief and by their own heads then). Two things that I may now record, without building on them. (1) By the coordinator's message of 28 November, the texts `kodd3/s/result.md` and `kodd3/u/result.md` have since been refereed (first and second looks); I looked only at their heads, which now each say \"Refereed by one fresh instance\". (2) By this text's referee's answer to the coordinator's question E (its report, section 6) and, by the same message of the coordinator, by the second look of the referee of `kodd3/s` (which I did not read): Corollary 2 here is, as stated, the hypothesis that Theorem 7 of `kodd3/s/result.md` uses; neither refereed the other half (this text's referee: \"I did not referee Theorem 7.\").")

ch("Referee's change 4", "§3, \"Lemma 5\" (i)",
   "F_5 < 0.1587300394, Q_5 < 0.0166056166,",
   "F_5 < 0.1587300395, Q_5 < 0.0166056167,")

ch("Referee's change 5, in (β) (the referee's words)", "2.5 (β), k = 1",
   "k = 1: M = Y_0 ∪ {o}, and o is one of the four numbers |±p ± q ± s|, which are different; so Σ f(o) ≤ F_5.",
   "k = 1: M = Y_0 ∪ {o}, and o is one of the four numbers |±p ± q ± s|, which are different (the eight sums ±p ± q ± s are pairwise different, so z(Y_0 ∪ {o}) = 1); so Σ f(o) ≤ F_5.")

ch("Referee's change 5, in (γ) (its words with the letters of (γ))", "2.5 (γ), k = 1",
   "k = 1: s ∈ M and o is one of the four different numbers |±y ± y′ ± s|: Σ f(o) ≤ F_5;",
   "k = 1: s ∈ M and o is one of the four different numbers |±y ± y′ ± s| (the eight sums ±y ± y′ ± s are pairwise different, so z({y, y′, s, o}) = 1): Σ f(o) ≤ F_5;")

ch("Referee's change 6, first place", "§1, Lemma 5 (the summary)",
   "X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) < 0.535023·W_3(G), with Π_5 = ∏_(p≥5)(1 + f_p)",
   "X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) ≤ 0.535023·W_3(G) (with \"<\" when W_3(G) > 0), with Π_5 = ∏_(p≥5)(1 + f_p)")

ch("Referee's change 6, second place", "2.5, the last line",
   "Together X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) < 0.535023·W_3(G). ∎",
   "Together X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) ≤ 0.535023·W_3(G), with \"<\" when W_3(G) > 0 (when W_3(G) = 0, that is with no edge or with two primes, both sides are 0; in the same way the \"<\" at the ends of (β) and (γ) are \"≤\" when W_3(G) = 0). ∎")

ch("Referee's change 7", "§5, the bullet \"Role S's\"",
   "- **Role S's**: systems, N, Conjecture N as a statement; the formula for the law used by the evaluators.",
   "- **Role S's**: systems, N, Conjecture N as a statement for 𝒱 containing 3 (in `kodd3/s` Conjecture N is stated only for 𝒱 containing 3; the form for every 𝒱 is the brief's); the formula for the law used by the evaluators.")

ch("The referee's optional remark", "§3, \"Lemma 5\" (ii)",
   "The same two maxima on the primes up to 31.",
   "The same two maxima on the primes up to 31. By the referee's report (not recomputed by me): in the larger class that the proof actually bounds (M ∖ Y_0 anywhere in the primes ≥ 5) the largest inner sum is 0.13281523, at {17, 29, 41}.")

ch("A pointer to the referee's test (the coordinator's request (3))", "§3, \"Not tested / limits of the tests\"",
   "Lemma 1 (c) was tested only through N ≤ W_ind − LB (the 83,791 systems), not term by term.",
   "Lemma 1 (c) was tested by me only through N ≤ W_ind − LB (the 83,791 systems), not term by term (by the referee's report it has since been tested term by term: the next paragraph).")

REF = ("**What the referee's tests add to the reach of mine (by its report, its section 4, in short; I did not rerun its programs, which are in `../referee-n1/`).** By its report, no failure in any run. "
"*Another evaluator.* N by a pass over classes of elements (each class all +, all −, or mixed), not by my formula, checked against the definition over every signing of the elements on 249 small systems. "
"*Exact N on 346,125 systems with a shared element* (26,038 by complete enumerations, among them every one of the 19,468 systems on {3, 7, 13, 17}; 320,087 random), on 17 sets of primes, among them {11, 13, 17, 19, 23}, {29, 31, 37, 41, 43}, four sets of six primes (17,613 systems) and {3, 5, 7, 11, 13, 17, 19} (418 systems on seven primes); by kind: 314,985 with an element in three or more primes, 104,162 with some A_p inside another A_q, 113,960 with an edge at 3. Checked for each system: Lemma 1 for the lex order, the reversed lex order and one random order; K_fam − N ≥ W_non − X(G); X ≤ 0.5351·W_3; K_fam − N ≥ 0.4649·W_non; N ≤ K_fam, with equality iff W_non = 0; the edge form of Corollary 2. Smallest (K_fam − N)/W_non: 0.999038 (3–13 shared on {3, 5, 11, 13}). "
"*Lemma 1 (c) term by term* (which my tests did not do): 2,114 sparse systems on four sets of five to seven primes, 13,414 terms (system, order, j), 3,090 of them positive: E_𝒮[λ_j] = E_fam[λ_j] in all. "
"*Lemma 2:* every graph on 2 to 6 vertices and random graphs on 7 to 11: 166,584 graphs, 5,602,811 cases (T, T′). "
"*Lemma 3 signing by signing*, also with weights that are not primes (the lemma uses no arithmetic, and such weights coincide far more often): prime weights, 7,079 graphs and 4,562,104 pairs (graph, signing) with a coincidence; other weights, 6,471 graphs and 5,504,786 such pairs; Lemma 4's formula equals the listed expectation on every prime graph. *Lemma 3's proof step by step:* 2,940 random graphs on four weight sets; the identity holds, the assigned pairs are pairwise different, all 17,275,458 assigned pairs are bad, and the 58,552 pairs from the D_j with independent union are all of kind (B2). "
"*Lemma 5:* the inner sums on the odd primes to 199 (floating point; 42,570 cases of each kind): largest 0.12917647 against B′ and 0.12891690 against B in the text's class, 0.13281523 and 0.12894097 in the larger class; the count (α) for each k = 1, …, 7 separately on the primes to 67, all below the text's bound for that k; X(G) against W_3(G) in exact integers on 19,484 graphs on the 12 odd primes to 41 and 1,799 on the 14 to 47: largest 0.053824. *The constants* again in exact fractions (primes to 199, the exponential series to 30 terms with remainder): c = 0.535022558304; and by hand, with rounder bounds, c < 0.5393 < 1. "
"*Its limits, in its words:* \"no system on more than seven primes; Lemma 3 by signings up to eight vertices; Lemma 5's sums in floating point and on finite ranges. For all primes the estimate stands on my reading of the hand proof.\"")
a = "\n\n## 4. What is used from the texts, by name and place, and whether I read its proof"
assert s.count(a) == 1; s = s.replace(a, "\n\n" + REF + a)

ch("The machine (the runs of the revision)", "§8, first paragraph",
   "Nothing of mine is left running.\nFiles, all in",
   "Nothing of mine is left running. The programs of the revision after the referee's report (`obs3chk.py` twice, `eqcount.py` on six sets, `c4.py`, `quotechk.py`, `fixrev.py`, `fixrev2.py`, `revise.py`) also ran through the wrapper, at most three at a time, each under two minutes.\nFiles, all in")

ch("The list of files", "§8, last sentence",
   "`part1.md`, `part2.md`, `part3.md` (the pieces of this text); `result.md` (this text).",
   "`part1.md`, `part2.md`, `part3.md` (the pieces of the text as returned); `result.as-returned.md` (the text as returned, the coordinator's copy, untouched); after the referee's report: `obs3chk.py` (`obs3chk_6.out`, `obs3chk_7.out`), `eqcount.py` (`eqcount.out`, `eqcount_3_7_13_17.out`), `c4.py` (`c4.out`), `quotechk.py` (my quotations of the referee against its report), `revise.py` (it makes this text from the text as returned and writes section 9 from the same list), `fixrev.py`, `fixrev2.py` (corrections of wording in `revise.py`); `result.md` (this text).")

sec = ["", "## 9. Changes after the referee's report", "",
       "Made on 28 November 2026 at " + now + " UTC by `revise.py`, from the text as returned (`result.as-returned.md`). The entries below are numbered 1 to 17 in the order of the list; the referee's seven required changes are entries 2 to 13 and carry its own numbers in their labels (\"Referee's change 1\" to \"Referee's change 7\"). Each entry: the place, the old wording, the new wording, each whole. **The referee has not read these changes.** Checks of mine before writing them: for change 1, `obs3chk.py` (both of the referee's claims found again: the numbers are in Observation 3 (b)); for change 2, `eqcount.py` (the referee's three equality counts found again); for change 4, `c4.py` (in exact fractions 0.1587300394 < F_5 < 0.1587300395 and 0.0166056166 < Q_5 < 0.0166056167); for change 7, the statement of Conjecture N in `kodd3/s/result.md` (\"with 3 ∈ 𝒱\") read again. "
       "In Theorem 1, Corollary 2 and Lemmas 1 to 5 nothing was changed except: the parenthesis of change 5 in 2.5 (β) and (γ), and the \"<\" made \"≤\" of change 6 in Lemma 5's summary and in the last line of 2.5 (with one clause saying that the two \"<\" at the ends of (β) and (γ) are likewise \"≤\" when W_3(G) = 0; those two lines themselves are untouched). No constant was changed; in §3 two ten-digit decimals were corrected (change 4).", "",
       "**Additions without an old wording.** (i) At the head: the paragraph \"Status after the referee\". (ii) In §3, before §4: the paragraph \"What the referee's tests add to the reach of mine\". (iii) Inside the new wording of entry 7: the two sentences of §4 that the coordinator allowed me to record. (iv) This section.", ""]
for i, (label, place, old, new) in enumerate(changes, 1):
    sec += ["**%d. %s.** Place: %s." % (i, label, place), "", "Old wording:", "", "> " + old.replace("\n", "\n> "), "", "New wording:", "", "> " + new.replace("\n", "\n> "), ""]
s = s.rstrip("\n") + "\n" + "\n".join(sec)
open('result.md', 'w').write(s)
print("changes with an old wording:", len(changes), "; time", now, "; characters", len(s))
