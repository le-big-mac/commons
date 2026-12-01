#!/bin/bash
# R1066, after the reports: changes part 3 (the lists by 3-split made again; one sentence of (4)) and adds its section (6)
# from the outputs; fills the largest n of a union that is not large into part 6.  No Python here.
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
c() { cut -c1-"$1"; }
cp p3.returned.md p3.md
export NB="$(for f in exh27b.out exh81b.out; do sed 's/, at X \[.*//' $f | grep -v '^[0-9]* s$' | c 560; done)"
perl -0pi -e '
s/The line "by the 3-split" files a count vector under the 3-split of the first tree that has it:/The lines "by the 3-split" were made again after the first referee\x27s report (its change 3): as returned a count vector was filed under the 3-split of the first tree that had it, so that the two lists were not maxima by 3-split (they had (7,3) 13280, (4,3,3) 12000, (5,3,2) 10080, (5,5) 4800, (5,4,1) 0 on Z_27 and (5,5) 12000, (5,3,2) 14112, (5,4,1) 10080 on Z_81, and left three 3-splits out); now a count vector is filed under every 3-split that has it, and both lists are equal to the referee\x27s. Everything else in the block is as it was, but for the seconds of the runs:/ or die "s1";
s/```\nZ_27: 3782 trees.*?\n```/```\n$ENV{NB}\n```/s or die "s2";
s/only \(c\) is met closely: S′ = 1800 = FF in the family `s12`, and S_X = FF \+ 8 in the built multisets of \(0\)\./only (c) is met closely: S′ = 1800 = FF in the family `s12`, and S_X = FF + 8 in the built multisets of (0). (After the second referee\x27s report, its change 3: "far below" is true of these runs, not of what is known: the referee\x27s multiset M3 has |S′| = |S_X| = 1250 with no large union, against 20·70 = 1400 in (a) and 2848 in (b); it is counted in (6).)/ or die "s3";
' p3.md || exit 1
NMAX=$(grep -h -o "n of a union that is not large: [0-9]*" ts2-*.out | sed 's/.*: //' | sort -n | tail -1)
[ -n "$NMAX" ] || exit 2
sed -i "s/@@NMAX@@/$NMAX/" p6.md
{
echo
echo '**(6) Tests ADDED AFTER THE REPORTS** (programs of mine; exact counts with the counter `exactn.py` through `lib66.py` and `pieces66.py`; all in one chain, one process at a time, every run through the wrapper; the blocks are lines of the outputs, copied by a script, `mkp3b.sh`). `chk66.py` asserts the arithmetic of the statements added (its last lines: "'"$(tail -2 chk66.out | tr '\n' ';' | sed 's/;$//; s/;/; /g')"'").'
echo
echo '*Named multisets* (`t_named2.py`). (1) the first referee'"'"'s example for Lemma L622 (2); (2) the second referee'"'"'s M1 and M2, sixteen elements; (3) its M3, a multiset of the row; (4) multisets of the row made from built triples by b ↦ 3b + c on Z_3n: Remark E2; exactly one level below with III° at 16832; the order with 16992. ASSERTED: (1) the two 3-splits and the class sums; (2) not large and |N′| = 78; (3) first split (10,6,6), |S′| = 1250, |S_X| ≤ 20·min(n_XY, n_XZ), both unions not large with n ≤ 96, |S′| ≤ 2848, |S′| + |N′(B)| ≤ 10846; (4) first split (10,6,6), III° ≤ 16992, III \ F_0 = 17072 for the first, III° ≤ 16832 for the second:'
echo '```'
sed 's/, X = \[36.*2\]: 3-split/: 3-split/; s/its class of six \[.*\] has/its class of six has/' named2.out | c 330
echo '```'
echo '*Fact Q6* (`t_q6.py`: multisets of two to six elements on moduli prime to 6; every pair of a bad signing and a divisor):'
echo '```'
sed 's/ on the moduli \[.*\] (all odd and prime to 3)/ on twenty moduli from 5 to 1925, all odd and prime to 3/' q6.out | c 330
echo '```'
echo '*Lemma III1066⁺.* The evaluation with 2 in place of 8 when exactly one level is below (`iiibound.py e1`), its line for (6,2,2) and its last lines; then multisets of the row with N′(X) ≠ ∅ (`t_e1.py`: built around the order v_Y < j_X < v_6 < v_Z with random lay-outs modulo 5, 7 or 25 and random changes; N′(X) bad at 5, and on Z_2025 also bad at 25 and not at 5; ASSERTED for each: III° ≤ |𝒯|; III° ≤ 16992; III° ≤ U, the bound of the instance formed from its exact α, μ, v_Y, v_Z, j with 2·qb(v) per signing of N′(X) when exactly one level is below; III° ≤ 16672 + 80·n′ in that order). "U" is met with equality where the lines say so:'
echo '```'
grep -h '^3-split (6, 2, 2)\|^AND WITH\|^ASSERTED' iiibound-e1.out | c 250
for f in e1-405.out e1-2835.out e1-2025.out; do [ -f $f ] && grep -v 'the triple with the largest' $f | sed 's/; every assertion held//' | c 200; done
echo '```'
echo '*Lemma S1066⁺, Theorem R1066⁺ (iv), and the largest n of a union that is not large* (`t_s.py` as changed by `patch_after.py`; ASSERTED in addition for every multiset: |S′| + |N′(B)| ≤ 10846, |III°| ≤ 16992, at most 131068 outside F_0; and if B is one full group (6,4,4,4,4) and not both unions are large: n ≤ 80 for a union that is not large and |S′| ≤ 2464). For each run: the multisets counted (those with both unions large), then the largest values met:'
echo '```'
for f in ts2-heavy945.out ts2-one945.out ts2-both945.out; do [ -f $f ] && echo "$(head -1 $f | sed 's/ multisets with 3-split (10,6,6) counted in [0-9]* s (\([0-9]*\) of them with both unions large); every assertion held/ multisets (\1)/; s/^family //'): $(sed -n '2p' $f | sed "s/^ *largest values met: //; s/III outside F_0 and N': /III° /; s/; N': /; N′ /; s/S' (both large): /S′ both /; s/S' (not both large): /S′ not both /; s/S' (not both large, B one full group (6,4,4,4,4)): /S′ not both, (6,4,4,4,4) /; s/S' + N' (both large): /S′+N′ both /; s/S' + N' (not both large): /S′+N′ not both /; s/S_X - FF (both large): /S_X−FF /; s/S_Y u D or S_Z u D: /S_Y∪D or S_Z∪D /; s/n_XY or n_XZ: /n_XY or n_XZ /; s/n_YZ: /n_YZ /; s/outside F_0: /outside F_0 /")"; done
echo '```'
echo "*Which constants are met.* Lemma III1066⁺: 16992 is met (the multiset on Z_243 of (4); the planner's multiset and those of Remark B); 16832 with exactly one level below is met (the multiset on Z_1215 of (4), and in \`t_e1.py\`); the bound U of the instance is met with equality (the lines above); III \\ F_0 above 16992 is met (17072 in (4); the lines \"largest III outside F_0\"). Fact Q6 has no constant. Lemma S1066⁺ (a): 80, 2464 and 10846 are not met (the largest n of a union that is not large is $NMAX in the families of \`t_s.py\` and 70 in the second referee's M3 as counted by \`t_named2.py\`; the lines above); the second referee's 78 for sixteen elements alone is met (M1, M2) and its 1250 (M3). Lemma S1066⁺ (b), (c) have no assertion of their own in my programs: their numbers 106, 90, 102 for a union that is not large are above the asserted 96 and 80, which are given Remark N16′; so (b) and (c) rest on the paper argument and on the second referee's counts. Theorem R1066⁺: 131068 is asserted for every multiset of \`t_s.py\` and not met (the largest count outside F_0 known is 129264)."
echo
echo '*The evaluation with fewer levels (Remark E3)* (`iiibound.py` with the levels 1 to L only, in the modes `sharp` (Remark F′) and `e1` (Lemma III1066⁺); its last line for L = 2, 3, 4). The two modes of the text as returned give the same outputs after the changes of the program ('"$(cmp -s iiibound.out iiibound-plain2.out && echo 'plain: equal by cmp' || echo 'plain: DIFFERENT'); $(cmp -s iiibound-sharp.out iiibound-sharp2.out && echo 'sharp: equal by cmp' || echo 'sharp: DIFFERENT')"'):'
echo '```'
cat iiibound-levels.out | c 200
echo '```'
} >> p3.md
wc -c p3.md
IIIMAX=$(grep -h -o "largest III outside F_0 [0-9]*" e1-*.out | sed 's/.* //' | sort -n | tail -1)
[ -n "$IIIMAX" ] || exit 3
sed -i "s/@@IIIMAX@@/$IIIMAX/" p1c.md
grep -h "largest III outside F_0 $IIIMAX" e1-*.out | cut -c1-40
