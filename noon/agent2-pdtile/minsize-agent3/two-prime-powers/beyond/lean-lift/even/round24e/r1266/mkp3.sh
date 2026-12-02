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
echo "The case letters in this list are the program's and are wider than the cases of the proof: its c includes the cases in which O(Y) or O(Z) is empty, its b includes the case in which only one of them is not empty and its level is below j_X; the cases (a), (b), (c) of the proof suppose both not empty (the first referee's change 6). The table by the six cases is in (8)."
echo
echo "**(2) Lemma L12 and Fact 5, against exact counts** (\`t_l12.py\`; for every multiset of twelve elements: the 3-split, n′, α(v) at every level, O\\* with μ; it ASSERTS, for each multiset, the general clauses and (1) as stated (n′ ≤ 8, α(v) ≤ 924 + n′ below j_X, |O\\*| ≤ o\\*, α(j_X) ≤ a_II, α(v) ≤ m_X above j_X); of (2), (3), (4) the numbers of O\\* by level as stated, and the clauses on α(v) with the levels a_1, v_6, ℓ read off the data of X; the clauses as stated, with the classes formed, were asserted by the first referee's program (this wording is the first referee's, its change 2: my program never forms X_8, X_6, X_5, so it has no O(X_8), c(v), a_1, j_6, v_6, kind (S) or ℓ; for (6,4,2) it asserts the clause on α only from v_6 on and only when some signing of O\\* has μ > j_X, and for (7,5) it reads ℓ off as the level with α > 56; the referee's program found no failure in its counts, and by its report asserted for instance 'opposite signs on P, P′ and part on X_8 bad at level v' 26106 times, 'α(v) ≤ 4·(24 + c(v)) for v ≥ a_1' 13512 times and 'at most 4·c(v)' 15759 times); the columns show the largest values met beside the bounds). The two largest runs whole, and the first line of each other run (in these output lines the words 'every clause ASSERTED' are the program's own and are to be read with the limit just said: the second referee's second report, its section 4):"
blk l12-tree243.out l12-tree2835.out
echo '```'
for f in l12-pairs243.out l12-tree405.out l12-tree945.out l12-free27.out l12-free45.out l12-free315.out l12-free9.out; do head -1 $f; done
echo '```'
echo
echo "Fact 5 (R1264's; the output lines call it Fact L5, my first name for it, given before I found it in R1264), as Lemma L12 (4) uses it, on multisets of five elements (ASSERTED for each: a signing bad at a level ≥ j_T has sum ±3; one such level only; at most 6 signings; only for (3,2) and (3,1,1); a signing bad at a level below j_T has five equal signs):"
blk l5-tree243.out l5-tree945.out
echo "Of Lemma L12, met with equality: |O\\*| = 130 for (4,4,4), 144 for (6,4,2), 48 for (8,4); α(j_X) = 420 for (8,4), 400 for (6,6); α above j_X = 216 for (4,4,4). Not met in these runs: 146 for (8,2,2) (144: the two signings of T12's row need N′ of two unions of ten; 146 IS met, together with n′ = 8, by T12's multiset in the form of the first referee's triple on Z_405: its count, recounted in (8)), the numbers of the 3-splits with classes of odd size (met far below), 508 at j_X for three classes (a bound of Fact II12; the largest met is 392), n′ = 8 together with a large O\\* (not in these runs; T12's multiset has both: (8))."
echo
echo "**(3) Lemma III1266 through the set 𝒯, against exact counts** (\`t_iii.py\`: |𝒯| from the definition for triples X, Y, Z; it ASSERTS |𝒯| ≤ 64096 for each triple and |𝒯| ≤ 63776 when X is not (4,4,4)). The built triples:"
blk iii-named1215.out
echo "Tree-shaped triples (pairs; then X of single elements, where the 3-splits with odd classes occur), and walks from built triples (one element moved at a time); nine of these sixteen outputs (the named runs on Z_243 and Z_8505, the four tree runs and the three climb runs) were made before my last change of the program, which added the kinds treeodd and climblow and three built triples and left the other kinds as they were (file times; the second referee noted it):"
echo '```'
for f in iii-named243.out iii-named8505.out iii-tree81.out iii-tree243.out iii-tree405.out iii-tree2835.out iii-treeodd81.out iii-treeodd243.out iii-treeodd945.out iii-climb243.out iii-climb1215.out iii-climb8505.out iii-climblow1215-0.out iii-climblow1215-1.out iii-climblow1215-2.out; do head -1 $f; tail -2 $f; done
echo '```'
echo
echo "So 64096 is met (X with 3-split (4,4,4)) and nothing above it; (6,4,2) is met at 62976, its number when N′(X) is empty; (8,2,2) is met at 62976, which is 2·400 below its 63776 (the two signings of T12's row (8,2,2) beyond 112 need N′ of two unions of ten elements, and no triple of these runs has them; the first referee's triple on Z_405 has them and has 63776: recounted in (8)); the triples with N′(X) of 8 signings (the kinds lowA, lowB, lowC) stay below: the terms with n′ of the frame are not met in full."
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
echo "**(5) Lemma S1266 and Theorem R1266, against exact counts on multisets of twelve pairs** (\`t_s.py\`; for each multiset it ASSERTS: the cover as an equality of sets, Bad \\ F_0 = E ∪ S′ ∪ III° ∪ N′(B) (EVERY output of this program shown below was made again after the reports, with the program as it stands and with the same arguments and seeds: the file times are in (8), by command; the outputs of the text as returned are kept in the folder before-reports-outputs. Of those, as the second referee read from file times and formats (its change 4), only the random run on Z_8505 had been made with the program as it stood at the end: the three named runs on Z_42525, Z_59535, Z_467775 predated my fifth edit of the program; the two runs on Z_15 and the random runs on Z_105, Z_75, Z_525, Z_1155, Z_2835 asserted the cover as a count with E disjoint from the three other pieces, a stronger form that held on them but is no statement of the text and is false on a modulus with 9, where a signing with three equal class sums can also lie in III°; the output for the named multiset on Z_8505 came from a state between; and the first random run on Z_8505 had stopped at that assertion and left no record. The cover is a union, not a partition; each output now says how many signings of E lie in III° or in N′(B), and how many of S′ lie in N′(B). The old and the new outputs agree in every number that both have: (8), by command); |E| = 392480; the three inequalities of (a); |N′| ≤ 456 for a union that is not large; with two large unions: B one full group at their level, FF on the rows equal to the formula, |S_X| ≤ FF + 20·(x_XY + x_XZ), at most x_A signings of N′(A) outside the five equal sums, n_A at most its list's number, the bound of (c); |S′| ≤ 13120; |III°| ≤ 64096; |N′(B)| at most N24's number of its list, 17440 if not heavy; the total at most 500624)."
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
echo "**(5′) The same assertions on multisets of SINGLE elements** (\`t_s1.py\`: all 2^24 signings of B and all 2^18 of each union; of twenty multisets eleven with both unions forced large by vectors k_X, k_Y, k_Z of any parities, four with one union forced large, five free; classes of odd size occur; the outputs give only the number with both unions large; in all three runs the largest |N′| of a union that is not large is 0, so the 456 was held against 0 there: the second referee's change 5):"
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
echo "With SINGLE elements, over all 16777216 signings (\`single24.py\`, through the first plan's \`full24.analyse\`): the pairs with 492352 as a control (so: five counts with single elements and one control; the second referee's change 3), then pairs of Y ∪ Z with two different second digits modulo 25 (single25a, single25b), one element of X moved at 25 (single25c), and elements of two pairs exchanged modulo 7 (single7a inside X, single7b between Y and Z):"
echo '```'
for v in pairs25 single25a single25b single25c single7a single7b; do grep -h -E 'classes modulo 25|outside F_0:' single-$v.out; done
echo '```'
echo
echo "Two walks with single elements from the multiset with 492352 on Z_42525 (\`walk24.py\`, two seeds: one element moved at a time in its second digit modulo 25 or its residue modulo 7; exact counts; a step kept if the count does not fall; in one step of ten both the digit and the residue move, in three steps of ten an equal element is moved alike; both walks ended at multisets of twelve pairs):"
blk walk24-71.out walk24-72.out
echo "**(8) After the reports** (programs of mine; every count exact; the error files are counted in the line by command at the end of this part)."
echo
echo "*The evaluation by case* (\`iii1266b.py\`: the frame and the numbers of \`iii1266.py\`, the six cases apart; it ASSERTS the first referee's hand lines, Remark W and the largest entries by case), and with the levels 1 to L only for L = 2, 3, 4 (Remark V):"
blk iii1266b.out iii1266b-L2.out iii1266b-L3.out iii1266b-L4.out
echo "*Case (c) in two parts* (\`iii1266c.py\`, made from \`iii1266b.py\` after the second looks; it ASSERTS the second referee's two hand lines for case (c), its added case for (7,5) in case (b), and the three numbers 66912, 65824, 65184):"
blk iii1266c.out
echo "*The first referee's triple on Z_405* (\`recount_tri.py\`, with my counter; it ASSERTS its last line): 63776 for (8,2,2), and 146 with n′ = 8:"
blk recount_tri.out
echo "*The built triple with 64096 on Z_81 itself, and the second built triple on Z_27* (\`t_iii.py named\`; the first referee's change 6: the outputs of (3) show them lifted to larger moduli):"
blk iii-named81.out iii-named27.out
echo "*The referees' multisets of twelve pairs, and mine for the overlap of S′ and N′(B)* (\`recount24.py\`; it ASSERTS the cover as an equality of sets and |E| = 392480, and prints the pieces and their overlaps): 63776 in the row; |III°| = 64096 beside 67296 signings of III outside F_0; 128 signings of E in III°; 3200 signings in S′ and in N′(B):"
blk recount24.out
echo "*The second referee's multiset on Z_75* (written out in its second report; \`recount24.py\` again, after the second looks): 6672, 24928, and 3200 signings in S′ and in N′(B):"
blk recount24-last.out
echo "*Lemma S1266⁺ on unions of eighteen elements* (\`t_top.py\`: B one full group (6,6,4,4,4) or (8,4,4,4,4) at a level of 5, at the first level or, on moduli with 125, at the second; the digits of 5 above it structured class by class; A = B without six elements; for every A that is not large it ASSERTS that at most 72, respectively no, signings outside F_0 are bad at a power of 5, and |N′(A)| ≤ 360, respectively 288):"
blk top-25.out top-125.out top-175.out top-875.out top-275.out
echo "The largest |N′| of a union that is not large in these runs of mine is $(grep -h -o "largest |N'| = [0-9]*" top-*.out | sed 's/.*= //' | sort -n | tail -1) (by command). *The first referee's counts, from its second report, not mine and not recounted:* its unions aimed at clause (c) from the side of 7 (six single elements at 7 in one class modulo 5 and the twelve others in one class modulo 7) have |N′| = 162 for the unions (6,3,3,3,3) and (8,3,3,3,1), where the bound under (8,4,4,4,4) is 288, and |N′| = 180 for (6,5,3,3,1), where the bound is 360; in its other runs the largest |N′| is 104 beside the 72. So 360 and 288 are not met by anybody's count. By the second referee's second report its own library asserts the lemma's (c), the 10816 and 9088 and the 499496 on multisets of the row (252 in four runs on Z_525 and Z_1575, 15 in a trial, and the 78 distributions on Z_15 with these two lists), and 72 is met inside the row: its counts, not mine."
echo
echo "*The program \`t_s.py\` and its outputs: file times (by command), and the outputs of the text as returned against those made again.* Hour, minute, second of the last change:"
echo
echo '```'
ls -la --time-style=+%H:%M:%S t_s.py s-*.out | awk '{print $6, $7}'
echo '```'
echo
D1=0; D2=0
for f in before-reports-outputs/s-*.out; do g=$(basename $f)
  D1=$((D1 + $(diff <(grep -v "^   largest |S'| = " $f) <(grep -v "^   largest |S'| = " $g) | wc -l)))
  D2=$((D2 + $(diff <(grep -o "largest |S'| = .*largest |D| = [0-9]*" $f) <(grep -o "largest |S'| = .*largest |D| = [0-9]*" $g) | wc -l)))
done
M1=$(grep -h -o "also in III deg: [0-9]*" s-*.out | sed 's/.*: //' | sort -n | tail -1); W1=$(grep -l "also in III deg: $M1," s-*.out | sed 's/^s-//; s/\.out$//' | tr '\n' ' ' | sed 's/ $//')
M2=$(grep -h -o "also in III deg: [0-9]*, in N'(B): [0-9]*" s-*.out | sed 's/.*: //' | sort -n | tail -1)
M3=$(grep -h -o "S' that lie also in N'(B): [0-9]*" s-*.out | sed 's/.*: //' | sort -n | tail -1); W3=$(grep -l "S' that lie also in N'(B): $M3\$" s-*.out | sed 's/^s-//; s/\.out$//' | tr '\n' ' ' | sed 's/ $//')
echo "The $(ls before-reports-outputs/s-*.out | wc -l) outputs as returned (kept in \`before-reports-outputs/\`) against the $(ls s-*.out | wc -l) made again, by command: lines that differ outside the summary line of each output: $D1; summary lines that differ in the part that both have (from the largest |S′| to the largest |D|): $D2. Largest overlaps in the $(ls s-*.out | wc -l) outputs made again (by command; put right after the second referee's second report, its change 4: as revised this sentence was cut-off output): E with III° $M1 (in the output of: $W1), E with N′(B) $M2, S′ with N′(B) $M3 (in the outputs of: $W3)."
echo
OLD=""; for pair in "t_l12.py:l12-*.out l5-*.out" "t_iii.py:iii-*.out" "t_f12.py:f12-*.out" "t_s.py:s-*.out" "t_s1.py:s1-*.out" "t_n18.py:n18-*.out" "t_top.py:top-*.out" "ff1266.py:ff1266.out" "iii1266.py:iii1266.out" "iii1266b.py:iii1266b*.out" "recount24.py:recount24.out" "recount_tri.py:recount_tri.out" "chk1266.py:chk1266.out"; do prog=${pair%%:*}; k=0; t=0; for o in ${pair#*:}; do t=$((t+1)); [ "$o" -ot "$prog" ] && k=$((k+1)); done; OLD="$OLD $prog: $k of $t;"; done
echo "*Outputs older than the last change of their program* (by command, for every test program; an output made before the last change of its program does not show what the program as it stands asserts):$OLD the nine of \`t_iii.py\` are those named in (3)."
echo
echo "**(7) The sums** (\`chk1266.py\`):"
blk chk1266.out
echo "Error files (by command: the number of bytes of all \`*.err\` together): $(cat *.err | wc -c)."
echo
echo "**Clause by clause: does a program of mine ASSERT it, and is the constant met?** Statement C: asserted on every multiset of (5), (5′), (6) (the cover as an equality of sets; |E| = 392480). Lemma F12: each of its three bounds asserted for each triple (\`t_f12.py\`; how often a bound is met with equality is in its output), and |𝒯| ≤ 64096 (\`t_iii.py\`). Lemma L12: the general clauses and (1) asserted as stated; of (2), (3), (4) the numbers of O\\* by level as stated and the clauses on α(v) through stand-ins read off the data of X (\`t_l12.py\`; the clauses as stated were asserted by the first referee's program: (2)); constants met for the 3-splits with even classes as listed in (2), 146 with n′ = 8 in (8), not for those with odd classes. Lemma III1266: the evaluation asserted (\`iii1266.py\`); 64096 met on triples and on multisets; |III°| ≤ 64096 asserted on every multiset of (5), (5′), (6). Lemma S1266 (a): the three inequalities asserted; (b): 456 asserted for every union that is not large (the largest value met is far below it) and in \`t_n18.py\`; 13120 asserted, not met; (c): one full group at one level, FF = the formula, |S_X| ≤ FF + 20·(x_XY + x_XZ), x_A, n_A and the bound of the list asserted; FF = 7200 met with |S′| = 7232; 13072 and 41128 not met. Theorem R1266: the total ≤ 500624 asserted; the largest total met is the 492360 of Remark B. The sums: asserted (\`chk1266.py\`). **Added after the reports.** The hand lines of the first referee, Remarks W and V: asserted on the evaluation (\`iii1266b.py\`). 63776 for (8,2,2) and 146 with n′ = 8: asserted on the first referee's triple (\`recount_tri.py\`); 63776 in the row, Remarks E2′ and O: counts (\`recount24.py\`, which asserts the cover and |E| and prints the pieces). Lemma S1266⁺ (c): asserted on every union of (8) that is not large (\`t_top.py\`): 72 is met, 360 and 288 are not; (a) and (b) are not asserted apart from (c). Lemma S1266⁺ (d), Lemma S1266 (b′) and Theorem R1266⁺: sums (\`chk1266.py\`); \`t_s.py\` asserts |S′| ≤ 13120 and the total ≤ 500624, not the smaller numbers of the two top lists, which the outputs of (5) keep by far (the largest |S′| under these lists is in its tables). **Added after the second looks.** The second referee's two hand lines for case (c) and its case for (7,5): asserted on the evaluation (\`iii1266c.py\`). The second referee's multiset on Z_75: a count (\`recount24.py\`). The converse in Remark O (ii) (no other signing lies in both sets on Z_15) is not asserted by a program of mine beyond the count 3200 itself."
echo
echo "**What the tests do not reach.** The bounds 456 and 13120 (no multiset comes near them); the terms with n′ of the frame in full (N′(X) of 8 signings itself now stands beside 63776, on the first referee's triple: (8); as revised this item still read 'N′(X) of 8 signings together with the top of the frame': the first referee's second report, change 6); the 3-splits of X with classes of odd size near their numbers; the sets T, T′ of a union (10,2,2,2,2) inside a multiset of the row; on eighteen elements alone T can occur in \`t_n18.py\` on Z_125 (nothing else lies outside the five equal sums on that modulus), T′ cannot occur there (its signings are bad at 5^k·e″ with e″ > 1); no output of mine has more than 32 signings outside the five equal sums, so x_A = 64 and the number 484 are asserted and never reached in my runs (the second referee's change 5; by its report its own built multisets of eighteen elements met 484 and x = 64); of Lemma S1266⁺ the 72 is met and the 360 and 288 are not (8); moduli with 13 or more; the assertions of Lemma S1266 on single elements on a modulus with 9 (the runs of (5′) have 3 once in the modulus, which is all that S′ and N′(B) depend on; the single elements of (6) on Z_42525 are counted, not held against the lemma)."
echo
echo "**Programs in my folder** (by command): $(ls *.py | grep -v -E '^edit[0-9]+\.py$' | tr '\n' ' '); the run scripts $(ls run*.sh | tr '\n' ' '); the helper edits \`edit1.py\` to \`edit14.py\` (one-off replacements in my own programs, each asserting that its target occurs once); every output is \`NAME.out\` with its \`NAME.err\`."
