"""The changes after the report of the referee of Statement C5: its two required changes word for word, its recommended
points 3 to 6 (taken after checking), the status of C5 at every live place that said 'refereed by nobody', what its tests
add (in section 3, by its report), and the list 'Changes after the referee of C5' at the end of section 9, written from
the same strings.  Each change is made at its one live place; the copies of earlier wording inside the entries of
section 9 are records and stay.  Reads result.final.md (never written); writes result.md.  usage: ... HH:MM"""
import sys
NOW = sys.argv[1]
src = open('result.final.md').read()
def at(h, start=0): return src.index(h, start)
i1, i1a, i2, i24, i25, i26, i3, i4, i5, i6, i9 = (at(h) for h in ("## 1. What is claimed", "## 1a. Whose is what", "## 2. Proofs",
    "### 2.4 Statement C4", "### 2.5 Remark R", "### 2.6 Statement C5", "## 3. Tests", "## 4. What is used", "## 5. What I am least sure", "## 6. What I tried", "## 9. Changes after the referee's report"))
e1 = at('**1. Head, "Status".**', i9)
S = ("refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; "
     "that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made")
C = []   # (label, place, why, (a, b), old, new)
def ch(label, place, why, rng, old, new): C.append((label, place, why, rng, old, new))
# --- required ---
ch("Q1", "§1, Statement C5, after \"t_3 := 0 otherwise\"", "Required change 1 of the referee of C5, word for word", (i1, i1a),
   "t_3 := 0 otherwise. Then",
   "t_3 := 0 otherwise (c_n := C(n, ⌊n/2⌋)/2^n, as in the text's §2; for even n it is the probability that n independent signs add up to 0: c_2 = 1/2, c_4 = 3/8, c_6 = 5/16). Then")
ch("Q2", "§1, Statement C5, its last sentence", "Required change 2 of the referee of C5, word for word", (i1, i1a),
   "With it, C3 and C4 rest only on the text's Lemmas T, X, Y, the first text's Lemma C and the one-prime lemma.",
   "With it, the upper bounds of C3 and C4 rest only on the text's Lemmas T, X, Y, the first text's Lemma C and the one-prime lemma. What C3 and C4 say about the family (the lower end c\\* in C3 (a), 'the family attains U(L′)' in C3 (b), 'for instance K_other(D) ≥ c\\*' in C4) rests in addition on C1 (a), that is on the text's Proposition B (the second text's Proposition P).")
# --- recommended, taken after checking ---
ch("P3a", "§1, Statement C4, its closing parenthesis", "Recommended point 3 (its words \"or on C5\")", (i1, i1a),
   "(in shape (S11); the shape itself rests on Theorem 2 of the text).",
   "(in shape (S11); the shape itself rests on Theorem 2 of the text or on C5).")
ch("P3b", "§2.4, its last sentence", "Recommended point 3 (its words)", (i24, i25),
   "is of shape (S11) by the text's Theorem 2 (and then 3 | L). ∎",
   "is of shape (S11) by the text's Theorem 2, or, by C5 (b), already when K_other ≥ 0.619553 (and then 3 | L). ∎")
ch("P3c", "§1, Corollary C3 (b), its parenthesis", "Recommended point 3 (its words)", (i1, i1a),
   "on Z_15, Z_21, Z_165 the same holds within shape (S11): 5/8, 17/32, 5137/8192).",
   "on Z_15, Z_21, Z_165 the same holds within shape (S11) and over all decorations by C5 (c): 5/8, 17/32, 5137/8192).")
ch("P4", "§1, Statement C5 (b)", "Recommended point 4 (its words)", (i1, i1a),
   "(EE) and when every element is ≡ 0 (mod 3), and < 0.163035 when 3 ∤ L",
   "(EE) and when every element is ≡ 0 (mod 3) (when every element is ≡ 0 (mod 3): in fact < 0.163035, after division by 3), and < 0.163035 when 3 ∤ L")
ch("P4b", "§2.6, (b), at its end", "Recommended point 4 (the line of proof that the new clause of (b) needs)", (i26, i3),
   "(The shapes are those of D itself here; no division by 3 is needed, since the bound holds for every decoration.)",
   "(The shapes are those of D itself here; no division by 3 is needed, since the bound holds for every decoration.) When every element is ≡ 0 (mod 3), division gives more: D/3 on Z_(L/3) has the same V_ε for every signing (the text's §4, by the first text's argument that Q_D(ζ) = Q_(D/3)(ζ³) and that ζ ↦ ζ³ maps the L-th roots of unity onto the (L/3)-th), and (a) for the modulus L/3, which is prime to 3, gives K_other(D) ≤ X_L − 1 < 0.163035 (the point of the referee of C5; the equality of the counts of D and D/3 on 600 decorations: `check_c5ref.out`).")
ch("P5", "§3, \"C5\", Totals", "Recommended point 5 (its words \"in these runs\", and its two facts, recomputed)", (i3, i4),
   "the accounting with equality in all; the bound (a) never with equality;",
   "in these runs the accounting with equality in all and the bound (a) never with equality (facts about this sample: by the report of the referee of C5, equality in (a) holds for every decoration on Z_3 and for the singles on Z_5 and Z_7, moduli that these runs do not have, and the accounting is strict for its 14-element decoration on Z_165, with K_other = 2343/8192 against Σ N_d = 2344/8192; I recomputed both, `check_c5ref.out`);")
ch("P6", "§1, Statement C5, the definition of X_L", "Recommended point 6 (its words)", (i1, i1a),
   "Put X_L := ∏ over the primes p ≥ 5 of L of (1 + f_p).",
   "Put X_L := ∏ over the primes p ≥ 5 of L of (1 + f_p) (X_L = 1 when L has no prime ≥ 5).")
# --- the status of C5 ---
ch("T1", "Head, \"Status\"", "The status of C5 (the sentence was true when written)", (0, i1),
   "Its change 3 is an argument of its own, which nobody has refereed; I checked it",
   "Its change 3 is an argument of its own, which nobody had refereed then; I checked it")
ch("T2", "Head, \"Status\"", "The status of C5", (0, i1),
   "That is the reading of the argument's author, not of a referee: C5 is still refereed by nobody.",
   "That is the reading of the argument's author, not of a referee. Since then C5 has been " + S + ".")
ch("T3", "§1, Corollary C3, its head", "The status of C5", (i1, i1a),
   "(the referee's argument, checked by me, refereed by nobody)",
   "(the referee's argument, checked by me; " + S + ")")
ch("T4", "§1, Statement C5, its head", "The status of C5", (i1, i1a),
   "and by exact counts (§3); refereed by nobody.**",
   "and by exact counts (§3); " + S + ".**")
ch("T5", "§5, item 8", "The status of C5", (i5, i6),
   "(added after the report; the referee's argument; refereed by nobody, checked by me alone)",
   "(added after the report; the referee's argument, checked by me; " + S + ")")
ch("T6", "§9, the paragraph on the first referee's change 3", "The status of C5 (the paragraph tells what was done then)", (i9, e1),
   "checked by me and refereed by nobody. Why:",
   "checked by me and refereed by nobody, as it then was (since then C5 has been " + S + "). Why:")
ch("T7", "§9, the same paragraph", "The status of C5", (i9, e1),
   "a reader who does not trust an unrefereed argument loses nothing",
   "a reader who does not trust an argument that was then unrefereed loses nothing")
# --- what its tests add ---
ADD = ("- The referee of C5, by its report (`../report-referee-c5.md`; an evaluator of its own, in integers only; its programs are in `../referee-c5/`): 12,362,736 evaluations of decorations of all shapes on squarefree moduli; in its words, \"They are not all different decorations: the two aimed runs repeat part of the exhaustive ones, and random runs can repeat small exhaustive ones.\" No failure of line 1, of Lemma C at every d > 1, of N_3 = t_3, of (a), of the numbers of (b) by shape, of K_other ≤ U(L′), or of the room of 0.0413 outside (S11). "
       "Its exhaustive ranges: every multiset of 0 to 9 elements on Z_15 (1,307,504), of 0 to 7 on Z_21 (1,184,040), of 0 to 6 on Z_33 (3,262,623), of 0 to 4 on Z_105 (5,563,251), of 0 to 14 on Z_3 (680), of 0 to 12 on Z_5 (6,188), of 0 to 9 on Z_7 (11,440), of 0 to 5 on Z_35 (658,008), of 0 to 3 on Z_55 (30,856), of 0 to 2 on Z_385 (74,691). "
       "Its two aimed runs: every multiset of 1 to 12 elements from the residues 0, 5, 10, 3, 6, 9, 12 on Z_15 (50,387) and of 1 to 10 from 0, 7, 14 and the multiples of 3 on Z_21 (92,377). Its random runs: Z_1155, at most 12 elements (29,347); Z_195 and Z_165, at most 14 (23,559 and 19,295); Z_105, at most 13 (26,504); Z_39, at most 14 (21,986). "
       "Its limits (its section 4): no decoration above 14 elements outside its aimed cases and none above 20; no modulus with a prime above 13; a positive term at a divisor with two primes from 5 on only in its 11 aimed cases (12 decorations of 14 to 20 elements on Z_35 and Z_105, which are not in the total above). I have not rerun its programs.\n")
ch("A1", "§3, \"C5\", after the first referee's count (new item)", "What the tests of the referee of C5 add, by its report", (i3, i4),
   "- The referee's own count, by its report: \"it held on 83,784 decorations of all shapes\". I have not rerun its programs.\n",
   "- The referee's own count, by its report: \"it held on 83,784 decorations of all shapes\". I have not rerun its programs.\n" + ADD)

todo = []
for label, place, why, (a, b), old, new in C:
    n = src.count(old, a, b)
    if n != 1: sys.exit(f"{label}: the old wording occurs {n} times in its place")
    todo.append((src.index(old, a, b), len(old), new))
todo.sort()
for (p, l, _), (q, _, _) in zip(todo, todo[1:]):
    if p + l > q: sys.exit("two changes overlap")
out = src
for pos, l, new in sorted(todo, reverse=True): out = out[:pos] + new + out[pos + l:]
sec = ["", f"**Changes after the referee of C5** (made at {NOW} UTC on 28 November 2026). A fresh instance that had not seen the first referee's report refereed Statement C5 and its proof 2.6 as they stood in `result.final.md` (the copy kept by the author of the briefs; not changed); its report is `../report-referee-c5.md`, its programs are in `../referee-c5/`. Its verdict, in its words: \"C5 (a): holds as written. I found no gap in lines 1 to 4 and no counterexample.\" \"C5 (b): holds as written. The four numbers are right.\" \"C5 (c): holds, given C2 (c) for shape (S11), which I did not referee.\" \"C3 and C4 claim no more than is proved when C5 stands in for Theorem 2\". It required two changes of wording (Q1, Q2 below, made word for word) and recommended four more points; **it has not read these changes.**",
 "",
 "Of its recommended points 3 to 6 I took all four, after checking each: point 3 (three places that named Theorem 2 alone: P3a, P3b, P3c; by C5 (b) every shape other than (S11), and every modulus prime to 3, is below 0.619553); point 4 (P4, with the line of proof it needs in 2.6, P4b: the division by 3 is the text's §4, and D and D/3 had the same counts in 600 decorations by all signings); point 5 (P5: its two facts recomputed by all signings: K_other = t_3 for every multiset of 1 to 10 elements on Z_3, the singles on Z_5 and Z_7 give X − 1, and its 14-element decoration on Z_165 has 2343/8192 against 2344/8192); point 6 (P6: the empty product). The checks are `check_c5ref.py`, `check_c5ref.out`.",
 "",
 "The status of C5 is changed at every live place that said \"refereed by nobody\" or its like (T1 to T7): the head (twice), C3's head, C5's own head, §5 item 8, and the paragraph of this section on the first referee's change 3. C4's head, 2.6 and section 1a did not say it and are not changed for it. The copies of the earlier wording inside the entries of this section (the \"New\" of entries 1, 6, 10, 20 and of R2b above) are left as they were: they are the record of the earlier rounds. Section 8's list of files is not changed; the new files of this round are `check_c5ref.py`, `check_c5ref.out` and `edit_after_c5_referee.py` (it made these changes and wrote this list from the same strings). Nothing else was changed.",
 ""]
for label, place, why, _, old, new in C:
    if label == "A1":
        sec.append(f"**{label}. {place}.** {why}.\nOld:\n```\n(nothing; added after that item)\n```\nNew:\n```\n{new[len(old):].rstrip()}\n```\n")
    else:
        sec.append(f"**{label}. {place}.** {why}.\nOld:\n```\n{old}\n```\nNew:\n```\n{new}\n```\n")
out = out.rstrip("\n") + "\n" + "\n".join(sec)
open('result.md', 'w').write(out)
print("made:", ", ".join(c[0] for c in C))
