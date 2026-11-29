"""Checks that every passage of result.md given as the referee's words stands in its report (bold markup dropped there)."""
import re
rep = open("../report-referee-w2.md").read().replace("**", "")
s = open("result.md").read()
item = s[s.index("- **By the referee's report**"):s.index("- **Not tested by MY programs**")].replace("**", "")
pieces = item.split('"')[1::2]
bad = [p for p in pieces if p not in rep and len(p) > 12]
print("item of section 3: quoted passages", len(pieces), " not found word for word:", len(bad))
for p in bad: print("   NOT FOUND:", p[:150])
head = s[s.index("**Status after the referee's report"):s.index("**Status (of the text as returned).**")]
frags = ["I found no gap in the proofs of Theorem 2, Proposition 4, Lemma 2 or Theorem 3 and no decoration that breaks a claimed inequality with even layers, but Proposition 1 (iii) is false as worded (\"n_1 arbitrary\"), and there are wording and credit changes.",
 "Hold. For odd n_1 they are empty: a = 0 forces n_1 ≡ n_2 (mod 2), so E_0 = ∅.", "Fails as worded; holds with n_1 even.", "Holds (recomputed). It touches nothing that e1's final text claims; the title's wording must change.", "Hold as written.",
 "Holds as written; the claim π ≤ 1/8 is sharp.", "Holds as written, given the quoted statements. U_2 reproduced to the exact fraction.", "Numbers reproduced. The sentence on d = 105 needs replacing (change 5).",
 "Both lists (fails, passes) reproduced with my own lines from the formula of `wall_need.py`.", "The author's programs: none read, none run.", "The \"by kind of generator\" counts of §3 and the housekeeping of §8 are not compared.",
 "First text: read up to its §7c, not §8 to §11. Its Lemmas N, R, C, E°, E5, P′ were read, not refereed again.", "`root/one`: only its §1 to the start of §4. The tail 5.5·10⁻⁵, \"k ≥ G\" and \"different patterns\" are taken as quoted.",
 "e1: its statements, proofs and §3 to §6 read. Its §7 and §9 were read only in part, and its referee's reports were not opened.", "Tests not reached: q ≥ 13; q = 11 beyond four planted decorations; the bound (N) beyond half of it; composite m other than 35.",
 "Statement 9: only the arithmetic, not the meaning of the formula.", "Print: nothing searched (no network).", "a = 0 forces n_1 ≡ n_2 (mod 2), so E_0 = ∅", "This does not refute the guess, and does not prove it.",
 "the inequality (i) of e1's Lemma 3 does not extend to layers (2, 8), where e1 does not claim it", "since F·2^(−(q−3)(F−1)) ≤ F·4^(−(F−1)) ≤ 1", "W2's own part is the constant Ĥ_q and its use for a ≠ 0"]
for f in frags:
    print(("ok   " if f in rep else "NOT IN REPORT ") + ("in text " if f in s.replace("**", "") else "NOT IN TEXT ") + f[:70])
e1 = open("/home/agent3/lean/lift-check/even/keven/e1/result.final.md").read(); one = open("/home/agent3/lean/lift-check/even/kconst/one/result.md").read().replace("\n", " ")
for f, src, nm in (("which the text does not claim: 1,973 decorations, 4,227 pairs, positive in 99, no failure of (i) or (ii).", e1, "e1"), ("not tested there, not claimed", e1, "e1"), ("Hölder over the columns", e1, "e1"),
                   ("I began it and got about 5.6·4^(−q) for the pattern with small layers, with many cases; dropped when the reduction of Lemma 3 gave 4·4^(−q)", e1, "e1"),
                   ("In Lemma P′'s proof the case a ≠ 0 can be brought to    Σ_(a ≠ 0) ∏ over five columns ≤ 1025/524288 by Hölder as in Lemma E5", one, "first text (line break as spaces)"),
                   ("Four places where 0.0147 might be found, none carried out", one, "first text"), ("π_(x₁)(b) ≤ 1/8 for every even b ≠ 0", one, "first text")):
    print(("ok   " if f in src else "NOT IN SOURCE ") + nm + ": " + f[:80])
print("in my text:", "In Lemma P′'s proof the case a ≠ 0 can be brought to Σ_(a ≠ 0) ∏ over five columns ≤ 1025/524288 by Hölder as in Lemma E5" in s)
