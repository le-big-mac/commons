#!/bin/bash
# T22: the block "Runs after the reports" of part 3 (verbatim lines of the outputs, the multisets cut)
cd /home/agent3/lean/lift-check/even/round22/t22/ || exit 1
line() { printf -- '- `%s`: ' "$1"; head -1 "$1" | sed -e 's/ at (.*//' -e 's/, moduli \[[0-9, ]*\]//' -e 's/ (scaled from Z_\([0-9]*\)): \[[0-9, ]*\]/ (scaled from Z_\1)/' -e 's/\.  Largest values met by 3-split (multisets):$/./' | cut -c1-700; }
{
echo '**Runs after the reports** (ADDED AFTER THE REPORTS; one process at a time; the first line of each output as above, and for the runs of `test_l22.py` and of the row (16,4,2) the line of the new assertion too).'
echo
echo '*The pair lemmas, with the mended case function* (`test_pairs22.py`: whether O_K is empty is decided from the count, so each pair is held against the number of its OWN case; for P1010 the case numbers of Remark P1010′ and Lemma M10′, for P146 the top case by Remark P146′; moduli as before, then the extremal class C fixed as before):'
for f in a-p146.out a-p128.out a-p1010.out a-p146-seeded.out a-p128-seeded.out a-p1010-seeded.out; do line $f; done
echo
echo '*A class of ten with the numbers of Lemma M10′* (`test_small22.py 47 40 10`):'
line a-small-10.out
grep '(7,3)\|(5,5)\|(5,3,2)' a-small-10.out | sed -e 's/^ *//' -e 's/^/  - /'
echo
echo '*The rows of two odd classes* (`test_l22.py`, mode pairs, "flat"; l157 and l175 on Z_243, Z_729, Z_405, Z_1215, l193 on Z_243, Z_405, Z_1215; l157 against the case numbers of Remark L157′; every pair of classes also against the number of its case without "N with N", Remark NN):'
for f in a-l157.out a-l175.out a-l193.out; do line $f; grep 'AFTER THE REPORTS' $f | sed -e 's/^ *//' -e 's/^/  - /'; done
echo
echo '*The row (16,4,2)* (`test_rows22.py 51 90 r1642 945 2835 8505`: neighbours of the first referee'"'"'s multiset with 2720 on Z_25515, and pairs from palettes; every multiset over all 4194304 signings):'
line a-rows-1642.out
grep '(16,4,2) with the class of two\|^| (16,4,2)' a-rows-1642.out | sed -e 's/^/  - /'
echo
echo '*The multisets that the referees name, counted by me* (`named_after22.py`; its whole output but for the lists of twenty-two elements, which are in the program):'
grep -v '^no assertion failed' named_after22.out | sed -e 's/^--- /- /' -e 's/^   /  - /'
echo "- $(grep '^no assertion failed' named_after22.out)"
echo
echo '*Remark NN on the second referee'"'"'s two multisets* (`named_nn22.py`):'
sed -e 's/^/- /' named_nn22.out
echo
echo '*The numbers of the statements 16 to 24* (`after22.py numbers`, arithmetic only; its whole output is `after22-numbers.out`):'
grep '^P1010\|^   the row\|^P146\|^L157\|^without\|^os(17)' after22-numbers.out | sed -e 's/; j_C < j_K by the 3-split of C:.*//' -e 's/; then \[.*//' -e 's/; cases of (15,7).*//' -e 's/^ *//' -e 's/^/- /'
} > p3_after.md
wc -l p3_after.md
