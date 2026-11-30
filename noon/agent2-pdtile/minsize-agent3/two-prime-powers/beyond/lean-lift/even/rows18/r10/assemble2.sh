#!/bin/bash
# puts result.md together after the referees' reports: the parts (changed where marked), the outputs as returned, the new block
cd /home/agent3/lean/lift-check/even/rows18/r10 || exit 1
blk() { echo; echo '```'; cat "$@"; echo '```'; echo; }
bash as-returned-parts/assemble.sh > /dev/null     # writes result.md as returned from the CURRENT parts (same script as returned)
# split the text as assembled by the script as returned and put the new pieces in
awk '/^## 1\. What is claimed/{p=1} /^## 2\. The proofs/{p=2} /^## 3\. The tests/{p=3} /^## 4\. What is used/{p=4} {print > ("piece" p ".tmp")}' p=0 result.md
{
cat piece0.tmp piece1.tmp part1b.md; echo
cat piece2.tmp part2b.md; echo
cat piece3.tmp part3c.md
blk two10.out
echo '**The first referee'"'"'s four multisets, counted by my counter** (`t_row3.py named4`; asserted: the heavy structure, |S′| = 34, 66, 74, 140 and |N′| = 544, 512, 482; the third stands on Z_315 with split level 2):'
echo; echo '```'; grep "^the first referee" t_row3-named4.out; echo '```'; echo
echo '**`t_row3.py`** (the clauses (T1) to (T8); the tables of the kinds `m3`, `deep`, `tree` with their lines on split levels; of `n14` and `exc` the first two lines and the line "other"; the named multisets):'
echo; echo '```'; for f in t_row3-m3-51.out t_row3-deep-52.out t_row3-tree-53.out; do grep -v "Lemma H, signings\|largest Bad outside\|all assertions passed" "$f"; done; for f in t_row3-n14-54.out t_row3-exc-55.out; do head -2 "$f"; grep "^  other" "$f"; done; grep "^2835\|^405" t_row3-named.out; echo '```'; echo
echo "The line \"all assertions passed\" stands in $(grep -l 'all assertions passed' t_row3-m3-51.out t_row3-deep-52.out t_row3-tree-53.out t_row3-n14-54.out t_row3-exc-55.out t_row3-named.out t_row3-named4.out | wc -l) of these 7 outputs (by \`grep\`)."
echo
echo '**`srch3.py`** (`s`: a heavy structure held, annealing on |S′|, under (10,2,2,2,2) on |S′ ∪ N′|, starts from the pairs of vectors with a non-empty two-sided set; `low`, `low2`: B not heavy, annealing on |S′| + |N′|, starts from the kind `n14` and others; the assertions in the first lines; whole outputs. Weak searches: under (10,2,2,2,2) the first stayed at the 420 signings of N′ at 5, and the two others stayed far below the 358 of the built kind `n14`):'
blk srch3-s-61.out srch3-low-62.out srch3-low2-64.out
cat part3d.md
echo
cat piece4.tmp; echo
cat part8.md
} > result.new && mv result.new result.md && rm -f piece0.tmp piece1.tmp piece2.tmp piece3.tmp piece4.tmp
wc -c result.md
