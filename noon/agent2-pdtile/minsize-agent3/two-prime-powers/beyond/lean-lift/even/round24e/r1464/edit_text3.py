"""R1464: third one-off edit of the parts of the text, made after the named pair with 11896 and the multisets with
|III°| = 71376 were counted (named2.py, test_row24-variants2.out): the lemma's number is attained.  To be run AFTER
edit_text2.py.  Every replacement must find its old words exactly once.   usage: edit_text3.py"""
R = {}
R['part0.md'] = [
 ("number **at most 11896** (the third map asks for at most 12173 and names the tree's 11856; **11856 is attained**, by X of 3-split (6,4,4), which is the best multiset's, and by X of 3-split (10,2,2)); so |III°| ≤ 6·11896 = 71376 (Lemma III).",
  "number **at most 11896, and 11896 is attained: it is the largest number of such pairs** (the third map asks for at most 12173 and names the tree's 11856; the trees of classes at 3 alone have 11856; the 40 more come from a full group at 5 on the class of six of X with each of its classes of four); so |III°| ≤ 6·11896 = **71376, which is attained too** (Lemma III; the best multiset has 71136)."),
 ("*Not proved:* the row's exact number (between 493112 and 498442 outside F_0); whether more than 11856 pairs occur (the lemma leaves 40); any trade between S′, III° and N′(B).",
  "*Not proved:* the row's exact number (between 493112 and 498442 outside F_0; Lemma III's number is exact, but the multisets that have 71376 are far from the best count); any trade between S′, III° and N′(B)."),
]
R['part1.md'] = [
 ("**Attained: 11856 pairs** (X of 3-split (6,4,4), the tree's number; part 3), so the largest value of |𝒫(X, Y)| lies between 11856 and 11896; the numbers of the cases",
  "**Attained** (part 3): 11856 pairs by X of 3-split (6,4,4) on a tree of classes at 3 alone (the tree's number; the classes of the best multiset known have it); the numbers of the cases"),
 ("So **|III°| ≤ 6·|𝒫(X, Y)| ≤ 6·11896 = 71376**, and |III°| ≤ 6·(the number of the case of X and Y in Lemma P).",
  "So **|III°| ≤ 6·|𝒫(X, Y)| ≤ 6·11896 = 71376**, and |III°| ≤ 6·(the number of the case of X and Y in Lemma P). **71376 is attained** (Remark L (4)): it is the largest value of the column III outside F_0 and N′ in this row."),
]
R['part6.md'] = [
 ("**The tests are from below**: 11896, 11872, 11844, 11840, 11784 and 9576, 11754 are not met by any count; met exactly are 11856 pairs and the case numbers 11496 and 10600 of (6,6,2).",
  "**The tests are from below but for the lemma's own number**: 11896 pairs and |III°| = 71376 are met (named pairs and built multisets, two arithmetics for the pair), as are 11856 pairs for X of 3-split (6,4,4) and of 3-split (10,2,2) and the case numbers 11496 and 10600 of (6,6,2); 11872, 11844, 11840, 11784 and 9576, 11754 are not met by any count."),
]
R['part6.md'].append(
 ("4. **The sub-cases (6,6,2), (8,4,2), (6,4,4), (9,5)**: (6,6,2) is the only one",
  "4. **The case (6,4,4), which carries the lemma's 11896** (the number is attained, so the question is only whether the count is an upper bound): |Z_II(X)| ≤ 494 is T14's column for II \\ F_0 (I did not read its proof; 494 is met); T_6 ≤ 56 by the two orders of v_6 against j_Y, with (K2) for α_6(v_Y) ≤ 8 when v_Y is above the level of O(X_6). **The sub-cases (6,6,2), (8,4,2), (9,5)**: (6,6,2) is the only one"))
R['part2.md'] = [
 ("The largest number is 11896, the case (6,4,4). *Attained:* part 3 (the pairs with 11856, 11496 and 10600). ∎", "The largest number is 11896, the case (6,4,4). *Attained:* part 3 (the pairs with 11896, 11856, 11496 and 10600). ∎"),
]
R['part7.md'] = [
 ("(1) the exact maximum of |𝒫(X, Y)| (between 11856 and 11896), and so of |III°| (between 71136 and 71376): for (6,4,4) the lemma has 40 more than is attained (T14's 494 where the equal sums give 492); whether X of 3-split (10,2,2) can pass 11856 is open: its trees have 11696, the eight signings of S′(X) ∩ Z_II(X) allow 160 more, and sub-case (a) allows 11872.",
  "(1) Whether X of 3-split (10,2,2) can pass 11856 (the lemma allows 11872 there, in sub-case (a) only; its trees have 11696 and the eight signings of S′(X) ∩ Z_II(X) add 160): not needed, since 11896 is attained in the case (6,4,4); and the exact numbers of the other cases."),
]
R['p3_b.md'] = [
 ("Met exactly: |E| = 384384 (every multiset); 11856 pairs and |III°| = 71136 = 6·11856; the case numbers 11496 and 10600 of (6,6,2). Probed from below only: 11896, 11872, 11844, 11840, 11784 (Lemma P),",
  "Met exactly: |E| = 384384 (every multiset); **11896 pairs and |III°| = 71376 = 6·11896** (Lemma P's and Lemma III's numbers); 11856 pairs for X of 3-split (6,4,4) and of 3-split (10,2,2), and |III°| = 71136 = 6·11856; the case numbers 11496 and 10600 of (6,6,2). Probed from below only: 11872, 11844, 11840, 11784 (Lemma P),"),
]
R['p3_b.md'].append(
 ("A second level of 7 under a class of ten modulo 7 does not exist as a full group with equal sums:",
  "Multisets of twenty-four elements built on the named pair with 11896 pairs (their classes modulo 3 are 3X, 3Y + 1 and four equal elements, which are put in each of the five classes modulo 5 in turn; `named2.py` writes them into `variants2.txt`; output `test_row24-variants2.out`; all assertions of (4) on each); the lines with their pieces:\n\n```\n@@CMD:grep 'bad signings' test_row24-variants2.out | sed 's/^ *//' | cut -c1-230@@\n```\n\nSo |III°| = 71376 = 6·11896 is attained. A second level of 7 under a class of ten modulo 7 does not exist as a full group with equal sums:"))
R['part4.md'] = [
 ("- **The multisets**: the best multiset known is the coordinator's",
  "- **The pair with 11896 pairs and the multisets with |III°| = 71376** are built by me; the device (a full group at 5 on the union of two classes of X, which adds signings of II(X) with unequal class sums) is that of R1264's named pair with its lemma's 3112.\n- **The multisets**: the best multiset known is the coordinator's"),
]
R['p3_a.md'] = [
 ("So **11856 is attained** (the classes X, Y of the best multiset known, and a tree on Z_27), and it is the largest |𝒫| that any run met; the trees with X of 3-split (10,2,2) have 11696, and the largest count met for (10,2,2) is in the table above.",
  "So 11856 is attained by trees of classes at 3 alone (the classes X, Y of the best multiset known, and a tree on Z_27), and it is the largest |𝒫| that any RUN met; the trees with X of 3-split (10,2,2) have 11696. **Named pairs for the lemma's number** (`named2.py`, fourth form; output `named2.out`; the first pair is counted by the vectors of `lib20.py` too): X of 3-split (6,4,4) on Z_135, its class of six three pairs split at level 2 and in three classes modulo 5, its classes of four two and two in the two other classes modulo 5:\n\n```\n@@CMD:grep '|PP| =' named2.out | sed 's/Z_135 X = \\[[0-9, ]*\\] //; s/Z_8505 X = \\[[0-9, ]*\\] //' | cut -c1-330@@\n```\n\n(X = @@CMD:grep -m1 -o 'Z_135 X = \\[[0-9, ]*\\]' named2.out | sed 's/Z_135 X = //'@@ in the first five lines.) **So 11896 is attained**, by a pair that no run of the generators met."),
]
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
