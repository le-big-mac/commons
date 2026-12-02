#!/bin/bash
# R1266: part 3 of the text, put together from the outputs of the runs (no number of a run is typed)
cd /home/agent3/lean/lift-check/even/round24e/r1266/
blk() { echo; echo '```'; cat "$@"; echo '```'; echo; }
echo "## 3. The tests"
echo
echo "Every count is exact, from the definition, over all signings of the multisets named (4096 for twelve elements, 64 for six, 32 for five, 262144 for eighteen, 16777216 for twenty-four; for multisets of pairs the 531441 rows of pair sums with their weights). Programs, all in my folder; each run through the wrapper, one process at a time, none above fifteen minutes. The error file of every run is empty (the line at the end of this part is by command). The numbers of multisets below are those of the output lines, not typed."
echo
echo "**(1) The evaluation of Lemma III1266** (\`iii1266.py\`: the three bounds of Lemma F12 with the numbers of Lemma L12, over all orders of the levels; it ASSERTS the last line):"
blk iii1266.out
echo "**(2) Lemma L12 and Fact 5, against exact counts** (\`t_l12.py\`; for every multiset of twelve elements: the 3-split, n′, α(v) at every level, O\\* with μ; it ASSERTS, for each multiset, n′ ≤ 8, α(v) ≤ 924 + n′ below j_X, |O\\*| ≤ o\\*, α(j_X) ≤ a_II, α(v) ≤ m_X above j_X, and every clause of (2), (3), (4); the columns show the largest values met beside the bounds). The two largest runs whole, and the first line of each other run:"
blk l12-tree243.out l12-tree2835.out
echo '```'
for f in l12-pairs243.out l12-tree405.out l12-tree945.out l12-free27.out l12-free45.out l12-free315.out l12-free9.out; do head -1 $f; done
echo '```'
echo
echo "Fact 5 (R1264's; the output lines call it Fact L5, my first name for it, given before I found it in R1264), as Lemma L12 (4) uses it, on multisets of five elements (ASSERTED for each: a signing bad at a level ≥ j_T has sum ±3; one such level only; at most 6 signings; only for (3,2) and (3,1,1); a signing bad at a level below j_T has five equal signs):"
blk l5-tree243.out l5-tree945.out
echo "Of Lemma L12, met with equality: |O\\*| = 130 for (4,4,4), 144 for (6,4,2), 48 for (8,4); α(j_X) = 420 for (8,4), 400 for (6,6); α above j_X = 216 for (4,4,4). Not met: 146 for (8,2,2) (144: the two signings of T12's row need N′ of two unions of ten), the numbers of the 3-splits with classes of odd size (met far below), 508 at j_X for three classes (a bound of Fact II12; the largest met is 392), n′ = 8 together with a large O\\*."
echo
echo "**(3) Lemma III1266 through the set 𝒯, against exact counts** (\`t_iii.py\`: |𝒯| from the definition for triples X, Y, Z; it ASSERTS |𝒯| ≤ 64096 for each triple and |𝒯| ≤ 63776 when X is not (4,4,4)). The built triples:"
blk iii-named1215.out
echo "Tree-shaped triples (pairs; then X of single elements, where the 3-splits with odd classes occur), and walks from built triples (one element moved at a time):"
echo '```'
for f in iii-named243.out iii-named8505.out iii-tree81.out iii-tree243.out iii-tree405.out iii-tree2835.out iii-treeodd81.out iii-treeodd243.out iii-treeodd945.out iii-climb243.out iii-climb1215.out iii-climb8505.out iii-climblow1215-0.out iii-climblow1215-1.out iii-climblow1215-2.out; do head -1 $f; tail -2 $f; done
echo '```'
echo
echo "So 64096 is met (X with 3-split (4,4,4)) and nothing above it; (6,4,2) is met at 62976, its number when N′(X) is empty; (8,2,2) is met at 62976, which is 2·400 below its 63776 (the two signings of T12's row (8,2,2) beyond 112 need N′ of two unions of ten elements, and no triple of mine has them); the triples with N′(X) of 8 signings (the kinds lowA, lowB, lowC) stay below: the terms with n′ of the frame are not met in full."
echo
echo "**(3′) Lemma F12 term by term** (\`t_f12.py\`: the sets 𝒯_A, 𝒯_B, 𝒯_C exactly, and the three bounds of the lemma computed from the data of the three multisets; it ASSERTS each of the three inequalities for each triple, and Fact K (i) for Y and Z):"
echo '```'
cat f12-*.out
echo '```'
echo
echo "**(4) The list of Lemma S1266 (c)** (\`ff1266.py\`: all triples of vectors with both unions large; it ASSERTS the bound FF + 20·(x_XY + x_XZ) + 4·(n_XY + n_XZ) + NB(s) ≤ 45378 for each, and that the terms u ≠ u′ of FF are 0). The thirteen heavy lists and the last lines (the 57 lists that are not heavy have at most 27432; they are in \`ff1266.out\`):"
echo '```'
head -15 ff1266.out; tail -3 ff1266.out
echo '```'
echo
echo "**(5) Lemma S1266 and Theorem R1266, against exact counts on multisets of twelve pairs** (\`t_s.py\`; for each multiset it ASSERTS: the cover as an equality of sets, Bad \\ F_0 = E ∪ S′ ∪ III° ∪ N′(B) (the runs on Z_15, Z_105, Z_75, Z_525, Z_1155, Z_2835 and on the named multisets were made with a stronger assertion, that E is also disjoint from the three other pieces; it held on them, but it is no statement of the text and it is false in general: on a modulus with 9 a signing with three equal class sums can also lie in III°; the first run on Z_8505 stopped at it and was made again; the cover is a union, not a partition; the output of that run says how many signings of E lie in another piece); |E| = 392480; the three inequalities of (a); |N′| ≤ 456 for a union that is not large; with two large unions: B one full group at their level, FF on the rows equal to the formula, |S_X| ≤ FF + 20·(x_XY + x_XZ), at most x_A signings of N′(A) outside the five equal sums, n_A at most its list's number, the bound of (c); |S′| ≤ 13120; |III°| ≤ 64096; |N′(B)| at most N24's number of its list, 17440 if not heavy; the total at most 500624)."
echo
echo "All distributions of the twelve pairs over the five classes modulo 5 in which B meets all five classes (the heavy lists), on Z_15, up to the order of the classes and the exchange of Y and Z:"
blk s-all5-heavy.out
echo "Every third of all distributions on Z_15 (those that miss a class included):"
echo '```'
head -5 s-all5-third.out
echo '```'
echo
echo "Random multisets of pairs on other moduli (seven out of ten with a heavy list forced at 5; residues modulo the other prime powers digit by digit, from the whole range or from a pool of one to three; modulo the power of 3 the three classes tree-shaped where 9 divides the modulus):"
echo '```'
for f in s-rand105.out s-rand75.out s-rand525.out s-rand1155.out s-rand8505.out s-rand2835.out; do head -5 $f; done
echo '```'
echo
echo "**(5′) The same assertions on multisets of SINGLE elements** (\`t_s1.py\`: all 2^24 signings of B and all 2^18 of each union; of twenty multisets eleven with both unions forced large by vectors k_X, k_Y, k_Z of any parities, four with one union forced large, five free; classes of odd size occur; the outputs say how many of each kind came):"
echo '```'
cat s1-*.out
echo '```'
echo
echo "**(5″) What Lemma S1266 (b), (c) take from T18, on multisets of eighteen elements** (\`t_n18.py\`: |N′| exactly over all 2^18 signings; it ASSERTS at most 456 for each multiset that is not large, and for a large one the number of its list and at most x_A outside the five equal sums):"
echo '```'
cat n18-*.out
echo '```'
echo
echo "**(6) From below: the row's best structure, with a second level of 5, of 7, with 11, and with single elements.** The best multiset known (the coordinator's, twelve pairs on Z_8505) and its variants as pairs (\`build_v.py\` writes them; \`t_s.py file\` counts them and asserts every clause on them):"
echo '```'
grep -h 'outside F_0:' s-named8505.out s-named42525.out s-named59535.out s-named467775.out
echo '```'
echo
echo "The multiset with 492360 (the first of the three on Z_467775) counted a second time, over all 16777216 signings (\`count467775.py\`, through \`full24.analyse\`; it ASSERTS the count and the four pieces):"
blk count467775.out
echo "With SINGLE elements, over all 16777216 signings (\`single24.py\`, through the first plan's \`full24.analyse\`): the pairs with 492352 as a control, then pairs of Y ∪ Z with two different second digits modulo 25 (single25a, single25b), one element of X moved at 25 (single25c), and elements of two pairs exchanged modulo 7 (single7a inside X, single7b between Y and Z):"
echo '```'
for v in pairs25 single25a single25b single25c single7a single7b; do grep -h -E 'classes modulo 25|outside F_0:' single-$v.out; done
echo '```'
echo
echo "Two walks with single elements from the multiset with 492352 on Z_42525 (\`walk24.py\`, two seeds: one element moved at a time in its second digit modulo 25 or its residue modulo 7; exact counts; a step kept if the count does not fall):"
blk walk24-71.out walk24-72.out
echo "**(7) The sums** (\`chk1266.py\`):"
blk chk1266.out
echo "Error files (by command: the number of bytes of all \`*.err\` together): $(cat *.err | wc -c)."
echo
echo "**Clause by clause: does a program of mine ASSERT it, and is the constant met?** Statement C: asserted on every multiset of (5), (5′), (6) (the cover as an equality of sets; |E| = 392480). Lemma F12: each of its three bounds asserted for each triple (\`t_f12.py\`; how often a bound is met with equality is in its output), and |𝒯| ≤ 64096 (\`t_iii.py\`). Lemma L12: every clause asserted (\`t_l12.py\`); constants met for the 3-splits with even classes as listed in (2), not for those with odd classes. Lemma III1266: the evaluation asserted (\`iii1266.py\`); 64096 met on triples and on multisets; |III°| ≤ 64096 asserted on every multiset of (5), (5′), (6). Lemma S1266 (a): the three inequalities asserted; (b): 456 asserted for every union that is not large (the largest value met is far below it) and in \`t_n18.py\`; 13120 asserted, not met; (c): one full group at one level, FF = the formula, |S_X| ≤ FF + 20·(x_XY + x_XZ), x_A, n_A and the bound of the list asserted; FF = 7200 met with |S′| = 7232; 13072 and 41128 not met. Theorem R1266: the total ≤ 500624 asserted; the largest total met is the 492360 of Remark B. The sums: asserted (\`chk1266.py\`)."
echo
echo "**What the tests do not reach.** The bounds 456 and 13120 (no multiset comes near them); N′(X) of 8 signings together with the top of the frame; the 3-splits of X with classes of odd size near their numbers; the sets T, T′ of a union (10,2,2,2,2) inside a multiset of the row (on eighteen elements alone they occur in \`t_n18.py\` on Z_125, where nothing else can lie outside the five equal sums); moduli with 13 or more; the assertions of Lemma S1266 on single elements on a modulus with 9 (the runs of (5′) have 3 once in the modulus, which is all that S′ and N′(B) depend on; the single elements of (6) on Z_42525 are counted, not held against the lemma)."
echo
echo "**Programs in my folder** (by command): $(ls *.py | grep -v -E '^edit[0-9]+\.py$' | tr '\n' ' '); the run scripts $(ls run*.sh | tr '\n' ' '); the helper edits \`edit1.py\` to \`edit9.py\` (one-off replacements in my own programs, each asserting that its target occurs once); every output is \`NAME.out\` with its \`NAME.err\`."
