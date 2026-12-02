"""R1464: one-off edit of the parts of the text after the count of the case (10,2,2) was sharpened (12016 -> 11920):
every replacement must find its old words exactly once.  usage: edit_text.py"""
R = {}
R['part1.md'] = [
 ("where L is the set of the signings of III(X) \\ F_0(X) that are bad at some level v with j_X < v < j_Y, ω = 20",
  "where L is the set of the signings of X that have a witness (v, e) with j_X < v < j_Y (a part of Z_III(X), so of III(X) \\ F_0(X)), ω = 20"),
 ("*Given: Lemma F; Fact II14; T14's Theorem A14 with its table and Lemma N14 (34); W18's Lemma 1 and Lemma 3;",
  "*Given: Lemma F; Fact II14; T14's Theorem A14 with its table and Lemma N14 (34); W18's Lemma 1, Lemma 2 (b) and Lemma 3;"),
 ("Then **|𝒫(X, Y)| ≤ 12016**.", "Then **|𝒫(X, Y)| ≤ 11920**."),
 ("**12016** = 20·428 + 4·864 for (10,2,2)", "**11920** = 20·428 + 4·840 for (10,2,2)"),
 ("where T_10 ≤ 852 if v_Y ≤ j_10 (j_10 the split level of X_10, ∞ included), and for v_Y > j_10 at most, by the 3-split of X_10: 864 for (6,2,2) (800 if O(X_6) = ∅; 784 if v_Y = v_6); 824 for (4,4,2); 808 for (5,5) and (4,3,3); 760 for (7,3); 672 for (8,2); 664 for (5,3,2); 560, 544, 520, 440 for (8,1,1), (6,4), (6,3,1), (5,4,1); 40 for (9,1), (7,2,1).",
  "where T_10 ≤ 828 if v_Y ≤ j_10 (j_10 the split level of X_10, ∞ included), and for v_Y > j_10 at most, by the 3-split of X_10: 840 for (6,2,2) (776 if O(X_6) = ∅; 760 if v_Y = v_6); 800 for (4,4,2); 784 for (5,5) and (4,3,3); 736 for (7,3); 648 for (8,2); 640 for (5,3,2); 536, 520, 496, 416 for (8,1,1), (6,4), (6,3,1), (5,4,1); 16 for (9,1), (7,2,1)."),
 ("so the largest value of |𝒫(X, Y)| lies between 11856 and 12016;", "so the largest value of |𝒫(X, Y)| lies between 11856 and 11920;"),
 ("*Not proved:* that 12016 or any number above 11856 occurs; I met none.", "@@NOTPROVED@@"),
 ("So **|III°| ≤ 6·|𝒫(X, Y)| ≤ 6·12016 = 72096**", "So **|III°| ≤ 6·|𝒫(X, Y)| ≤ 6·11920 = 71520**"),
 ("has at most 384384 + 72096 + 11754 + 30928 = 499162 bad signings outside F_0, that is at most 3203318 bad signings of 16777216, 2792 below 3206110.**",
  "has at most 384384 + 71520 + 11754 + 30928 = 498586 bad signings outside F_0, that is at most 3202742 bad signings of 16777216, 3368 below 3206110.**"),
 ("|E| = 384384 (E ⊂ II), |III°| ≤ 72096, |S′| ≤ 11754", "|E| = 384384 (E ⊂ II), |III°| ≤ 71520, |S′| ≤ 11754"),
 ("| Lemma III with Lemma S (1) alone (the two numbers 544 and 2178: the Rules' S′) | 72096 | 13602 | 30928 | 501010 | 944 |",
  "| Lemma III with Lemma S (1) alone (the two numbers 544 and 2178: the Rules' S′) | 71520 | 13602 | 30928 | 500434 | 1520 |"),
 ("| **the theorem** (Lemma III, Lemma S (2)) | 72096 | 11754 | 30928 | **499162** | 2792 |", "| **the theorem** (Lemma III, Lemma S (2)) | 71520 | 11754 | 30928 | **498586** | 3368 |"),
 ("| B not heavy, with Lemmas III and S (2) | 72096 | 11754 | 17440 | 485674 | 16280 |", "| B not heavy, with Lemmas III and S (2) | 71520 | 11754 | 17440 | 485098 | 16856 |"),
 ("**Lemma 1** (a signing of Z(C) with witness (v, e) is outside F_0(C);", "**Lemma 2 (b)** in this form: if C has three classes K, D, D′ at its split level, D and D′ of two elements each, and c ∈ Z_III(C) has the witness (v, e), then c|K ∈ Z(K) with the same witness; **Lemma 1** (a signing of Z(C) with witness (v, e) is outside F_0(C);"),
]
R['part2.md'] = [
 ("Type B1 with v > j_X, and type B2 (where v = v_Y > j_X): η is bad at d of level v > j_X and σ(η) ≠ 0: η ∈ III(X) \\ F_0(X); if η ∉ L, every such v is at least j_Y (v > j_X and not j_X < v < j_Y), so κ ∈ Z_≥(Y): at most |Z_≥(Y)| partners; if η ∈ L, at most 20. ∎",
  "Type B1 with v > j_X, and type B2 (where v = v_Y > j_X): η is bad at d of level v > j_X and σ(η) ≠ 0: η ∈ III(X) \\ F_0(X). If η ∉ L, then in type B1 the level v of the witness is at least j_Y (it is above j_X and not in (j_X, j_Y)), and in type B2 v = v_Y ≥ j_Y: so κ ∈ Z_≥(Y), at most |Z_≥(Y)| partners; if η ∈ L, at most 20. ∎"),
 ("where q(η) = 20 if η is bad at some level v with j_X < v < j_Y, and q(η) = 8 otherwise.", "where q(η) = 20 if η ∈ L (η has a witness of a level v with j_X < v < j_Y), and q(η) = 8 otherwise."),
 ("So T(X) ≤ 4·T_10, T_10 = Σ over η_10 ∈ O(X_10) of q_10(η_10) + 2·α_10(v_Y), q_10 = 20 if η_10 is bad at some level v with j_X < v < j_Y, and 8 otherwise. |O(X_10)| ≤ 40 (b(10) − 252); a signing of O(X_10) that is bad at a level below j_10 is bad at e (P1) and lies in N′(X_10), which has at most 2 signings (Lemma N); every other signing of O(X_10) lies in O\\*(X_10).",
  "If η ∈ L has the witness (v, e), j_X < v < j_Y, then η_10 ∈ Z(X_10) with the same witness (W18's Lemma 2 (b)), so v ≥ j_10 and η_10 ∈ O\\*(X_10) (W18's Lemma 1 for X_10). So T(X) ≤ 4·T_10, T_10 = Σ over η_10 ∈ O(X_10) of q_10(η_10) + 2·α_10(v_Y), q_10 = 20 if η_10 has, as a signing of X_10, a witness of a level v with j_10 ≤ v < j_Y, and 8 otherwise. |O(X_10)| ≤ 40 (b(10) − 252); O(X_10) ⊂ O\\*(X_10) ∪ N′(X_10) (a signing that is bad only at levels below j_10 is bad at e, (P1)), and |N′(X_10)| ≤ 2 (Lemma N): so |O(X_10)| ≤ o\\* + 2, and at most o\\* signings have q_10 = 20."),
 ("  (a) *v_Y ≤ j_10* (j_10 = ∞ included). A level v < j_Y is below j_10 (j_Y ≤ v_Y ≤ j_10), so q_10 = 20 only on N′(X_10): Σ q_10 ≤ 8·40 + 12·2 = 344. α_10(v_Y) ≤ 252 + 2 if v_Y < j_10, and ≤ a_II ≤ 140 if v_Y = j_10 (Lemma L10). T_10 ≤ 344 + 508 = 852.",
  "  (a) *v_Y ≤ j_10* (j_10 = ∞ included). No level v has j_10 ≤ v < j_Y (j_Y ≤ v_Y ≤ j_10), so q_10 = 8 throughout: Σ q_10 ≤ 8·40 = 320. α_10(v_Y) ≤ 252 + 2 if v_Y < j_10, and ≤ a_II ≤ 140 if v_Y = j_10 (Lemma L10). T_10 ≤ 320 + 508 = 828."),
 ("  (b) *v_Y > j_10.* α_10(v_Y) ≤ m (Lemma L10), and Σ q_10 ≤ 20·|O(X_10)| ≤ 20·min(40, o\\* + 2). So T_10 ≤ 20·18 + 312 = 672 for (8,2); 20·14 + 264 = 544 for (6,4); 20·34 + 128 = 808 for (5,5); 560, 520, 440 for (8,1,1), (6,3,1), (5,4,1) and 40 for (9,1), (7,2,1) (m = 0); 20·30 + 64 = 664 for (5,3,2); 20·34 + 144 = 824 for (4,4,2); 20·38 + 48 = 808 for (4,3,3).",
  "  (b) *v_Y > j_10.* α_10(v_Y) ≤ m (Lemma L10), and Σ q_10 ≤ 20·o\\* + 8·2. So T_10 ≤ 320 + 16 + 312 = 648 for (8,2); 240 + 16 + 264 = 520 for (6,4); 640 + 16 + 128 = 784 for (5,5); 536, 496, 416 for (8,1,1), (6,3,1), (5,4,1) and 16 for (9,1), (7,2,1) (m = 0); 560 + 16 + 64 = 640 for (5,3,2); 640 + 16 + 144 = 800 for (4,4,2); 720 + 16 + 48 = 784 for (4,3,3)."),
 ("If v_Y ≠ j_3, α_10(v_Y) = 0 and T_10 ≤ 20·38 = 760. If v_Y = j_3, a signing of O(X_10) is bad at a level below j_Y ≤ v_Y = j_3 only at a level below j_10, so only if it lies in N′(X_10): Σ q_10 ≤ 344 as in (a), and T_10 ≤ 344 + 2·56 = 456.",
  "If v_Y ≠ j_3, α_10(v_Y) = 0 and T_10 ≤ 20·36 + 16 = 736. If v_Y = j_3, every witness of a signing of X_10 has the level j_3 = v_Y ≥ j_Y, so q_10 = 8 throughout: T_10 ≤ 8·38 + 2·56 = 416."),
 ("If O(X_6) = ∅: R_8 = ∅, Σ q_10 ≤ 20·32, α_10(v_Y) ≤ max(80, 48): T_10 ≤ 640 + 160 = 800. If O(X_6) ≠ ∅ and v_Y < j_6: α_10(v_Y) ≤ 80; a signing of R_8 that is not in N′(X_10) is bad from j_X on only at level v_6 > v_Y ≥ j_Y, so q_10 = 8: Σ q_10 ≤ 20·30 + 8·8 + 20·2 = 704: T_10 ≤ 864. If v_Y ≥ j_6 and v_Y ≠ v_6: α_10(v_Y) ≤ 32, Σ q_10 ≤ 20·40: T_10 ≤ 864. If v_Y = v_6: α_10(v_Y) ≤ 40, and R_8 has q_10 = 8 outside N′(X_10) (v_6 = v_Y ≥ j_Y): T_10 ≤ 704 + 80 = 784.",
  "If O(X_6) = ∅: R_8 = ∅, Σ q_10 ≤ 20·30 + 8·2, α_10(v_Y) ≤ max(80, 48): T_10 ≤ 616 + 160 = 776. If O(X_6) ≠ ∅ and v_Y < j_6: α_10(v_Y) ≤ 80; a signing of R_8 has its witnesses at level v_6 > v_Y ≥ j_Y, so q_10 = 8: Σ q_10 ≤ 20·30 + 8·8 + 8·2 = 680: T_10 ≤ 840. If v_Y ≥ j_6 and v_Y ≠ v_6: α_10(v_Y) ≤ 32, Σ q_10 ≤ 20·38 + 8·2 = 776: T_10 ≤ 840. If v_Y = v_6: α_10(v_Y) ≤ 40, and R_8 has q_10 = 8 (v_6 = v_Y ≥ j_Y): T_10 ≤ 680 + 80 = 760."),
 ("  So T_10 ≤ 864 and |𝒫| ≤ 20·428 + 4·864 = **12016**.", "  So T_10 ≤ 840 and |𝒫| ≤ 20·428 + 4·840 = **11920**. (With T14's 436 in the place of W18's 428 this reads 12080; with q_10 = 20 for every signing of O(X_10) that is bad at a level in (j_X, j_Y), the count of the first runs of the tests, it reads 12016.)"),
 ("The largest number is 12016. *Attained:*", "The largest number is 11920. *Attained:*"),
]
R['part2b.md'] = [
 ("|III°| ≤ 72096 (Lemma III), |S′| ≤ 11754 (Lemma S), |N′(B)| ≤ 30928 (Lemma N24): 384384 + 72096 + 11754 + 30928 = 499162 ≤ 501954, and 2704156 + 499162 = 3203318.",
  "|III°| ≤ 71520 (Lemma III), |S′| ≤ 11754 (Lemma S), |N′(B)| ≤ 30928 (Lemma N24): 384384 + 71520 + 11754 + 30928 = 498586 ≤ 501954, and 2704156 + 498586 = 3202742."),
 ("the list of Lemma P with 12016,", "the list of Lemma P with 11920,"),
]
R['part4.md'] = [
 ("| Lemma 1 (the frame of Z(C)), Lemma 3 (fourteen elements: 570, 580, \\|E(D)\\| ≤ 420, \\|Y(D)\\| ≤ 8) | W18 (`round22/w18/result.final.md`) | both statements, and the first lines of the proof of Lemma 3; not the injectivity argument |",
  "| Lemma 1 (the frame of Z(C)), Lemma 2 (b) (the descent to the large class), Lemma 3 (fourteen elements: 570, 580, \\|E(D)\\| ≤ 420, \\|Y(D)\\| ≤ 8) | W18 (`round22/w18/result.final.md`) | the three statements and the proofs of Lemma 2 and Lemma 3 |"),
 ("If Z(X) is replaced by the set \"bad at 3^v·e and not at e\" the case (10,2,2) reads 20·436 + 3456 = 12176, three above what the row can bear with the Rules' S′: so the witness is what makes (C2b) close without Lemma S (2).",
  "The witness is what brings the case (10,2,2) from 12016 (every signing of O(X_10) with 20 partners) to 11920 (only those of Z(X_10)); the row closes with either number."),
 ("the sub-cases (a), (b) and the numbers 852 and 864 are this text's.", "the sub-cases (a), (b) and the numbers 828 and 840 are this text's."),
 ("- **The numbers** 12016, 11896, 11840, 11784, 11656, 852, 864, 220, 2656, 56, 2342, 9576, 9024, 11754, 499162, 501010, 500722, 485674: this text's.",
  "- **The numbers** 11920, 11896, 11840, 11784, 11656, 828, 840, 220, 2656, 56, 2342, 9576, 9024, 11754, 498586, 500434, 500722, 485098: this text's."),
]
R['part6.md'] = [
 ("(the third map's first item too, and the case that carries 12016). In order: (i) that |Z_II(X)| ≤ 428 is what W18's Lemma 3 gives (I read it off its statement: Z_II(D) ⊂ E(D) ∪ Y(D)); with 436 for 428 the case reads 12176 and the row would need Lemma S (2). (ii) Sub-case (a), v_Y ≤ j_10: that a signing of O(X_10) which is bad at a level below j_Y lies in N′(X_10); the number 254 for α_10(v_Y) when v_Y < j_10 and R1066's a_II when v_Y = j_10.",
  "(the third map's first item too, and the case that carries 11920). In order: (i) that |Z_II(X)| ≤ 428 is what W18's Lemma 3 gives (I read it off its statement and proof: Z_II(D) ⊂ E(D) ∪ Y(D)); with 436 for 428 the case reads 12080, which the row still bears. (ii) The descent: that a signing of L has its part on X_10 in Z(X_10) with the same witness (W18's Lemma 2 (b), used for a class of ten inside a class of fourteen), so that at most o\\* signings of O(X_10) have 20 partners; sub-case (a), v_Y ≤ j_10: that no witness has a level below j_Y; the number 254 for α_10(v_Y) when v_Y < j_10 and R1066's a_II when v_Y = j_10."),
 ("11844 is within 172 of 12016 and uses", "11844 is within 76 of 11920 and uses"),
 ("**The tests are from below**: 12016, 11896, 11844, 11840, 11784 and 9576, 11754 are not met by any count;", "**The tests are from below**: 11920, 11896, 11844, 11840, 11784 and 9576, 11754 are not met by any count;"),
]
for name, reps in R.items():
    s = open(name).read()
    for old, new in reps:
        assert s.count(old) == 1, (name, s.count(old), old[:80])
        s = s.replace(old, new)
    open(name, 'w').write(s)
    print(name, len(reps), 'replacements made')
