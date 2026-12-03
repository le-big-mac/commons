"""Cuts the quotations out of the texts (line breaks taken out), holds what Theorem L takes
against the final texts, and makes the word searches. Writes quotes_e.json and prints result lines."""
import json, re, hashlib

EV = "/home/agent3/lean/lift-check/even/"
P = dict(
    R=EV + "below/r/result.final.md", T200=EV + "below/t200/result.final.md",
    N=EV + "below/n1/result.final.md", L1=EV + "below/l1/result.final.md",
    T24=EV + "round24e/t24/result.final.md", T26=EV + "below/t26/result.final.md",
    R3=EV + "root/three/result.md", L2a=EV + "below/l2a/result.final.md", L2ar=EV + "below/l2a/result.as-returned.md",
    L2b=EV + "below/l2b/result.final.md", L2br=EV + "below/l2b/result.as-returned.md",
    T200r=EV + "below/t200/result.as-returned.md", Nr=EV + "below/n1/result.as-returned.md",
    L1r=EV + "below/l1/result.as-returned.md", SA=EV + "below/sa/result.final.md", BR=EV + "root/brief-root.md", MSG=EV + "below/message-e-after-referees.txt", MSG2=EV + "below/message-e-last.txt", EB2=EV + "below/report-referee-eb-2.md", EA2=EV + "below/report-referee-ea-2.md", AA2=EV + "below/report-referee-l2aa-2.md", BA2=EV + "below/report-referee-l2ba-2.md",
)
def flat(path):
    with open(path, encoding="utf-8") as f:
        return re.sub(r"\s+", " ", f.read())
T = {k: flat(v) for k, v in P.items()}
Q, ERR = {}, []

def cut(name, key, start, end=None, after=None):
    t = T[key]
    base = 0
    if after is not None:
        assert t.count(after) >= 1, (name, "after")
        base = t.index(after)
    n = t.count(start, base) if after is not None else t.count(start)
    if n != 1 and after is None:
        ERR.append((name, key, "start", n)); return
    if n < 1:
        ERR.append((name, key, "start after", n)); return
    i = t.index(start, base)
    if end is None:
        Q[name] = start; return
    j = t.find(end, i + max(0, len(start) - len(end)))
    if j < 0:
        ERR.append((name, key, "end", 0)); return
    Q[name] = t[i:j + len(end)]

# ---- T200 (final)
cut("t200_Io_head", "T200", "**Theorem T200 (I°) (with NP°(m) of sa at every even m from 26 to 200: without the transfer).**", "in the place of (3\\*):*")
cut("t200_3o", "T200", "*(3°) sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here.", "which stand under (1) already.")
cut("t200_Io_a1", "T200", "Let n be odd. **(a)** For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X°(m) bad signings", "among them")
cut("t200_Io_a2", "T200", "and X°(m)²·m < 4^m for each of the 88 sizes:", "NP\\* must stand in.**")
cut("t200_Io_b", "T200", "**(b)** For r = 18, …, 25 the numbers are those of (I\\*).", "(the same NU as in (I\\*))")
cut("t200_Io_c", "T200", "**(c)** The recursion is that of (I\\*) (c), word for word, with NP°.")
cut("t200_follows", "T200", "**β(m) < 1/√m for the 88 sizes follows from (I°) already", "(I\\*) adds the smaller numbers.")
cut("t200_Is_b18", "T200", "**(b)** For r = 18, 20, 22, 24 every multiset of r elements of Z_n has at most b(r) =", "(T26 (I)'s numbers).")
cut("t200_os15", "T200", "And every multiset of fifteen (seventeen) elements", "other than ±3.")
cut("t200_g1", "T200", "*(1) R, Statement 4:", "the changes are read by nobody\".*")
cut("t200_g2a", "T200", "*(2) R, Statement 2:", "taken here for r = 25, 27, …, 199")
cut("t200_g2b", "T200", "Statement 3 is, in R's words, given:", "did not prove again.")
cut("t200_g4a", "T200", "*(4) Of the paragraph \"Given\" of T24 these numbers and no others", "(none is joined; […])\".")
cut("t200_g4b", "T200", "What the lemma texts for sixteen to twenty-four elements (NP(16), …, NP(24), NU(19), NU(21), NU(23)) are themselves given I did not trace.", "through a statement that its \"Given\" names\".")
cut("t200_nothing", "T200", "*No numbered hypothesis. Nothing else is given;", "not Theorem V (a) of the combination text;")
cut("t200_3s_head", "T200", "*(3\\*) sa, Theorem A with Theorem B (a).")
cut("t200_falls", "T200", "So of the list of (3\\*) the last item,", "stays as sa lists it.")
cut("t200_nochange", "T200", "**No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement**")
cut("t200_iii", "T200", "So X(m)/2^m < 1/√m, and β(m) ≤ X(m)/2^m", "on every odd modulus.")
cut("t200_i_F0", "T200", "Bad(B) is the disjoint union of F_0(B), which has exactly Z(m) signings (each is bad at 1)", "Bad(B) \\ F_0.")
cut("t200_remV", "T200", "Three statements now exist for m = 26, 28, …, 38:", "nobody looked up.")
cut("t200_limit", "T200", "- *Whether the limit texts under sa take anything of the tables*", "untraced.")
cut("t200_lemma", "T200", "- *What the lemma texts for sixteen to twenty-four elements are given*", "as told in (4).")
cut("t200_iv", "T200", "**(iv) No circle.**", "it never fired)")
cut("t200_beta", "T200", "β(m) is the largest share of bad signings over all multisets of m elements on all odd moduli.")
cut("t200_words_N", "T200", "F_0(B) = \"the signs add up to 0\"; N(B) = bad at some e | n prime to 3, N′(B) = N(B) \\ F_0(B).")
cut("t200_same", "T200", "R's N′(A) is N(A) \\ F_0(A), with N(A) the signings", "on every odd modulus.")
cut("t200_sa_def", "T200", "\"N′(B): the signings of B whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3.\"", "prime to 3.\"", after="sa's N′(B) is the object of R's N′ (sa: ")
cut("t200_who", "T200", "the text as returned (`result.as-returned.md`) was read by two referees,", "read by no person.")
# ---- Theorem L, text a and text b (as returned)
cut("l2a_thm", "L2a", "**Theorem L (the wide form).** *Given", "for every even m > 200.**")
cut("l2a_join", "L2a", "*Remark (a joining, not part of the theorem).*", "for every even m ≥ 26.")
cut("l2a_notgiven", "L2a", "**Not given:** anything for the sizes up to 200 beyond what T200 states;", "0.75·c_r·2^r);")
cut("l2a_beta", "L2a", "β(m) is the largest share of bad signings over all multisets of m elements on all odd moduli.")
cut("l2a_who", "L2a", "Three referees have read the text as returned, a part each, and found no gap,", "have been read by nobody.")
cut("l2b_given", "L2b", "**Theorem L (wide form).** *Given:*", "what Statements 3 and 4 are given).*")
cut("l2b_abc", "L2b", "*No numbered hypothesis.* Let n be odd and B a multiset of r > 200 elements of Z_n. Then:", "which is not asked.)")
cut("l2b_join", "L2b", "With T200's (I°) (a) for the even sizes from 26 to 200:", "for every even m ≥ 26.")
cut("l2b_star", "L2b", "*With T200's other form (I\\*)*", "nothing in (a), (b), (c) changes.")
cut("l2b_beta", "L2b", "β(m) the largest share of bad signings.")
# ---- N, L1, R (final)
cut("n_def", "N", "**N′(B)**: the signings whose signs do not add up to 0", "prime to 3;")
cut("n_m0", "N", "Let m₀ ∈ {202, 400, 1002}")
cut("n_then", "N", "Then for every even m ≥ m₀, every odd n and every multiset B of m elements of Z_n:")
cut("n_a", "N", "- **(a) |N′(B)| ≤ ν°(m₀)·C(m, m/2),", "ν°(1002) < 0.015667.**")
cut("n_b", "N", "- **(b) |N′(B)| ≤ ν\\*(m₀)·C(m, m/2),", "ν\\*(1002) < 0.011351.**")
cut("n_given1", "N", "**Theorem N (the bound for every even m ≥ m₀).** *Given, for (a): (1) sa's Lemma A1", "(`root/one`'s (T6));")
cut("n_nokpairs", "N", "No lemma of `kpairs/p2` enters (a):", "which is a name only.")
cut("l1_2given", "L1", "**Statement 2 (B2).** *Given: nothing but the definitions; Wallis' inequality is (a) and is proved.*")
cut("l1_2b", "L1", "- (b) For even m ≥ 2: √(2/(π(m+1))) < c_m < √(2/(πm));", "> 0.253314.")
cut("l1_6head", "L1", "**Statement 6 (Lemma Uo).** *Given: the definition of U(r) in R's Statement 3 (nothing of its proof); Statements 1, 2, 5;", "in exact integers.")
cut("l1_6let", "L1", "Let r be odd, r ≥ 201. Then:")
cut("l1_6ii", "L1", "- (ii) **U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r**", "0.822/r;", after="**Statement 6 (Lemma Uo).**")
cut("l1_caution3", "L1", "(3) Statements 6 and 7 are about the number U(r).", "of an odd number m of elements.")
cut("l1_c", "L1", "**c_r** = M(r)/2^r for r ≥ 1")
cut("r_defs", "R", "**F_0(A)** = \"the signs add up to 0\".", "N′ = N.")
cut("r_H", "R", "(H) Bad(A), N(A), N′(A) are closed", "no fixed point.")
cut("r_3given", "R", "**Statement 3 (an odd number of elements at divisors prime to 3).** *Given:", "with the paragraph \"Monotony\".")
cut("r_3", "R", "- so **|N(B)| ≤ U(m) :=", "only the patterns prime to 3.")
cut("r_b", "R", "**b(r)** = 2^r·β(r),", "at most b(r) bad signings.")
cut("r_R3", "R", "R3 is `root/three/result.md`")
cut("r_bad", "R", "For d | n, ε is **bad at d** if", "bad at some d | n.")
# ---- the earlier text for odd sizes, T24, T26
cut("r3_cor3", "R3", "- **Corollary 3 (odd m: part (b) of the brief).**", "The limit 0.8083 is proved (§3).")
cut("r3_thm1", "R3", "**Theorem 1.** β(m) ≤ Ψ(m) for every m ≥ 1.")
cut("r3_proof1", "R3", "*Proof.* By (Q3) a bad signing is bad at 1", "with need(e) ≤ m. ∎")
cut("r3_setting", "R3", "n odd, B a multiset of m elements of Z_n, signs independent and uniform,", "means Φ_d | S.")
cut("r3_texts", "R3", "- From the texts (used as they stand.", "second constant of Corollary 2.")
cut("r3_head", "R3", "**Proved here (complete; §1 to §4; every step is either quoted from a refereed text, with its place, or proved below).**")
cut("r3_notproved", "R3", "**Not proved.** β(m) ≤ 1/√m for even m ≥ 10", "about 0.94.")
cut("r3_ranges", "R3", "- m ≤ 161: Ψ(m) in exact fractions;", "below 10^(−80) for m ≥ 3000.")
cut("t24_b", "T24", "**b(r)** = 0, 2, 2, 6,", "and O(r) = b(r) − Z(r);")
cut("t26_tracing_head", "T26", "**The tracing (ADDED AFTER THE SECOND LOOKS:", "read by nobody).**")
cut("t26_none", "T26", "none of the eight takes β(18), β(20), β(22), β(24)", "(I did not open it);", after="**The tracing (ADDED AFTER THE SECOND LOOKS:")

cut("r_split", "R", "The **3-split** (the *first split*) of A:", "more than one class;")
cut("t200_split", "T200", "The *first split* of B:", "(m) if there is no such j).")
cut("r_MZ", "R", "Z(r) = C(r, r/2) for even r and 0 for odd r; **M(r)** = C(r, ⌊r/2⌋)")
cut("l1_MZ", "L1", "**M(r)** = C(r, ⌊r/2⌋); **Z(r)** = C(r, r/2) for even r (and 0 for odd r, as in R's part 1);")
cut("n_c", "N", "**c_r** = C(r, ⌊r/2⌋)/2^r")
cut("r3_c", "R3", "c_r = C(r, ⌊r/2⌋)/2^r for r ≥ 1")
cut("l2a_claim", "L2a", "**Claim C(r)**", "|N| ≤ NU(r).")
cut("l2b_counts", "L2b", "Each is a \"number such that every multiset of r elements has at most …\" in R's sense")
cut("t200_b", "T200", "**b(r)** a number such that every multiset of r elements has at most b(r) bad signings")
cut("r_even_b", "R", "for even r, b(r) − Z(r) is one (every signing of sum 0 is bad, at 1)")
cut("r3_limits", "R3", "**The limits** of β(m)√m:", "along odd m.")
cut("l1_notproved", "L1", "**Not proved:** that |N(B)| ≤ U(r) (R's Statement 3; I use only its definition of U);")
cut("l2b_split", "L2b", "the *first split* (the sizes of the classes modulo 3^j at the least j with more than one class; at most three classes);")
cut("l2a_split", "L2a", "The first split of B, its classes; II, III; E, S′.")
cut("l2a_from", "L2a", "*From R (`below/r/result.final.md`, part 1), which takes them from T24.*")
cut("l2b_from", "L2b", "As in R (`r/result.final.md`, part 1) and T200 (`t200/result.final.md`, part 1; I wrote from `t200/result.as-returned.md`):")
cut("t200_from", "T200", "As in R's part 1 and T26's part 1 (which take them from T24):")

cut("r_4os", "R", "for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4), and the numbers b(r), os(r) of T24's \"Given\"")
cut("r_os_any", "R", "Any two such bounds serve:", "the smaller for each size.")
cut("sa_A_given", "SA", "**Theorem A (the sum).** *Given: Proposition A7; that different fully live divisors have different patterns")
cut("sa_notcovered", "SA", "NOT covered: any m > 200.")
cut("t200_3o_full", "T200", "*(3°) sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here.", "the table does not need that inequality.*")
cut("t200_3s_foot", "T200", "sa's first sentence says what its numbers are given:", "\"NOT covered: any m > 200.\"*")
cut("t200_g2_full", "T200", "*(2) R, Statement 2:", "referee tb's change 5.)*")
cut("t200_g4_full", "T200", "*(4) Of the paragraph \"Given\" of T24 these numbers and no others", "without these lemma numbers.*")
cut("t200_nothing_full", "T200", "*No numbered hypothesis. Nothing else is given;", "referee tb's change 1.)*")
cut("t200_nochange_full", "T200", "**No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement**", "the proof (ii) have.")
cut("t200_remV_full", "T200", "**Remark V (not a theorem): what stands under the sizes 26 to 38 now.", "nobody looked up.")
cut("t200_star", "T200", "X\\*(m), b\\*(r), os\\*(r) are the numbers of statement (I\\*)")
cut("t200_share", "T200", "\"Share\" is X·√m/2^m")
cut("t200_c_below18", "T200", "- *below 18:* b(s), NP(s), NU(s) of T24's \"Given\";", "each beside the b(s) of the \"Given\".")
cut("t200_c_NU", "T200", "NU(r) := the NU(r) of T24's \"Given\" for r = 19, 21, 23 and U(r) for r ≥ 25 (R, Statement 3).")
cut("t200_c_NP", "T200", "NP(m) := the NP(m) of T24's \"Given\" for m ≤ 24 and NP\\*(m) for m ≥ 26.")
cut("t200_bad", "T200", "it is *bad at d* (d | n) if", "bad at some d | n.")
cut("r_F4", "R", "*Given: nothing but the definitions.*", "has sum 0", after="**Remark F4 (four elements).")
cut("r_two", "R", "a bad signing of two elements has opposite signs (proved in part 3)")
cut("r_U", "R", "- so **|N(B)| ≤ U(m) :=")
cut("t26_b18", "T26", "**(b)** For r = 18, 20, 22, 24 every multiset of r elements of Z_n", "bad signings", after="**Theorem T26 (I)")
cut("r3_since", "R3", "After the referee's second look (`root/report-referee-three-2.md`, part 4) its three replacements were made, word for word:", "no referee has read the text since.")
cut("r3_cor4", "R3", "- **Corollary 4 (limits: part (c)).**", "0.9364.)")
cut("r3_Q", "R3", "the bound of Theorem Q: 3/8 for m ≥ 3, 47/128 for even m ≥ 10")
cut("br_beta", "BR", "So with β(m) := the supremum,", "of the share of bad signings")
cut("br_lower", "BR", "The rate cannot be better: m copies of one element (m even) have exactly c_m ≈ 0.80/√m bad signings (the signs add up to 0)")
cut("l1_classical", "L1", "one classical fact that is taken and not proved: a power series may be differentiated term by term inside its interval of convergence")
cut("msg_stand", "MSG", "Each was read as returned by three referees, a part each,", "has been read by nobody.")
cut("msg_ea", "MSG", "\"In my part the joining stands and I could not break it:", "word for word at its source.\"")
cut("msg_eb", "MSG", "\"The joining stands in my part.", "by my own program.\"")
cut("l2b_who", "L2b", "Three referees, fresh instances, have read the text as returned, a part each, and found no gap,", "have been read by nobody.")
cut("l2b_starword", "L2b", "let **b\\*(r)** be the largest number of bad signings of a multiset of r elements")
cut("l2a_Nid", "L2a", "(N's N′(B) is R's: part 3.2.)")
cut("br_U", "BR", "**Corollary U** (refereed; in Lean in my copy).", "bad on Z_(n′).")
cut("br_Q", "BR", "**Theorem Q** (last night; three computer-assisted proofs,", "not in Lean")
cut("r3_Qtaken", "R3", "\"Theorem Q was taken as the brief states it.\"")
cut("sa_U", "SA", "|N′(B)| ≤ 2^m·U°(m)", "|N′(B)| ≤ 2^m·U°(m)", after="**Theorem A (the sum).**")
cut("l2a_U12", "L2a", "For every size r ≥ 1, table and hypothesis numbers alike: (U1) O(r) ≤ Z(r)/4 (r even), so b(r) ≤ (5/4)·Z(r); (U2) b(r) ≤ (4/5)·M(r) (r odd)")
cut("l2b_theta", "L2b", "θ\\* := the largest b_s/Z(s) over the even s ≤ 200 and 5/4:", "above 200: 3/4)")
cut("br_beta_full", "BR", "So with β(m) := the supremum,", "at least 1 − 2·β(m).")
cut("br_then", "BR", "(Then on every Z_n at least 1 − 2C/√m of the signings are good: the share of good signings tends to 1 as the multiset grows, uniformly.)")
cut("br_Q_full", "BR", "**Theorem Q** (last night;", "for even m ≥ 10.")
cut("r_single", "R", "*A single element* has no bad signing (its sum is ± a root of unity)")
cut("r_F4_head", "R", "**Remark F4 (four elements). ADDED AFTER THE REPORTS:", "line by line and counted.**")
cut("aa2_N", "AA2", "The N′ clause is right: N's words stand once in its final text, and a signing of sum other than 0 is not bad at 1.")
cut("ba2_N", "BA2", "**(G3), N′:** right.", "so the two sets are the same.")
cut("msg2_ea", "MSG2", "\"The joining still stands in my part,", "from the two final files.\"")
cut("msg2_eb", "MSG2", "\"The revised text stands in my part.", "none touches a statement.\"")
cut("msg2_short", "MSG2", "Each second look was short:", "after the referees were asked")
cut("l2b_prog", "L2b", "three parts by programs of my own in exact integers and fractions")
cut("l1_rise", "L1", "h·g(h)² rises strictly with h")
cut("r3_b5", "R3", "Ψ(5) = β(5) = 1/4: Theorem 1 is attained there, at m = 5 by {0, 6, 12, 13, 14} on Z_15")
cut("eb2_18", "EB2", "the sizes 18 to 24 need T200's (1), of (2) R's Statement 2 with Remark O7, and (4), but neither R's Statement 3 nor sa")
cut("eb2_thr", "EB2", "the bound (5/4)·c_m·√m stays below 0.997355 up to m = 355688 and is at or above it at m = 355690")
cut("eb2_seven", "EB2", "From below, my counts meet 8 at five elements (Z_15); at seven they reach 26 (Z_15) and 22 (Z_21), not 28.")
Q["u_in_3o"] = str(len(re.findall(r"(?<![°\w])U\(m\)", Q.get("t200_3o_full", "X"))))
Q["inp_in_bgiven"] = str(Q.get("l2b_given", "").count("inputs200"))
print("RESULT quotations cut:", len(Q), "; anchors that failed:", ERR)

# ---- (a) the two texts of Theorem L against each other
def nosp(s): return re.sub(r"\s+", "", s)
ta, tb = T["L2a"], T["L2b"]
a_b = re.search(r"\*\*\(b\) If r is odd: (B has at most \(3/4\)·M\(r\) bad signings, and at most \(11/20\)·M\(r\) bad signings with a sum other than ±3\.)\*\*", ta)
b_b = re.search(r"\*\*\(b\) if r is odd, (B has at most \(3/4\)·M\(r\) bad signings, and at most \(11/20\)·M\(r\) bad signings with a sum other than ±3\.)\*\*", tb)
a_c = re.search(r"\*\*\(c\) (So β\(m\) ≤ \(5/4\)·c_m < \(5/4\)·√\(2/π\)/√m < )(0\.\d+)(/√m < 1/√m for every even m > 200\.)\*\*", ta)
b_c = re.search(r"\*\*\(c\) (So β\(m\) ≤ \(5/4\)·c_m < \(5/4\)·√\(2/π\)/√m < )(0\.\d+)(/√m < 1/√m for every even m > 200\.)\*\*", tb)
a_a = re.search(r"\*\*\(a\) If r is even: B has at most \(1/4\)·C\(r, r/2\) bad signings outside F_0\(B\); so at most \(5/4\)·C\(r, r/2\) bad signings\.\*\*", ta)
b_a = re.search(r"\*\*\(a\) if r is even, B has at most \(1/4\)·Z\(r\) bad signings outside F_0\(B\)\*\* \(so at most \(5/4\)·Z\(r\) bad signings\);", tb)
print("RESULT clause (b) word for word the same in text a and text b:", bool(a_b and b_b and a_b.group(1) == b_b.group(1)))
print("RESULT clause (c) the same but for the rounded constant:", bool(a_c and b_c and a_c.group(1) == b_c.group(1) and a_c.group(3) == b_c.group(3)),
      "; constants:", a_c.group(2) if a_c else None, b_c.group(2) if b_c else None)
print("RESULT clause (a) found in each in its own wording (C(r, r/2) in a, Z(r) in b):", bool(a_a), bool(b_a))
Q["c_a"] = a_c.group(2); Q["c_b"] = b_c.group(2)

# ---- (c) what Theorem L takes of N and L1, in the final texts, word for word
def cnt(key, phrase, squeeze=False):
    if squeeze:
        return nosp(T[key]).count(nosp(phrase))
    return T[key].count(phrase)
inst = Q["n_then"].replace("m₀", "202").replace("Then for", "for").rstrip(":")
checks = []
checks.append(("N final has 202 among its m₀", "202" in Q["n_m0"]))
checks.append(("N's sentence with m₀ = 202 stands in text a's (G-N)", inst in ta))
checks.append(("N's sentence with m₀ = 202 stands in text b's (G3)", inst in tb))
bound = "|N′(B)| ≤ ν°(m₀)·C(m, m/2)".replace("m₀", "202")
checks.append(("N's bound (a) with m₀ = 202 in text a / text b", (bound in ta, bound in tb)))
checks.append(("'ν°(202) < 0.016281' in N final (a), text a, text b", ("ν°(202) < 0.016281" in Q["n_a"], "ν°(202) < 0.016281" in ta, "ν°(202) < 0.016281" in tb)))
checks.append(("L1 final: 'Let r be odd, r ≥ 201' once, before (ii)", T["L1"].count("Let r be odd, r ≥ 201. Then:") == 1 and T["L1"].index("Let r be odd, r ≥ 201. Then:") < T["L1"].index(Q["l1_6ii"])))
checks.append(("L1 6 (ii) 'U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r' against text a 'U(r)/M(r) ≤ ū(r) = 0.190110 + 0.85/r for every odd r ≥ 201' / text b 'U(r)/M(r) ≤ 0.190110 + 0.85/r for every odd r ≥ 201'",
               ("U(r)/M(r) ≤ ū(r) = 0.190110 + 0.85/r for every odd r ≥ 201" in ta, "U(r)/M(r) ≤ 0.190110 + 0.85/r for every odd r ≥ 201" in tb)))
facts = [
    ("1 (a)", "c_(2k−1) = c_(2k)"), ("1 (b)", "c_(r+2)/c_r = 1 − 1/(2⌈r/2⌉ + 2)"), ("1 (c)", "c_(r+1) ≤ c_r"),
    ("1 (d)", "R(m+2, t) ≤ R(m, t)"), ("2 (b)", "c_m·√m < √(2/π)"),
    ("2 (c)", "R(m, t)² ≤ ⌈m/2⌉/⌈(m−t)/2⌉ ≤ (m+1)/(m−t)"),
    ("3 (b)", "|E| ≤ Z(x)·(Z(y+z) − Z(y)Z(z)) for three even classes"),
    ("3 (c)", "|E| ≤ M(x)·Z(y+z) for three odd classes"), ("4", "c_a·c_b/c_(a+b) < √(2(a+b+1)/(π·a·b))"),
]
rows = []
for nm, ph in facts:
    rows.append((nm, ph, cnt("L1", ph, True), cnt("L2a", ph, True), cnt("L2b", ph, True)))
    print(f"RESULT L1 {nm}: '{ph}' (blanks taken out): places in L1 final {rows[-1][2]}, text a {rows[-1][3]}, text b {rows[-1][4]}")
for c in checks:
    print("RESULT", c[0], ":", c[1])
Q["chk_N_sentence"] = f"{inst in ta} for text a, {inst in tb} for text b"
Q["chk_N_bound"] = f"{bound in ta} for text a, {bound in tb} for text b"
Q["facts_rows"] = rows

# as returned against final, the statements taken
def same(keyr, keyf, start, end):
    a, b = T[keyr], T[keyf]
    if a.count(start) != 1 or b.count(start) != 1:
        return ("start", a.count(start), b.count(start))
    ia, ib = a.index(start), b.index(start)
    ja, jb = a.find(end, ia), b.find(end, ib)
    return a[ia:ja + len(end)] == b[ib:jb + len(end)], len(b[ib:jb + len(end)])
print("RESULT T200 (I°) (a) to (c), as returned against final:", same("T200r", "T200", "Let n be odd. **(a)** For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X°(m) bad signings", "word for word, with NP°."))
print("RESULT T200 (I*) (b), (c) to the end of the recursion, as returned against final:", same("T200r", "T200", "**(b)** For r = 18, 20, 22, 24 every multiset of r elements of Z_n has at most b(r) =", "so no half has a remainder."))
print("RESULT N (a), as returned against final:", same("Nr", "N", "Then for every even m ≥ m₀, every odd n and every multiset B of m elements of Z_n:", "ν°(1002) < 0.015667.**"))
print("RESULT L1 Statement 2 (b), as returned against final:", same("L1r", "L1", "- (b) For even m ≥ 2: √(2/(π(m+1))) < c_m < √(2/(πm));", "> 0.253314."))
print("RESULT L1 6 (ii) with the head of Statement 6 ('Let r be odd, r ≥ 201. Then:' to '0.822/r;'), as returned against final:", same("L1r", "L1", "Let r be odd, r ≥ 201. Then:", "0.822/r;"))
for ph in ["|E| ≤ Z(x)·(Z(y+z) − Z(y)·Z(z))", "|E| ≤ M(x)·Z(y+z)"]:
    print(f"RESULT formula '{ph}' (blanks taken out): places in L1 final {cnt('L1', ph, True)}, text a {cnt('L2a', ph, True)}, text b {cnt('L2b', ph, True)}")
print("RESULT T200 (3°) first sentence, as returned against final: as returned has the final's first sentence:", T["T200r"].count("*(3°) sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here."),
      "; as returned has 'sa, Theorem B (b): for every even m from 26 to 200, |N′(B)| ≤ NP°(m)':", T["T200r"].count("sa, Theorem B (b): for every even m from 26 to 200, |N′(B)| ≤ NP°(m)"))

# ---- word searches (line breaks taken out)
names = ["R", "T200", "N", "L1", "T24", "T26", "R3", "L2a", "L2b"]
def table(ph, squeeze=False):
    return {k: cnt(k, ph, squeeze) for k in names}
for ph in ["4046, 4654", "inputs200.out", "inputs200", "largest share of bad signings", "c_m ≤ β(m)", "β(m) ≥ c_m",
           "copies of one element", "≤ NP°", "(e = 1 included)", "divisor e > 1 of n prime to 3", "Corollary 3",
           "root/three", "β(m) < 1/√m", "Theorem Q", "for every even m ≥ 26"]:
    print(f"RESULT places of '{ph}':", table(ph))
Q["search_b"] = ", ".join(f"{k}: {v}" for k, v in table("4046, 4654").items()); Q["search_inp"] = ", ".join(f"{k}: {v}" for k, v in table("inputs200.out").items())
Q["search_inp_py"] = ", ".join(f"{k}: {v}" for k, v in table("inputs200.py").items())
Q["search_share"] = ", ".join(f"{k}: {v}" for k, v in table("largest share of bad signings").items())
Q["search_ineq"] = ", ".join(f"{k}: {v}" for k, v in table("β(m) < 1/√m").items())
Q["search_cm"] = ", ".join(f"{k}: {v}" for k, v in table("c_m ≤ β(m)").items())
Q["search_cm2"] = ", ".join(f"{k}: {v}" for k, v in table("β(m) ≥ c_m").items())
Q["beta_same_a"] = str(Q.get("t200_beta") == Q.get("l2a_beta"))
Q["facts_txt"] = "; ".join(f"{nm}: {a}, {b}, {c}" for nm, ph, a, b, c in rows)
Q["n_def_vs_sa"] = (Q.get("n_def", "").replace("**", "").rstrip(";") ==
                    Q.get("t200_sa_def", "").strip('"').replace("N′(B): the signings of B whose", "N′(B): the signings whose").rstrip("."))
print("RESULT N's definition of N′(B) is sa's as T200 (ii′) quotes it, but for the words 'of B':", Q["n_def_vs_sa"])
def after6(key):
    t = T[key]; i = t.index("**Statement 6 (Lemma Uo).**")
    a = t.index("- (ii) **U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r**", i); b = t.index("0.822/r;", a)
    return t[a:b + 8]
Q["l1_6ii_same"] = str(after6("L1r") == after6("L1") and T["L1r"].count("Let r be odd, r ≥ 201. Then:") == T["L1"].count("Let r be odd, r ≥ 201. Then:") == 1)
print("RESULT L1 6 (ii), the line itself after the head of Statement 6, as returned against final:", Q["l1_6ii_same"])
Q["same_T200_Io"] = str(same("T200r", "T200", "Let n be odd. **(a)** For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X°(m) bad signings", "word for word, with NP°.")[0])
Q["same_T200_Is"] = str(same("T200r", "T200", "**(b)** For r = 18, 20, 22, 24 every multiset of r elements of Z_n has at most b(r) =", "so no half has a remainder.")[0])
Q["same_N_a"] = str(same("Nr", "N", "Then for every even m ≥ m₀, every odd n and every multiset B of m elements of Z_n:", "ν°(1002) < 0.015667.**")[0])
Q["same_L1_2b"] = str(same("L1r", "L1", "- (b) For even m ≥ 2: √(2/(π(m+1))) < c_m < √(2/(πm));", "> 0.253314.")[0])
Q["ncuts"] = str(sum(1 for k in Q if not k.startswith(("chk_", "same_", "search_", "c_", "facts_", "beta_", "n_def_vs", "l1_6ii_same"))))
udef = "U(m) := ⌊2^m·Σ over the patterns e prime to 3 with need(e) ≤ m of T3(e, m)⌋"
t3def = "T3(e, m) = 2^(1−κ⁺(e))·c\\*_(m − 2κ⁺(e) + 2)"
Q["chk_U"] = f"the definition of U(m): places in R {T['R'].count(udef)}, in L1 {T['L1'].count(udef)}; of T3(e, m): in R {T['R'].count(t3def)}, in L1 {T['L1'].count(t3def)}"
print("RESULT", Q["chk_U"])
Q["search_sa"] = "; ".join(f'"{ph}": {T["SA"].count(ph)}' for ph in ["T200", "numbers-200", "T26", "β(m) < 1/√m", "b(18)", "β(18)"])
print("RESULT places in sa's final text:", Q["search_sa"])
i = T["SA"].find("β(m) < 1/√m"); print("RESULT sa's place of the inequality:", T["SA"][max(0, i - 160):i + 60])
with open("quotes_g.json", "w", encoding="utf-8") as f:
    json.dump(Q, f, indent=1, ensure_ascii=False, sort_keys=True)
print("RESULT quote_e.py done")

# ---- added for the revision: Theorem L as returned against final, the single numbers, the hashes
def clause(t, pats):
    return [bool(re.search(p, t)) for p in pats]
PA = [r"\*\*\(a\) If r is even: B has at most \(1/4\)·C\(r, r/2\) bad signings outside F_0\(B\); so at most \(5/4\)·C\(r, r/2\) bad signings\.\*\*",
      r"\*\*\(b\) If r is odd: B has at most \(3/4\)·M\(r\) bad signings, and at most \(11/20\)·M\(r\) bad signings with a sum other than ±3\.\*\*",
      r"\*\*\(c\) So β\(m\) ≤ \(5/4\)·c_m < \(5/4\)·√\(2/π\)/√m < 0\.997356/√m < 1/√m for every even m > 200\.\*\*"]
PB = [r"\*\*\(a\) if r is even, B has at most \(1/4\)·Z\(r\) bad signings outside F_0\(B\)\*\* \(so at most \(5/4\)·Z\(r\) bad signings\);",
      r"\*\*\(b\) if r is odd, B has at most \(3/4\)·M\(r\) bad signings, and at most \(11/20\)·M\(r\) bad signings with a sum other than ±3\.\*\*",
      r"\*\*\(c\) So β\(m\) ≤ \(5/4\)·c_m < \(5/4\)·√\(2/π\)/√m < 0\.99736/√m < 1/√m for every even m > 200\.\*\* \(And β\(r\) ≤ \(3/4\)·c_r for odd r > 200, which is not asked\.\)"]
Q["abc_a"] = str(clause(T["L2a"], PA) == clause(T["L2ar"], PA) == [True] * 3)
Q["abc_b"] = str(clause(T["L2b"], PB) == clause(T["L2br"], PB) == [True] * 3)
print("RESULT clauses (a), (b), (c) stand word for word in the copy as returned and in the final text: text a", Q["abc_a"], "; text b", Q["abc_b"])
import hashlib
def sha(k):
    with open(P[k], "rb") as f: return hashlib.sha256(f.read()).hexdigest()
Q["sha_a"], Q["sha_b"] = sha("L2a"), sha("L2b")
Q["sha_msg_ok"] = str(Q["sha_a"] in T["MSG"] and Q["sha_b"] in T["MSG"])
print("RESULT sha256 of the two final texts stand in the coordinator's message:", Q["sha_msg_ok"])
with open(EV + "below/t200/inputs200.out", "rb") as f: hin = hashlib.sha256(f.read()).hexdigest()
Q["sha_inp"] = hin
Q["sha_inp_places"] = f"text a {T['L2a'].count(hin)}, text b {T['L2b'].count(hin)}"
vals = {10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394}
def whole(k, v): return len(re.findall(r"(?<![0-9])" + str(v) + r"(?![0-9])", T[k]))
Q["single_T200"] = ", ".join(f"b({r}) = {v}: {whole('T200', v)}" for r, v in vals.items())
Q["single_R"] = ", ".join(f"b({r}) = {v}: {whole('R', v)}" for r, v in vals.items())
print("RESULT places of b(10..17) as whole numbers: T200:", Q["single_T200"], "| R:", Q["single_R"])
lst = "0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394"
Q["list17"] = ", ".join(f"{k}: {T[k].count(lst)}" for k in names)
print("RESULT places of the list of seventeen:", Q["list17"])
for nm, ph in [("s_Rexact", "the exact 8, 28, 96, 344, 1260, 4654, 17394"), ("s_8x", "8·4046"), ("s_8y", "8·15218"), ("s_le", "3538 ≤ 4654 and 13072 ≤ 17394"),
               ("s_Nid_a", "N's N′(B) is R's"), ("s_iip", "(ii′)"), ("s_22", "22, 28, 78"), ("s_cmle", "c_m ≤ β"), ("s_54", "β(m) ≤ (5/4)·c_m"), ("s_45", "(4/5)·c_")]:
    Q[nm] = ", ".join(f"{k}: {T[k].count(ph)}" for k in names)
    print(f"RESULT places of '{ph}':", Q[nm])
Q["s_U1"] = f"text a {T['L2a'].count('0.249169')}, text b {T['L2b'].count('1.249170')}"
Q["s_exactcm_br"] = str(T["BR"].count("exactly c_m"))
Q["ncuts"] = str(sum(1 for k, v in Q.items() if isinstance(v, str) and len(v) > 25 and not k.startswith(("chk_", "same_", "search_", "s_", "single_", "list17", "facts_", "sha_"))))
with open("quotes_g.json", "w", encoding="utf-8") as f:
    json.dump(Q, f, indent=1, ensure_ascii=False, sort_keys=True)
print("RESULT quote_f.py done")
