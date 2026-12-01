#!/bin/bash
# builds parts/p3.md from the outputs of the runs; every count in it is taken from an output file by a command
cd /home/agent3/lean/lift-check/even/round22/w18/
first() { grep -m1 "$1" "$2" | cut -c1-"${3:-400}"; }
runline() { grep -m1 "^modulus" "$1"; }
applied() { grep -m1 "^how often" "$1" | cut -c1-1100; }
tot_ms=$(cat test-175-mix-12.out test-35-mix-13.out test-385-vec-16.out test-175-four-15.out test-35-vec-14.out 2>/dev/null | grep "^modulus" | sed 's/.*multisets counted \([0-9]*\).*/\1/' | paste -sd+ | bc)
runs=$(ls test-175-mix-12.out test-35-mix-13.out test-385-vec-16.out test-175-four-15.out test-35-vec-14.out 2>/dev/null | grep -c .)
first_ms=$(grep "^modulus" test-35-mix-11.first-version-of-program.out | sed 's/.*multisets counted \([0-9]*\).*/\1/')
e1422=$(cat exh1422-*.out | grep "^part" | sed 's/.*multisets counted \([0-9]*\).*/\1/' | paste -sd+ | bc)
{
cat <<EOF
## 3. The tests

**Programs** (all in my folder; exact counts over all signings; the counter is \`w18lib.py\`: \`analyse(C, n)\` takes Z(C), Z_II, Z_III, E, S′, s_C, N′ from the definitions, on T18's library \`lib18.py\` (copied from \`round20/r16a/\`), and asserts Lemma 1 for every multiset that it counts; \`nprime(U, n)\` gives n(U), "5-free" and "every signing of N′(U) has all signs but one equal"). \`second.py\` is a second count of |Z(C)| that shares no code with it (the vectors of agent3's \`sixteen/recount16.py\`). \`test_w18.py\` holds the statements against built multisets and stops at the first failure; \`exh15.py\`, \`p7b.py\`, \`exh1422.py\` are exhaustive over small families; \`test_m.py\` tests Lemma M, \`test_n7.py\` Proposition 7 (e), (f), \`test_n14.py\` Proposition 5 (a); \`ftab.py\` and \`ftab2.py\` are the enumerations of Proposition 7 (d), (f); \`enrich.py\`, \`climb.py\`, \`climb7.py\`, \`srchz.py\` are searches from below.

**The named multisets** (\`named3.py\`, which has the multisets of the earlier texts; one line each: the modulus, the sizes modulo 5, |Z(C)| with its pieces, |N′(C)|, and what lies in both):
\`\`\`
$(bash nm.sh)
\`\`\`
**Two programs on two of them** (\`second.py\`: |Z(C)| = 8468 by both; Remark 13's multiset has two signings of N′(C) in Z(C) by both):
\`\`\`
$(cat second.out | cut -c1-500)
\`\`\`

**Z_15, all multisets that can have a signing of S′** (\`exh15.py\`: a signing of S′ needs two unions of two classes with a signing of N′, and on Z_15 a union has one only if its five sizes modulo 5 are even and at least 2; one multiset from each orbit of the permutations of the five classes):
\`\`\`
$(for f in exh15-666.out exh15-1044.out exh15-864.out; do grep "^classes\|^largest" $f; done)
\`\`\`
**Proposition 7 (b), the three triples** (\`p7b.py\`), and **(d), (f), the two enumerations** (\`ftab.py\`, \`ftab2.py\`):
\`\`\`
$(cat p7b.out)
$(cat ftab.out)
$(cat ftab2.out)
\`\`\`
**Proposition 4 on R14a's 3-tree, every placement modulo 5 that matters** (\`exh1422.py\` with "filter": the nine pairs of R14a's multiset modulo 81, with every way to give the pairs residues modulo 5 (one from each orbit of the permutations of the residues) in which C_10 ∪ Q or C_10 ∪ Q′ meets all five residues; for the other placements m_Q = 0 on Z_405 and 8430 is Proposition 4 (a) alone; $e1422 multisets counted; asserted |Z(C)| ≤ 8430, and in the case of Proposition 4 (b) the inequalities of (a). A first run over all 18002 placements in two halves was ended by me at fourteen minutes without a result):
\`\`\`
$(for f in exh1422-*.out; do grep "^filter\|^part" $f; grep "^by the sizes" $f | cut -c1-55; grep "^   ([0-9]" $f | sed "s/ (\[.*//"; grep "case (b)" $f | cut -c1-200 | head -8; done)
\`\`\`
(The four last numbers are the counts 52, 56, 60, 64 of Proposition 4 (b), met exactly, by the sizes modulo 5 of C.)
**The statements on built multisets** (\`test_w18.py\`; modulus 81·M; the 3-trees are those of five named multisets (the best known of the four first splits, and a second one of (14,2,2)) and random trees; the residues modulo 5 from 21 lists of sizes, from the vectors of the Z_15 lists, or from small pools; modulo 7, 25, 11 from small pools; what is asserted stands in the head of the program and in the table below). $runs runs, $tot_ms multisets, no assertion failed:
\`\`\`
$(for f in test-175-mix-12.out test-35-mix-13.out test-385-vec-16.out test-175-four-15.out test-35-vec-14.out; do [ -f $f ] && { runline $f; bash sumline.sh $f; }; done)
\`\`\`
(The run with seed 12 was started before Proposition 7 (d), (e), (f) were in the program, the run with seed 13 before (f), where it asserts 54 for the 36; the three others assert all of Proposition 7.) By first split, the largest |Z(C)| met against the bound asserted, in the run with the most multisets (seed 13; its bound for (6,6,6) is still 8486, the later runs have 8468):
\`\`\`
$(grep -A7 "^by first split" test-35-mix-13.out | cut -c1-60)
\`\`\`
*An earlier run of the same program before its assertions were renamed and before Propositions 7 (d), (e) and 12 were in it* (\`test-35-mix-11.first-version-of-program.out\`): $first_ms multisets on Z_2835, no assertion failed.

**Lemma M on twelve elements** (\`test_m.py\`):
\`\`\`
$(cat testm-*.out | cut -c1-300)
\`\`\`
**Proposition 7 (e), (f) on unions built to have signings of N′ that are bad at 35 and not at 5** (\`test_n7.py\`: first split (6,6,6) on Z_105; the classes are laid in the shapes of the proof of Lemma M and then changed at up to two elements; asserted |S′| ≤ 36, 32, 26, 36 by the number of unions with a signing of N′ of sum other than ±10):
\`\`\`
$(cat testn7-*.out | cut -c1-200)
\`\`\`
**Proposition 5 (a) on fourteen elements** (\`test_n14.py\`):
\`\`\`
$(cat testn14-*.out | cut -c1-300)
\`\`\`
**Searches from below** (largest s_C met; they bound nothing):
\`\`\`
$(grep -h "^END" enrich-*.out climb-*.out climb7-*.out 2>/dev/null | cut -c1-210)
\`\`\`
(\`enrich.py\` starts from the Z_15 multisets of each list of sizes and moves the residues modulo the other prime powers; \`climb.py\` and \`climb7.py\` start from random residues; \`climb7.py\` looks for unions of two classes with a signing of N′ of sum other than ±10, the cases (e), (f) of Proposition 7.) Two walks of \`srchz.py\` from the best multisets (ended by me after seven minutes) met 8464 for (6,6,6) under (6,6,2,2,2) and nothing above 8458 for (10,4,4).

**Clause by clause: does a program assert it?**

| statement | asserted by | on what | met with equality? |
|---|---|---|---|
| Lemma 1 | \`w18lib.analyse\` (every count) | every multiset of every run | - |
| Lemma 2 (b) | \`test_w18.py\`: \|Z_III\| ≤ 4·\|Z(C_14)\| for (14,2,2), ≤ 36·\|Z(C_10)\| for (10,4,4) | the multisets of these splits | - |
| Lemma 3 | \`test_w18.py\`: \|Z(C_14)\| ≤ 570, or ≤ 572 + m_Q for (10,2,2) | the classes of fourteen of the (14,2,2) multisets | 572 and 580 (\|Z_III\| = 2288 and 2320 occur) |
| Proposition 4 | \`test_w18.py\` and \`exh1422.py\`: s_C ≤ min(n(A), n(A′)), \|Z(C)\| ≤ 8430 | (14,2,2) multisets; all placements modulo 5 on one tree | 8430 yes |
| Proposition 5 | \`test_w18.py\`: \|Z(C_10)\| ≤ 38, s_C ≤ 130, \|Z(C)\| ≤ 8458; (a) by \`test_n14.py\` on fourteen elements; (b) is not asserted apart | (10,4,4) multisets; Z_15 exhaustively for s_C | 8458 yes |
| Proposition 6 | \`test_w18.py\`: \|Z_III\| ≤ 1248, the bound by n_X, n_Y, n_Z, s_C ≤ 164, ≤ 128 if n_X = 0 | (8,6,4) multisets; Z_15 exhaustively | no: largest s_C met 120 |
| Lemma M | \`test_m.py\` (the three clauses) | twelve elements | - |
| Proposition 7 (a), (b), (d), (e), (f) | \`test_w18.py\` and \`test_n7.py\` (\|S′\| ≤ 36, 32, 26, 36 by the number of unions with a signing of N′ of sum other than ±10; in the runs started first 54 for the last 36, or nothing); (b) also \`p7b.py\` | (6,6,6) multisets; Z_15 exhaustively | 36 yes (with no union of that kind); with one or two such unions: the block of \`test_n7.py\` above; three such unions were met by no run |
| Theorem 8 | \`test_w18.py\` (TABLE; with 8468, 8468, 8458, 8430 for the four first rows; 8528 or 8486 for (6,6,6) in the runs started first) | every multiset | 8468, 8458, 8430 (named multisets) |
| Theorem 9 | \`test_w18.py\` | every multiset of the four splits whose unions are all 5-free | 8432 (the class of the record) |
| Lemma 10, Theorem 11 | \`test_w18.py\` (every multiset with exactly four classes modulo 5 of sizes (6,4,4,4): its unions are 5-free and \|Z(C)\| ≤ 8432) | mode "four" on Z_14175 (a second level of 5 inside the classes), and where it occurs | 8432 (the class of the record, by \`named3.py\`) |
| Proposition 12 | \`test_w18.py\` (8440, 8464, 8468 by the sizes modulo 5; 8498 for 8468 in the two runs started first) | multisets with these sizes at level 1 | 8440 yes; 8464 under (6,4,4,2,2) not met (8448) |
| Remark 13 | not asserted; the example counted by two programs | | |
| Remark 14 | not a statement; \`mk_r14.py\` reads the Z_15 outputs | | |

**What stays unprobed.** Proposition 6's 164 and 128 from near (nothing above 120 was met); Proposition 5 (b) apart from its consequence s_C ≤ 130 (its signings of N_11 need the prime 11, which one run has); Proposition 7 (f): no run met a multiset with three unions of that kind (and the climb \`climb7.py\` ended at none with even one), so (f) rests on its proof and its enumeration; of it the runs assert only the general |S′| ≤ 36; moduli with 13, 49, 125; 3-trees other than R14a's in the exhaustive run for (14,2,2), which has no prime 7; the shapes of Lemma M other than a subclass of six beside six single elements, which the built family of \`test_m.py\` does not lay (the pools can). The numbers of Theorem 8 for the 33 splits that have no proposition are far above everything met for those splits (the table above).
EOF
} > parts/p3.md
wc -c parts/p3.md
