# Puts the text of the role R1086 together: result.md = head + part 0 + parts 1 to 7 (part 3 is made by mkp3.sh from the outputs).
import sys
def rd(f): return open(f).read()
t1 = rd('text-1.md'); t2 = rd('text-2.md')
def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:60])
    return s.replace(old, new)
# credits found after the first draft: Fact W8 is in substance T16's Lemma S8
t1 = rep(t1, "- From R1064 (`round20/r1064/result.final.md`): **Fact K (i), (iii)**",
         "- From T16 (`seventeen/t16/result.final.md`): **Lemma S8** as it stands, of which I use: for eight elements with the 3-split (6,2): |O| ≤ 4 and M ≤ 40; (4,2,2): M ≤ 24; (5,3): M ≤ 6; (6,1,1): |O| + M ≤ 8; (4,3,1): M = 0; (3,3,2): M ≤ 4; (7,1), (4,4), (5,2,1): O = ∅ (M is its name for my w_Y: the number of signings of sum 0 that are bad at some d with 3^(j) | d).\n- From R1064 (`round20/r1064/result.final.md`): **Fact K (i), (iii)**")
t1 = rep(t1, "of its list by the 3-split: \"(6,2): |O(C)| ≤ 4, all at the level of O of the class of six (which is above j_C)\" and \"(6,1,1) … at most 8\" signings of sum 0 bad at some level ≥ j_C). **Lemma L6** is not used as such; in its place:",
         "of its list by the 3-split: \"(6,2): |O(C)| ≤ 4, all at the level of O of the class of six (which is above j_C)\"). **Lemma L6** is not used as such; in its place Fact K and Lemma K6, below.")
t1 = rep(t1, "**2. Fact W8 (eight elements: the signings of sum 0 that are bad at or above the split level).** *Given:",
         "**2. Fact W8 (eight elements: the signings of sum 0 that are bad at or above the split level; in substance T16's Lemma S8, found after I had proved it: part 5).** *Given:")
t1 = rep(t1, "(40, 36 and 24 are attained; for (5,3), (3,3,2), (6,1,1) the largest numbers met are 6, 4, 0, which are R866's numbers for O(Y) ≠ ∅: part 3.)",
         "(40, 36 and 24 are attained; for (5,3), (3,3,2), (6,1,1) the largest numbers met are 6, 4, 0, the numbers of T16's Lemma S8, which is sharper there: part 3. What this fact adds to Lemma S8 are the numbers for (4,4), (7,1), (5,2,1), where S8 says only that O = ∅.)")
t1 = rep(t1, "*Given: Lemma F86; Lemmas L10 and L622; Lemma L8 with its clauses on (6,2) and (6,1,1); Fact W8; Lemma K6.*",
         "*Given: Lemma F86; Lemmas L10 and L622; Lemma L8 with its clause on (6,2); T16's Lemma S8 (the numbers M); Fact W8 for a class of eight without O; Lemma K6.*")
t2 = rep(t2, "and w_Y ≤ 24: by Fact W8 for every 3-split but (4,4), which has O(Y) = ∅, and (6,1,1), where Lemma L8 has at most 8 (Fact W8 alone has 30 there).",
         "and w_Y ≤ 24 by T16's Lemma S8 (M ≤ 24, 6, 8, 0, 4 for (4,2,2), (5,3), (6,1,1), (4,3,1), (3,3,2); the 3-splits (7,1), (4,4), (5,2,1) have O = ∅; Fact W8 alone gives the 24 for every 3-split but (6,1,1), where it has 30).")
t2 = rep(t2, "|O(Y)| ≤ 4, all at one level b > j_Y, ZB_Y(w) ≤ 24 for w ≥ b (Lemma L8 has 16), w_Y ≤ 40.",
         "|O(Y)| ≤ 4, all at one level b > j_Y, ZB_Y(w) ≤ 24 for w ≥ b (Lemma L8 has 16), w_Y ≤ 40 (Lemma S8; Fact W8).")
t2 = rep(t2, "R_8 at v_6 with 24·20: 42000 + 3840. Together **60176**.", "R_8 at v_6 with 24·20: 42000 + 3840. Together **60176**. (The order j_X < a_Y < v_Z < j_6 ≤ v_6 has the same number: 12800 + 2·80·24 + 42000 + 8·24·8.)")
t1 = rep(t1, "@@REMARKV@@", rd("remarkV.md").strip())
t1 = rep(t1, "@@REMARKB@@", rd('remarkB.md').strip())
t1 = rep(t1, "@@III4@@", rd('iii4.md').strip())
t2 = rep(t2, "With n′ = 0 no term of Lemma F86 has a level below j_X in a bracket, and the evaluation gives 60176;", "With n′ = 0 the two brackets of Lemma F86 vanish and α has no n′, and the evaluation gives 60176;")
t2 = rep(t2, "v > j_0 ≥ 0, so v ≥ 1", "v > j_0, so v ≥ 1")
t1 = rep(t1, "**7. Remark V (on fewer \"Given\"; each variant is proved as the theorem is, with the numbers of `sprime86.py` in its second form).**", "**7. Remark V (on fewer \"Given\"; each variant is proved as the theorem is).**")
t1 = rep(t1, "(X ∪ Z inside the class of sixteen)", "(X ∪ Z the class of sixteen)")
th = rd('text-head.md')
th = rep(th, "the statement is given refereed texts only and no hypothesis from round24d.**", "the statement is given statements of final, refereed texts only and no hypothesis from round24d.**")
t5 = rd('text-5.md')
t5 = rep(t5, "Mine: the evaluation, the two numbers, the built triple.", "Mine: the evaluation, the two numbers, the built triple, and the family and the multiset with 60416. (That the tree's number \"is not a bound\" is the map's own word, in its part 2.2; that III° exceeds it in this row is a count of mine.)")
out = th + '\n' + t1 + '\n' + t2 + '\n' + rd('text-3.md') + rd('text-3b.md') + '\n' + rd('text-4.md') + '\n' + t5 + '\n' + rd('text-6.md') + '\n' + rd('text-7.md')
assert '@@' not in out
open('result.md', 'w').write(out)
print('result.md: %d signs, %d lines' % (len(out), out.count('\n')))
