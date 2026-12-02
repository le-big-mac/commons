#!/bin/bash
# last small edits of the parts, after edit_text2.py and edit_text3.py (each must change exactly one line)
set -e
cd /home/agent3/lean/lift-check/even/round24e/r1464/
one() { n=$(grep -c "$2" "$1" || true); [ "$n" = "1" ] || { echo "NOT ONCE ($n): $2 in $1"; exit 1; }; }
one p3_a.md '\*\*The three forms\.\*\*'
sed -i 's/\*\*The three forms\.\*\*/**The four forms.**/' p3_a.md
one p3_a.md 'The third form has L as Lemma F states it'
sed -i 's/The third form has L as Lemma F states it/The third form (the runs `quick-deep`, `deep-31`) has L as Lemma F states it/' p3_a.md
one p3_a.md 'The fourth form has the frame of Lemma F as it stands'
sed -i 's/The fourth form has the frame of Lemma F as it stands/The fourth form (the runs `quick4-deep`, `deep-33`, `climb-73`, `target-13`, `odd-53`, `tree-23`, the named pairs of (2), and the pair tests inside every run of `test_row24.py`) has the frame of Lemma F as it stands/' p3_a.md
one p3_a.md 'By case, for the runs of the fourth form'
sed -i 's/By case, for the runs of the fourth form/By case, for the runs of the fourth form and the named pairs/' p3_a.md
echo 'edit4: four lines changed'
one p3_a.md 'and it is the largest |𝒫| that any RUN met'
sed -i 's/and it is the largest |𝒫| that any RUN met/and it is the largest |𝒫| that the runs of the five generators of `t_pairs24.py` met/' p3_a.md
one p3_a.md 'by a pair that no run of the generators met\.'
sed -i 's/by a pair that no run of the generators met\./by a pair that no run of those generators met. The generator `deep644.py` (written after it: X of 3-split (6,4,4) near that pair; one run of the fourth form, in the table above) has @@DEEP644MAX@@ as its largest |𝒫|./' p3_a.md
one p3_a.md 'split modulo 5 or 7; then a climb)\.$'
sed -i 's/split modulo 5 or 7; then a climb)\.$/split modulo 5 or 7; then a climb). A sixth generator stands in a program of its own, `deep644.py` (written last, for the case that carries the lemma: X of 3-split (6,4,4), the three pairs of X_6 mostly in three classes modulo 5 and the two classes of four two and two in the two other classes, as in the named pair with 11896 of (2); then a climb; every assertion of the fourth form on each pair)./' p3_a.md
one short3.md 'The largest |𝒫| met in any run is 11856\.'
sed -i 's/The largest |𝒫| met in any run is 11856\./The largest |𝒫| met by the runs of the five generators of `t_pairs24.py` is 11856; the run of `deep644.py` (X of 3-split (6,4,4) near the named pair of the next item) has @@DEEP644MAX@@./' short3.md
echo 'edit4: eight lines changed'
one p3_a.md 'copied unchanged from `round22/r1264/`). Its output:'
sed -i 's|copied unchanged from `round22/r1264/`). Its output:|copied unchanged from `round22/r1264/`; `rl24.first-form.py` is my library as the runs of the first and second forms had it, the present form adds the sets of the signings with a witness of each level). Its output:|' p3_a.md
echo 'edit4: nine lines changed'
one p3_a.md '|Z_≥(Y)|·|(III(X) \\ F_0) \\ L| + |O(Y)|·α_X(v_Y) in (C2b);'
sed -i 's/|Z_≥(Y)|·|(III(X) \\ F_0) \\ L| + |O(Y)|·α_X(v_Y) in (C2b);/|Z_≥(Y)|·|M \\ L| + |O(Y)|·α_X(v_Y) in (C2b) (the first three forms have all of III(X) \\ F_0 in the place of M, and the first a larger set in the place of L: below);/' p3_a.md
echo 'edit4: ten lines changed'
