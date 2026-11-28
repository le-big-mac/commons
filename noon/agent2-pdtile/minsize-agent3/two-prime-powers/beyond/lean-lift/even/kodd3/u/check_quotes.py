# check_quotes.py -- every passage given as the referee's (or another text's) words is looked up in its source, bold marks removed.
import re
rep = open('../report-referee-u.md').read().replace("**", "")
rep1 = re.sub(r"\s*\n\s*(- )?", " ", rep)          # bullets joined
srcS = open('../s/result.md').read(); srcT = open('../t/result.md').read(); srcC = open('../../kodd2/c/result.md').read()
frags = [
 ("report", "I found no gap, no wrong step and no decoration that breaks a claimed bound. Every decisive number recomputes with programs of my own; one rounding is off. The required changes are wording and credits; none changes a statement or a constant."),
 ("report", "Proofs of the quoted texts. Not re-refereed. I read the statements used and the places of use: base text §1, §4, §5, §6, §7; Road A §1, §2 and the remark in §6; night text §1; Road C's head and C1 (d)."),
 ("report", "Read whole: `lb.py`, `lb_all.py`, `ushare.py`, `omega_cut.py`, `omega29.py`."),
 ("report", "Read in part: `enum_share.py`, `test_split.py`."),
 ("report", "Not read: `ulib.py`, `test_share.py`, `second2145.py`, `kinds2145.py`, `more.py`, `test_u5.py`, `lb_pairs.py`, `omega29b.py`, `fam2145.py`."),
 ("report", "None rerun, except `lb.bound` imported read-only for the one graph."),
 ("report", "Not counted by signings by me:"),
 ("report", "K_other on multiples of 2145 (only U1 (c) on Z_6435 at up to 18 elements);"),
 ("report", "any decoration with a prime ≥ 17;"),
 ("report", "the 24 lines of the \"kinds\" table one by one;"),
 ("report", "the split of U8 (b) (checked by reading only);"),
 ("report", "the texts' bounds for the terms (Theorem A, Lemma C, Corollary Y)."),
 ("report", "ran 190,000 random graphs on the 27 pairs U4 leaves, plus all 3,304 graphs with one to three edges or all 27. With my two orders (by size, ties by my rule, and its reverse) one graph was not excluded: edges 11–23, 11–29, 13–17, 13–19, 17–23, 17–29, 17–31, 29–31, margin −3.97·10^(−9). The author's `lb.bound`, with its own tie-breaking, does exclude it (margin 1.2795·10^(−8)), as do 128 of 300 random orders. For this graph Loss − LB ranges over orders up to 1.69·10^(−8)."),
 ("report", "A run for P = 31 must therefore search orders. All 2^27 − 1 graphs would take roughly two days on one thread at my program's speed."),
 ("report", "every graph is excluded for a suitable order"),
 ("report", "a decoration with K_other ≥ c\\* is, after division, single at every prime ≤ P"),
 ("report", "for P = 3 and 5 it is U2 (ii) directly, not U6"),
 ("report", "for some order of the maximal unshared sets"),
 ("report", "with a shared element K_other = K_fam can hold; it does whenever W_non(G) = 0, as for two primes"),
 ("report", "v ≠ v_1(D\\*) because v_1(D\\*) is the value of D at 3, which divides L_0"),
 ("report", "No number differs except the 0.9466 of change 6"),
 ("report", "All exact, written from the definitions (values through remainders modulo Φ_d in integers)"),
 ("report", "by listing coincidence classes, by conditioning on shared groups, and by all 2^27 signings on Z_2145"),
 ("report", "by classes, by conditioning, and by the subset-sum formula"),
 ("report", "the same pairs left by U4 (19 sets with none), 1,261 graphs, none failing"),
 ("report", "All 262,143 graphs on the same 18 pairs, none failing"),
 ("report", "My orders differ from the author's in tie-breaking, so two order choices both pass."),
 ("report", "One element shared 19–23 on eight primes: K_fam − K_other = 2.403999·10^(−12)"),
 ("report", "One element shared 23–29 on nine primes: 2.347905·10^(−15), which sits between U5's 2.347180 and W_non = 2.347941, as it must."),
 ("report", "primes ≤ 257, G ≤ 401, tails below 10^(−76)"),
 ("report", "K_fam({3, …, 61}) = 0.660887260980332245908305934…, with a tail of mine of 3.98·10^(−20). So 9.546975·10^(−15) < B_29 − c\\* < 9.547014·10^(−15), below the claimed 9.6·10^(−15)."),
 ("report", "0.6252745 for (OO) and the like, 0.6141710 for (M0), 0.5933191 for (S1n). SQ({5, 11, 13}) − K_fam = 2^(−25) exactly."),
 ("report", "26,554 decorations of at most 17 elements (19,186 with a shared element, 7,368 without), in 31 combinations of (primes with singles, modulus) on 23 moduli from Z_15 to Z_1155. The moduli include squares and primes at which D is not single."),
 ("report", "30,651 (decoration, divisor with a square of a single prime) pairs: never a value."),
 ("report", "111,356 (decoration, squarefree divisor) pairs, 39,309 of them with a shared pair inside: existence and value as U1 (c) says at every signing; 52,863,904 (signing, divisor) values, each predicted."),
 ("report", "19,585 decorations single at every prime of the modulus: K_other by all signings equals the formula by types. 15,805 of these have a shared element; 9,163 of those equal the family's value, all on two-prime moduli."),
 ("report", "The same on four-prime moduli (Z_1155, Z_5775, Z_1365, Z_2145, Z_6435). 1,141 decorations of at most 18 elements, all with shared elements, 8,806,297 values predicted, all strictly below the family."),
 ("report", "matching two halves, every candidate checked on the full coefficient vector; self-checked on six known values"),
 ("report", "29 decorations of 27 to 29 elements"),
 ("report", "one element shared 11–13: 21058559/33554432, values at exactly the eleven divisors of the text's table"),
 ("report", "one element shared 3–13: 5264385/8388608"),
 ("report", "26 random changes of the family (8 removals, 7 double moves, 5 extras, 4 merges, 1 move, 1 class sum): all below the family; the closest are two 11–13 merges at 20 units of 2^(−25) below."),
 ("report", "A first 40-second trial (2,137 decorations, no failure) went to the screen only."),
 ("report", "read only the statements of the other text (its lines 1–40), no proofs"),
 ("report", "Structure: the two agree exactly where they overlap."),
 ("report", "Its Theorem 1 (c) at level 0 is U1 (c): \"pairwise compatible\" (no element is a single of both) is \"unshared\"; same existence condition, same value v_1 + Σ e_p·p, same parity rule."),
 ("report", "Its Theorem 1 (b) for one prime at level 0 is the same equation as U1 (b); I checked the algebra."),
 ("report", "Its Theorem 1 is stated more widely: single structures at any level j_p, several primes at once with a cofactor. U reaches levels by division."),
 ("report", "Its Corollary 2 (a), (b) are U2 (iii), (ii), with the same bound (the sum over odd sets of pairwise compatible primes is W_ind(G))."),
 ("report", "\"Sharing never helps\": different inequalities. U5 is the supermodular loss over maximal unshared sets; its Proposition 5 sets one prime against its neighbours. For a single edge both give K_fam(𝒱∖p) + K_fam(𝒱∖q) − K_fam(𝒱∖{p, q}). Its Conjecture N (every system on a set containing 3) is U8 (e)'s first hypothesis extended from the segments {3, …, P} to all sets. If U4, U5 and the graph checks are right, Conjecture N is proved for U's 34 sets."),
 ("report", "Numbers: close but not identical at the cut 23."),
 ("report", "Its Theorem 6 bound is SQ − G(S_7) = 0.6608872609803806168…, with G(S_7) = 350156715564427853/2^83. That fraction equals SQ({5, …, 23}) − K_fam({3, …, 23}) with my K_fam, exactly."),
 ("report", "U's B_23 is larger by exactly ρ_23 = 3.429874·10^(−17). The other text drops the patterns with a prime above 23 at rank ≥ 2 (through Road A's Theorem B); U keeps them."),
 ("report", "Both give 4.84·10^(−14) for K_odd − c\\* (4.8371 against 4.8405)."),
 ("report", "U goes on to the cut at 29 (9.6·10^(−15)); the other text does not."),
 ("report", "Its 19/2^29 for {5, 7, 11, 13} agrees with U's `crit.out`."),
 ("report", "A difference you should have refereed. Its Theorem 7 states \"Conjecture N implies K_odd = c\\*\" with no further hypothesis. U8 (e) needs in addition B_P − c\\* < f_(P′)/4 for every P, which U says it did not prove. I did not read how the other text avoids that estimate."),
 ("report", "Different inputs. The other text uses Road B's Corollary Y⁺ and a case list; U uses nothing of Road B, and uses Road A's Corollary E plus the graph checks."),
 ("S", "is no longer used by Theorem 6 or Theorem 7"),
 ("S", "More precisely, for every D of shape (S11) and every odd P ≥ 5, Conjecture N gives K_other(D) ≤ c\\* + 0.008·(4/3)·2^(−P)"),
 ("T", "below it by at least 2^(−21) − 2^(−25)"),
 ("T", "are NOT excluded by anything I know"),
 ("C", "Since then C5 has been refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made."),
]
res = open('result.md').read()
bad = 0
for where, f in frags:
    src = {"report": rep1, "S": srcS, "T": srcT, "C": srcC}[where]
    in_src = f in src or f.replace("\\*", "*") in src
    in_res = f in res
    if not (in_src and in_res):
        bad += 1; print("NOT FOUND (source: %s, in source %s, in my text %s): %s" % (where, in_src, in_res, f[:110]))
print("passages checked:", len(frags), "; not found:", bad)
