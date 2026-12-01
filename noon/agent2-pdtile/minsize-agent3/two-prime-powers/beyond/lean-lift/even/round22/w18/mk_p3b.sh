#!/bin/bash
# appends to parts/p3.md the tests added after the two referees' reports; every count is taken from an output file by a command
cd /home/agent3/lean/lift-check/even/round22/w18/
ms=$(grep "^   multisets :" test-after-175.out | sed 's/.*: //'); ms3=$(grep "^   multisets :" test-after-ex3.out | sed 's/.*: //')
cat >> parts/p3.md <<EOF

### Tests added after the two referees' reports (read by nobody)

**Three sentences of the part above, which stands as returned, are corrected here** (the first referee's change 5, the second's 2.7). (1) "three such unions were met by no run": no run of mine laid them, but they exist: the first referee's multiset on Z_3675 has three unions with a signing of N′ of sum other than ±10; it is counted below, and S′ is empty there. (2) Lemma M's third clause: the built family of \`test_m.py\` lays one shape (a subclass of six beside six single elements), which has at most two signings of each sum ±2, and its output line "with two or three signings of one sum" does not tell two from three; so the constant 3 was not shown to be met by my test (the first referee's test met three signings of one sum in 10267 multisets, by its report). The constants 32 and 26 of Proposition 7 (e) are met by no count of mine or of the first referee's; the largest met are 0 and 18. (3) Proposition 6 in the table above: \`test_w18.py\` asserts its numbers (164 and 128 as returned) for s_C, not for |S′| as the proposition states; \`test_after.py\` below asserts 126, and 120 for n_X = 0, for |S′| itself. The head of \`test_w18.py\` had "8460" and "the statement has 132", left over from before Proposition 5 (b); corrected after its runs.

**Programs added.** \`test_after.py\` (exact counts on Z_(3M); what it asserts stands in its head and in the table below); \`enum_after.py\` (two enumerations that are steps of proof: Statement 6⁺, case (4); Remark E2).

**The enumerations** (\`enum_after.py\`):
\`\`\`
$(cat enum_after.out)
\`\`\`
**Families on Z_525 = Z_(3·25·7)** (\`test_after.py 175\`: the Z_15 lists of the three first splits with residues modulo 25 and 7 added; (8,6,4) laid in both kinds of case (4) of Statement 6⁺, namely X ∪ Z° as the groups (3,1,1,1,1) and (1,1,1,1,1) at a second level of 5 with X ∪ Y one full group, and X ∪ Z° as a subclass of six of 7 beside six single elements; the second referee's two multisets of that region; (10,4,4) with D, D′ inside two classes of six; the family "nine" of Remark E4; one element changed in about a third of them, not in the last two families). $ms multisets, no assertion failed:
\`\`\`
$(grep "^modulus\|^   (6,6,6) with\|^   (8,6,4) in case\|^   (8,6,4) with n_Y\|^   family nine\|^   multisets" test-after-175.out | grep -v largest | cut -c1-120)
$(grep "largest" test-after-175.out | grep -v "(0, 0, \|(0, 6, 0)\|(0, 8, 0)\|(2, 0, 0)\|(2, 6, 0)\|(2, 8, 0)" | sed 's/ \[.*//' )
\`\`\`
**The first referee's multiset with three such unions, and its neighbours** (\`test_after.py 1225 … ex3\`, on Z_3675; one or two elements changed; $ms3 multisets, no assertion failed):
\`\`\`
$(cut -c1-250 test-after-ex3.out | sed 's/ \[\]$//')
\`\`\`
(Each of its three unions has six signings in N′: four of sum ±2 and two of sum ±12, none of sum ±10; the lines count the signings with first sign +.)

**The second referee's multiset with |S′| = 120 for n_X = 0** ([3, 3, 5, 5, 5, 5, 6, 6, 9, 9, 10, 10, 10, 10, 10, 10, 12, 12] on Z_15), counted by \`named4.py\`:
\`\`\`
$(cat named4.out | cut -c1-300)
\`\`\`

| statement added | asserted by \`test_after.py\` | constant met? |
|---|---|---|
| Proposition 6 as changed: \|S′\| ≤ 158; ≤ 120 if n_X = 0 | yes (126 covers 158) | 120: yes |
| Statement 6⁺: \|S′\| ≤ 126; ≤ 112 for n_Y = 6, n_Z ≥ 32 | yes | no: largest \|S′\| met 120; in the region of case (4) the largest are 6 (n_X = 2) and 0 (n_X = 0) |
| Remark 5⁺: s_C ≤ 2 | yes | largest s_C met 0, with \|S′\| = 72 |
| Remark E1: \|S′\| ≤ 18 with three such unions | yes | no: 0 in every multiset with three such unions |
| Remark E2: two n_c = 8 make the third 0; \|S′\| > 32 only for n = (8,8,8) | yes | 32 and 36: by the Z_15 lists |
| Remark E3: n = (8,8,8) gives s_C = \|S′\| ∈ {24, 32, 36} | yes | yes |
| Remark E4: the unions are 5-free; so \|S′\| = 0, 0, ≤ 2, s_C ≤ 8 | yes, on the family "nine" (large class of 6 to 9 elements, with a second level of 5) | no constant; the failure at ten was not counted |
| Remark 12⁺, Remark 15, the table of Theorem 8 as it stands | no | - |

**What stays unprobed, after the reports.** Statement 6⁺ from near (nothing above 120; its case (3), case A with n_X = 2, is met only through the Z_15 lists; its case (4) only at 6 and 0); Remark E1 (every multiset with three such unions that I counted is the first referee's or a neighbour of it, and has S′ = ∅); the shapes of Lemma M other than the one laid; moduli with 11, 13, 49 in these runs (49 only in the run on Z_3675).
EOF
