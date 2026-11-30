#!/bin/bash
# puts result.md together from the parts and the outputs (no Python)
cd /home/agent3/lean/lift-check/even/rows18/r10 || exit 1
blk() { echo; echo '```'; cat "$@"; echo '```'; echo; }
{
cat part0.md; echo
cat part1.md; echo
cat part2.md; echo
cat part3a.md
echo
echo '**`hcases.py`** (the finite enumerations of the proofs; no multisets; its output, with five long phrases shortened by `sed`: "all even", "odd entry, no short pair", "one-sided", "two-sided", "so"; the file `hcases.out` has the lines whole):'
echo; echo '```'; sed -e 's/vectors with all entries even: /all even: /; s/vectors with an odd entry and no even and odd entries of sum <= 5: /odd entry, no short pair: /; s/largest one-sided bound for W°(A): /one-sided: /; s/largest two-sided bound min(W°(A), W°(A.)) over the pairs (k_Z, k_Y) allowed by Lemma H: /two-sided: /; s/with the 2 signings of fourteen equal signs: /so /' hcases.out; echo '```'; echo
echo '**`t_small.py`** (Fact O; Fact E14; Statement O10⁺; the outputs of the three runs, without the second line of the second, which lists the multisets by modulus):'
echo; echo '```'; cat t_small-fo-1.out; head -1 t_small-e14-1.out; cat t_small-o10-1.out; echo '```'; echo
echo '**`t_h.py`** (Lemma H on the fourteen elements alone: a heavy structure at level 1 or 2 of 5, four elements removed, deeper digits of 5 and residues modulo 7, 49, 11, 13, random, by pairs, or aligned as the exceptions need; the output of the final run, its first line cut before the list of moduli, and the head of an earlier run, which asserted 16 in place of 8 for the vector (10; 2,2,0,0) and passed):'
echo; echo '```'; head -1 t_h-3.out | cut -d';' -f1; tail -n +2 t_h-3.out; echo "earlier: $(head -1 t_h-2.out | cut -d';' -f1)"; echo '```'; echo
echo '**`t_row2.py`** (the clauses (T1) to (T7) of the table on built multisets with the first split (10,4,4); kinds: `m3` = moduli 3·m with m a product of 5 or 25, 7 or 49, 11, 13, the residues modulo 5 by one of the five heavy structures or random, dealt by pairs or singly, in a third of the cases with a class of four inside one class modulo 5; `exc` = the six exceptional vectors of Lemma H (b), (c), built as the proof says, with one residue changed in three cases of ten; `tree` = moduli with 9, 27, 81, the class of ten with the 3-tree of the best multiset known or pairs or random; `n14` = C ∪ Y with many signings of N′ at 7·5 and 11·5 and N_5 empty, T14'"'"'s multiset of its Remark N14′ among them; `named` = the third referee'"'"'s best multiset and T18'"'"'s). Of the runs with the final assertions: the tables of `m3` and `tree` with the best multiset of `tree`; of `exc` and `n14` the first two lines, and of `n14` the line "other" (the files have the rest, among it the line "Lemma H, signings of N'"'"'(A) without fourteen equal signs, largest number met by …" of every run):'
echo; echo '```'; grep -v "Lemma H, signings\|largest Bad outside\|all assertions passed" t_row2-m3-41.out; grep -v "Lemma H, signings\|all assertions passed" t_row2-tree-43.out; head -2 t_row2-exc-42.out; head -2 t_row2-n14-44.out; grep "^  other" t_row2-n14-44.out; echo '```'; echo
echo "The line \"all assertions passed\" stands in $(grep -l 'all assertions passed' t_row2-m3-41.out t_row2-exc-42.out t_row2-tree-43.out t_row2-n14-44.out t_row2-named-final.out | wc -l) of these 5 outputs (by \`grep\`; \`t_row2.py named\` is the third referee's multiset with 57558 and T18's with 57524, whose pieces are in the output of \`z15x.py\` below)."
echo
echo 'Earlier runs, all passed: four runs of `t_row2.py` made before the last two constants were sharpened (they asserted 140 in place of 130 for (8,4,2,2,2), or 16 in place of 8 for the vector (10; 2,2,0,0), or both), and three runs of the first version `t_row.py`, which asserted Lemma H for the first two structures only, |S′| + |N′| ≤ 654 and Bad \ F_0 ≤ 8982:'
echo; echo '```'; for f in t_row2-m3-31.out t_row2-exc-32.out t_row2-tree-33.out t_row2-n14-34.out t_row-m3-11.out t_row-tree-12.out t_row-n14-13.out; do echo "$f: $(head -1 "$f" | sed 's/ (.*//'); $(sed -n 2p "$f" | sed 's/;.*//'); $(grep -c 'all assertions passed' "$f") line \"all assertions passed\""; done; echo '```'; echo
echo '**`z15x.py`** ((i) Lemma W (2), Lemma S and |S′| + |N′| ≤ 634 asserted on every multiset of Z_15 with classes (10,4,4) modulo 3, by the formulas of `z15.py`, whose own output `z15.out` lists the best matrices; (ii) the formulas against exact counts; (iii) the two counters; its whole output):'
blk z15x.out
echo '**`srchS.py`** (a search AGAINST Lemma S under the two structures on which "closed" hangs: annealing on |S′| itself on Z_105 and Z_1155 with the structure modulo 5 held; Lemma S asserted for every count. A weak search: it met 32 and 48, where the built tests met 32 and 66. Its whole output):'
blk srchS-1.out
echo '**The searches** (`srch10.py`: annealing with the first split held on moduli n = 3·m, m prime to 3, where III is empty and the count is 48620 + 6960 + |S′ ∪ N′|; moves on one prime-power component of one element or of two equal elements, exchanges; starts from the best structures of the run over Z_15 and from pairs; `srch10b.py`: the same on whole moduli with 9, 27, 81, the 3-tree started at that of the best multiset known in seven starts of ten. Every count exact; the best of every modulus recounted by `lib18.count` and by the third referee'"'"'s `rcount.Counter`: equal, asserted. The lines of `srch10.py` print "at most 654", the number of Remark R′ (1), which was my bound when the program was written; Theorem R has 634). **Nothing above 57558 was met.** The first and last lines of the three outputs, and the best line of the first and of the third:'
echo; echo '```'; for f in srch10-21.out srch10-22.out srch10b-23.out; do grep -h "^seed" "$f"; grep -h "LARGEST" "$f"; done; echo "the best line of the first search:"; grep -m1 "Z_105" srch10-21.out; echo "the best line of the search on whole moduli:"; grep "^  Z_" srch10b-23.out | sort -t" " -k5,5nr | head -1; echo '```'; echo
cat part3z.md
echo
cat part4.md; echo
cat part5.md; echo
cat part6.md; echo
cat part7.md
} > result.md
wc -c result.md
