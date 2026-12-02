"""R1464: second one-off edit of the parts of the text: Lemma F with the set M, the case (10,2,2) at 11872 and the lemma
at 11896 (the earlier parts are kept in parts-third/).  Every replacement must find its old words exactly once.
usage: edit_text2.py"""
R = {}
R['part1.md'] = [
 ("|𝒫| ≤ ω·|Z_II(X)| + 20·|L| + |Z_≥(Y)|·|(III(X) \\ F_0(X)) \\ L| + |O(Y)|·α_X(v_Y), where L is the set of the signings of X that have a witness (v, e) with j_X < v < j_Y (a part of Z_III(X), so of III(X) \\ F_0(X)), ω = 20",
  "|𝒫| ≤ ω·|Z_II(X)| + 20·|L| + |Z_≥(Y)|·|M \\ L| + |O(Y)|·α_X(v_Y), where **M** = Z_III(X) ∪ {η ∈ N′(X): η is bad at level v_Y} (a part of III(X) \\ F_0(X)), **L** is the set of the signings of X that have a witness (v, e) with j_X < v < j_Y (a part of Z_III(X)), ω = 20"),
 ("(a class of fourteen and a class of six: at most 11920 pairs)", "(a class of fourteen and a class of six: at most 11896 pairs)"),
 ("Then **|𝒫(X, Y)| ≤ 11920**.", "Then **|𝒫(X, Y)| ≤ 11896**."),
 ("**11920** = 20·428 + 4·840 for (10,2,2); **11896** = 20·494 + 36·56 for (6,4,4);", "**11896** = 20·494 + 36·56 for (6,4,4); **11872** = 20·428 + 4·828 for (10,2,2);"),
 ("by the 3-split of X_10: 840 for (6,2,2) (776 if O(X_6) = ∅; 760 if v_Y = v_6); 800 for (4,4,2); 784 for (5,5) and (4,3,3); 736 for (7,3); 648 for (8,2); 640 for (5,3,2); 536, 520, 496, 416 for (8,1,1), (6,4), (6,3,1), (5,4,1); 16 for (9,1), (7,2,1).",
  "by the 3-split of X_10: 824 for (6,2,2) (760 if O(X_6) = ∅; 744 if v_Y = v_6); 784 for (4,4,2); 768 for (5,5) and (4,3,3); 720 for (7,3); 632 for (8,2); 624 for (5,3,2); 520, 504, 480, 400 for (8,1,1), (6,4), (6,3,1), (5,4,1); 0 for (9,1), (7,2,1)."),
 ("so the largest value of |𝒫(X, Y)| lies between 11856 and 11920;", "so the largest value of |𝒫(X, Y)| lies between 11856 and 11896;"),
 ("So **|III°| ≤ 6·|𝒫(X, Y)| ≤ 6·11920 = 71520**", "So **|III°| ≤ 6·|𝒫(X, Y)| ≤ 6·11896 = 71376**"),
 ("has at most 384384 + 71520 + 11754 + 30928 = 498586 bad signings outside F_0, that is at most 3202742 bad signings of 16777216, 3368 below 3206110.**",
  "has at most 384384 + 71376 + 11754 + 30928 = 498442 bad signings outside F_0, that is at most 3202598 bad signings of 16777216, 3512 below 3206110.**"),
 ("|E| = 384384 (E ⊂ II), |III°| ≤ 71520, |S′| ≤ 11754", "|E| = 384384 (E ⊂ II), |III°| ≤ 71376, |S′| ≤ 11754"),
 ("| Lemma III with Lemma S (1) alone (the two numbers 544 and 2178: the Rules' S′) | 71520 | 13602 | 30928 | 500434 | 1520 |",
  "| Lemma III with Lemma S (1) alone (the two numbers 544 and 2178: the Rules' S′) | 71376 | 13602 | 30928 | 500290 | 1664 |"),
 ("| **the theorem** (Lemma III, Lemma S (2)) | 71520 | 11754 | 30928 | **498586** | 3368 |", "| **the theorem** (Lemma III, Lemma S (2)) | 71376 | 11754 | 30928 | **498442** | 3512 |"),
 ("| B not heavy, with Lemmas III and S (2) | 71520 | 11754 | 17440 | 485098 | 16856 |", "| B not heavy, with Lemmas III and S (2) | 71376 | 11754 | 17440 | 484954 | 17000 |"),
]
R['part2.md'] = [
 ("Type B1 with v > j_X, and type B2 (where v = v_Y > j_X): η is bad at d of level v > j_X and σ(η) ≠ 0: η ∈ III(X) \\ F_0(X). If η ∉ L, then in type B1",
  "Type B1 with v > j_X: η ∈ Z_III(X); type B2 (where v = v_Y > j_X): η ∈ N′(X) is bad at level v_Y. So η ∈ M in both, and M ⊂ III(X) \\ F_0(X) (η is bad at d of level v > j_X, and σ(η) ≠ 0). If η ∉ L, then in type B1"),
 ("T(X) = Σ over η ∈ III(X) \\ F_0(X) of q(η) + 2·α_X(v_Y),", "T(X) = Σ over η ∈ M of q(η) + 2·α_X(v_Y),"),
 ("*The plain count:* q ≤ 20,", "*The plain count:* M ⊂ III(X) \\ F_0(X), q ≤ 20,"),
 ("The largest number is 11920. *Attained:*", "The largest number is 11896, the case (6,4,4). *Attained:*"),
]
R['part2b.md'] = [
 ("|III°| ≤ 71520 (Lemma III), |S′| ≤ 11754 (Lemma S), |N′(B)| ≤ 30928 (Lemma N24): 384384 + 71520 + 11754 + 30928 = 498586 ≤ 501954, and 2704156 + 498586 = 3202742.",
  "|III°| ≤ 71376 (Lemma III), |S′| ≤ 11754 (Lemma S), |N′(B)| ≤ 30928 (Lemma N24): 384384 + 71376 + 11754 + 30928 = 498442 ≤ 501954, and 2704156 + 498442 = 3202598."),
 ("the list of Lemma P with 11920,", "the list of Lemma P with 11896 and 11872,"),
]
R['part4.md'] = [
 ("The witness is what brings the case (10,2,2) from 12016 (every signing of O(X_10) with 20 partners) to 11920 (only those of Z(X_10)); the row closes with either number.",
  "The witness and the set M are what bring the case (10,2,2) from 12016 (every signing of O(X_10) that is bad between j_X and j_Y with 20 partners) to 11872 (20 only for those of Z(X_10), and nothing for a signing that enters no pair); the row closes with either number."),
 ("the sub-cases (a), (b) and the numbers 828 and 840 are this text's.", "the sub-cases (a), (b) and the numbers 828 and 824 are this text's."),
 ("- **The numbers** 11920, 11896, 11840, 11784, 11656, 828, 840, 220, 2656, 56, 2342, 9576, 9024, 11754, 498586, 500434, 500722, 485098: this text's.",
  "- **The numbers** 11896, 11872, 11840, 11784, 11656, 828, 824, 220, 2656, 56, 2342, 9576, 9024, 11754, 498442, 500290, 500722, 484954: this text's."),
 ("**Lemma P: the list for fourteen elements and 11920.**", "**Lemma P: the list for fourteen elements and 11896.**"),
 ("(type B cut into B1 through Z(X) and B2 at the level v_Y, with Fact Q6 for the class of six)", "(type B cut into B1 through Z(X) and B2 at the level v_Y, with Fact Q6 for the class of six; the sets L and M)"),
]
R['part6.md'] = [
 ("(the third map's first item too, and the case that carries 11920). In order:", "(the third map's first item; here it is the second largest case, 11872, 24 below the 11896 of (6,4,4)). In order:"),
 ("with 436 for 428 the case reads 12080, which the row still bears.", "with 436 for 428 the case reads 12032, which the row still bears."),
 ("so that at most o\\* signings of O(X_10) have 20 partners; sub-case (a),", "so that at most o\\* signings of O(X_10) have 20 partners; that a signing of III(X) \\ F_0(X) outside the set M of Lemma F enters no pair of type B, which is what takes the 8·2 of N′(X_10) out of sub-case (b); sub-case (a),"),
 ("11844 is within 76 of 11920 and uses", "11844 is within 52 of 11896 and uses"),
 ("**The tests are from below**: 11920, 11896, 11844, 11840, 11784 and 9576, 11754 are not met by any count;", "**The tests are from below**: 11896, 11872, 11844, 11840, 11784 and 9576, 11754 are not met by any count;"),
]
R['part7.md'] = [
 ("The count through Z(X_10) (W18's Lemma 2 (b)) came second: 11920; the third form of the program asserts it.",
  "The count through Z(X_10) (W18's Lemma 2 (b)) came second: 11920; the third form of the program asserts it. The set M of Lemma F came third: 11872 for the case, so that the lemma's number is the 11896 of (6,4,4); the fourth form asserts it."),
 ("(1) the exact maximum of |𝒫(X, Y)| (between 11856 and 11920), and so of |III°| (between 71136 and 71520): whether X of 3-split (10,2,2) can pass 11856 is open; the slack of the lemma there is the eight signings of S′(X) ∩ Z_II(X), the two of N′(X_10), and four times 80 for the order of the levels; for (6,4,4) it is 40 (T14's 494 where the equal sums give 492).",
  "(1) the exact maximum of |𝒫(X, Y)| (between 11856 and 11896), and so of |III°| (between 71136 and 71376): for (6,4,4) the lemma has 40 more than is attained (T14's 494 where the equal sums give 492); whether X of 3-split (10,2,2) can pass 11856 is open: its trees have 11696, the eight signings of S′(X) ∩ Z_II(X) allow 160 more, and sub-case (a) allows 11872."),
 ("between @@LOWOUT@@ and 498586 outside F_0.", "between @@LOWOUT@@ and 498442 outside F_0."),
]
R['p3_a.md'] = [
 ("Every assertion of the third form is at least as strong as the like assertion of the first, but for (9,5) with v_5 = v_Y.",
  "The fourth form has the frame of Lemma F as it stands, with the set M = Z_III(X) ∪ {signings of N′(X) bad at level v_Y} in the place of all of III(X) \\ F_0 (the part of III with M is asserted to be at most the part of the third form), T_10 with 828 and 824, the case (10,2,2) at 11872 and **|𝒫| ≤ 11896**; its outputs say \"fourth form\" in their first line. Every assertion of a later form is at least as strong as the like assertion of an earlier one, but for (9,5) with v_5 = v_Y."),
 ("By case, for the runs of the third form", "By case, for the runs of the fourth form"),
 ("asserts 828, 840, 11920, 11896 and Fact II14's 1848 and 2342;", "asserts 828, 824, 11872, 11896 and Fact II14's 1848 and 2342;"),
 ("three forms of my program, kept as `t_pairs24.first-form.py`, `t_pairs24.second-form.py`, `t_pairs24.py`).", "four forms of my program, kept as `t_pairs24.first-form.py`, `t_pairs24.second-form.py`, `t_pairs24.third-form.py`, `t_pairs24.py`)."),
 ("(`t_pairs24.py 0 0 named`, third form; output `t_pairs24-named-3.out`; the first form gave the same counts, `t_pairs24-named.out`)", "(`t_pairs24.py 0 0 named`, fourth form; output `t_pairs24-named-4.out`; the first and third forms gave the same counts, `t_pairs24-named.out`, `t_pairs24-named-3.out`)"),
 ("@@CMD:sed -n '1,6p' t_pairs24-named-3.out@@", "@@CMD:sed -n '1,6p' t_pairs24-named-4.out@@"),
 ("In all: @@TOTAL12@@ pairs (X, Y) with the first and second forms and @@TOTAL3@@ with the third.", "In all: @@TOTAL12@@ pairs (X, Y) with the first and second forms, @@TOTAL3@@ with the third and @@TOTAL4@@ with the fourth."),
]
R['p3_b.md'] = [
 ("≤ 6·|𝒫| ≤ 6·11920, and all assertions of (1) for (X, Y)", "≤ 6·|𝒫| ≤ 6·11896, and all assertions of (1) for (X, Y), fourth form"),
 ("and the theorem's 498586.", "and the theorem's 498442."),
 ("Probed from below only: 11920, 11896, 11844, 11840, 11784 (Lemma P), 9576 and 11754 (Lemma S), 498586 (the theorem);", "Probed from below only: 11896, 11872, 11844, 11840, 11784 (Lemma P), 9576 and 11754 (Lemma S), 498442 (the theorem);"),
 ("; T14's 614 and W18's 580 are not needed to be met. ", ". "),
]
import subprocess
OUT = {}; BADS = []
for name, reps in R.items():
    s = open(name).read()
    for old, new in reps:
        if s.count(old) != 1: BADS.append((name, s.count(old), old[:90]))
        s = s.replace(old, new)
    OUT[name] = s
    print(name, len(reps), 'replacements made')
assert not BADS, BADS
for name, s in OUT.items(): open(name, "w").write(s)
# the paragraph of the case (10,2,2) in part2.md: lines 29 to 32 are replaced by the four lines of p1022.txt
lines = open('part2.md').read().split('\n'); new = open('p1022.txt').read().rstrip('\n').split('\n')
assert lines[28].startswith('- *(10,2,2), classes') and lines[31].startswith('  So T_10') and len(new) == 4
lines[28:32] = new
open('part2.md', 'w').write('\n'.join(lines)); print('part2.md: the paragraph of (10,2,2) replaced')
