#!/bin/bash
# R14a, after the reports: part 3 = part 3 as returned with four sentences changed (by sed, each marked) + the section of the tests added since
cd /home/agent3/lean/lift-check/even/rows18/r14a
{
sed -e 's/\*Met:\* 136; of the 10 of Fact E16 only 8\./*Met:* 136; and 8 (as returned this said "of the 10 of Fact E16 only 8"; 8 is now the bound of Fact E16: the first referee'"'"'s change 1)./' \
    -e 's/ASSERTS |N′| ≤ 10 (Lemma V; 8 met, 10 not)\./ASSERTS |N′| ≤ 10 (Lemma V as returned; the lemma now has 8, and 8 is the largest value met)./' \
    -e 's/so the branches of the proof of Lemma U16 for those are tested only in that no counterexample appeared\./so the branches of the proof of Lemma U16 for those are tested only in that no counterexample appeared. (After the reports: by Lemma U16⁺ those least divisors cannot occur; `u16f.py`, below, asserts it on signings bad at such divisors.)/' \
    -e 's/T14'"'"'s two columns are typed into it from T14'"'"'s table (24 rows)\. Its whole output:/T14'"'"'s two columns are typed into it from T14'"'"'s table (24 rows). Its whole output as returned (its line "10 + 32 = 42" is now "8 + 32 = 40"; the output of the program as it now stands is in the section added below):/' \
    -e 's/^\*\*Not tested by any program of mine:\*\*/**Not tested by any program of mine (as returned; the section added below says what has been tested since):**/' \
    -e 's/^## 3\. The tests$/## 3. The tests\n\n(The first section is part 3 as returned, with five sentences changed after the reports, each marked in its place; the second section, "Tests added after the three referees'"'"' reports", is new.)/' as-returned-parts/r3.md
cat <<'EOF'

### Tests added after the three referees' reports

(All of this section is new and has been read by nobody.) The second referee's change 2 named what `rows1422.py` as returned did not assert: the injectivity itself, the three cases of Lemma W one by one, and (★); and that the assertions (9) to (12) ran in one run only and nothing above split level 2. I added those assertions and made three runs with them; the referees' own programs assert the same things in their own ways (their runs are cited at the end, in their words).

**`tables_r2.py`** (no counting) now also ASSERTS the arithmetic of Remark R″ (652, 672, 624; 8966), of Remark R″ (c) (592 < 680), of Remark T (8966, 8950, 8934, 8910, 8806; 8942; 9006), the table of Statement 10⁺ from N1's units, and Corollary B (57768; 7221/32768). Its whole output as it now stands:

```
EOF
cat tables_r2.out
cat <<'EOF'
```

**`u16f.py`** (Lemma U16⁺, and Fact E16 as changed; made from `u16.py` in its mode `tmpl`). The builder is that of `u16.py` with two additions: with probability 0.3 for each of 5, 7, 11, 13 not yet in the modulus, that prime is added with all sixteen elements congruent (so that d·q is a bad divisor whenever d is: signings bad at 385, 455, 715, 1001, 5005 and the like), and with probability 0.2 a prime 5, 7 or 11 is lifted to its square (the structure at level 2, or random second digits: 1925, 2695, 4235 and the like). For every signing of N′ it ASSERTS, beside what `u16.py` asserts: **the least divisor has one of the six forms of Lemma U16⁺** (its primes are 5; 7; 5 and 7; 5 and 11; 7 and 11; or 5 and 13); for every multiset: **at most 8** signings outside F_0 are bad at some d prime to 5 (Fact E16 as changed; 8 met), and no multiset has a signing with least divisor a power of 7 and one with least divisor 11^a·7^m (the exclusion). Its line "signings of N′ bad at some divisor with three or four primes" says on how many signings, and at which such divisors, the assertion of the forms was a real test. NOT asserted: that the top levels are 7's and 5's FIRST live levels (the first referee's program asserts that). The least divisors 325, 539 and 847, which by its report the first referee's runs reached "by one or two signings each", are reached here in numbers (the line "least divisors"); levels of 11 above 121 and of 13 above 13 itself are not. Outputs of the run with these additions (seed 31) and of a short run with the builder `blocks` of `u16.py` (seed 32), their lines 1, 2, 4, 5, 6, 7:

```
EOF
sed -n '1,2p;4,7p' u16f-31.out; sed -n '1,2p;4,7p' u16f-32.out
cat <<'EOF'
```

**`rows1422.py`, fourth version** (the assertions (1) to (12) of the third version, with Lemma V "in place" now asserted at 8 (the label of (6) on the output lines still reads "at most 10"), and new):
- (13) **η and η′ are injective on S itself** (Lemma I): the number of different restrictions of the signings of S to C ∪ P, and to C ∪ P′, equals |S|. It also counts the multisets on which η is NOT injective on T18's S′ (so the hypothesis "on S" is needed).
- (14) **(★)**: for every ε ∈ W, every d = 3^j·e at which ε is bad and every g | e, the signing ε|C is not bad at g (for g = 1: its sum is not 0); and j ≥ j_1, with j > j_1 when C has two classes (Lemma W, first paragraphs).
- (15) |W| ≤ 4·X_W with X_W counted as the lemma defines it; for C of 3-split (10,2,2) **the three cases one by one**: case (1) at most 420; case (2): |Y| ≤ min(n_Q, n_Q′), and θ injective on Y, for Q and for Q′; case (3) at most 152, with at most 38 different signings of the class of ten; X_W ≤ 572 + m_Q.
- (16) Remark T: for the other C, X_W ≤ the number of its 3-split and Bad \ F_0 ≤ 6006 + 136 + 4·X + 544 (8966, 8950, 8934, 8910, others 8806); for C of 3-split (10,2,2) with a class of ten not of 3-split (6,2,2): |W| ≤ 2256 + 4·m_Q and Bad \ F_0 ≤ 8942.
- (17) Remark R″: if B is not one full group (4,4,4,4,2) at level 1 or 2 of 5: Bad \ F_0 ≤ 8966, and |S| + 4·m_Q + |N′(B)| ≤ 672 for C of 3-split (10,2,2); |S| ≤ 80 for (6,4,4,2,2) with both pairs in the class of six.
- Three runs: seed 21 (the builder as returned, with the named multisets), seed 22 (mode `deep`: moduli 3^4 to 3^6 times the other primes, **split level 2 or 3**), seed 23 (mode `p11`: **11 or 13 beside 3^3 or 3^4, 5 and 7**, in six cases of ten with the structure of the proofs on sixteen of the elements: (6,1^10) of 11 with (1^7) of 7 on the seven, or (4,1^12) of 13 with (1^5) of 5 on the five). The third line of each output lists, for every assertion, the number of multisets on which it was a real test and the largest values met. *Met:* 420 and 152 of cases (1) and (3); case (2) with |Y| = m_Q > 0; 672 and 8966 of Remark R″ NOT met (the largest met are on the lines); 8942 of Remark T (c) met by the named multiset on Z_945. NOT asserted: Remark R″ (c) on these runs (it is asserted in `fam_r.py`); anything above split level 3.

```
EOF
for s in 21 22 23; do grep -v "^named" rows1422-$s.out | sed -n '1,3p'; done
cat <<'EOF'
```

**`fam_r.py`** (the third referee's family, drawn at random; its own program counts all classes of placements): nine pairs on Z_2835 with the 3-tree (14,2,2), (10,2,2), (6,2,2), (2,2,2), the pairs dealt to the classes modulo 5 with sizes (4,4,4,4,2) (first run) or (6,4,4,2,2) (second run) and modulo 7 with sizes (4,4,2,2,2,2,2). ASSERTS: at most 8974; at most 8966 under (6,4,4,2,2) (Remark R″ (a)); a placement with 8974 has P and P′ filling one class of four modulo 5 and each of them inside a class of four modulo 7 (Remark R″ (c)). Its lines show that the conditions of (c) are not sufficient (placements with them and 8966). Output:

```
EOF
cat fam_r-41.out; cat fam_r-42.out
cat <<'EOF'
```

**`recount_own.py`** on T18's named multiset on Z_945 (Remark T (c); the count by `lib18.py` is on the named line of `rows1422-21.out`: BAD 8942, C of 3-split (6,4,4)):

```
EOF
cat recount_own-945.out; grep "^named 945 \[54" rows1422-21.out | cut -c1-330
cat <<'EOF'
```

**The referees' tests, from their reports, in their words** (I did not rerun or open their programs).
- The first (sixteen elements; its `u16ref.py` asserts the least divisor, the top levels, (Z), (CRT), Fact E16's sums, kinds and counts): "518794 multisets; 3026289 signings of N′ (half count), 357642 of them with more than one bad divisor." "Nineteen least divisors were reached"; "signings bad at 385, 455, 715, 1001, 5005, 1925, 2695, 3185, 4235, 7865 occurred in numbers. Their least divisor always had one or two primes, and never 13 together with 7 or 11."; "Fact E16: 72098 multisets had such a signing; the largest number met was 8 (kind (7): 8; kind (11): 2); both kinds together 0 times."; Lemma V: "never above 8".
- The second (the row; its `rowt.py` asserts the injectivity itself, (★) for every g | e, and the three cases): "22619 multisets"; "Split level 1: 18258; level 2: 3099; level 3: 1262"; "Largest values met. Bad \ F_0 8974 (57594) and nothing above it; S 136; S′ 204; W 2320; III \ F_0 2456; N′ 544."; "η is not injective on S′ in 863, 2646, 423 and 1797 multisets of my four runs"; ten elements: "At most 38 everywhere; 38 met for (6,2,2) only."
- The third (the trade): "23705 multisets with the first split (14,2,2) in five runs"; "Outside (4,4,4,4,2) the largest sum |S| + 4·m_Q + |N′(B)| met is 640 and the largest count met is 8934."; the family: "All 9630 classes of placements, up to the 48 symmetries of the tree, were counted", with 142 classes at 8974 and 1306 at 8966, and "Every one of the 142 has P ∪ P′ a class of four modulo 5 and each pair inside a class of four modulo 7."; "None has more than 57594."

**What stays unprobed** (by me, and by the referees according to their reports): split levels above 3; moduli with 125 or 343 in the row; 11 or 13 together with 81·5·7 beyond the run with seed 23; an exhaustive count of eighteen elements on any modulus; the family of placements under (8,4,2,2,2), (6,6,2,2,2), (10,2,2,2,2) as a whole; levels of 11 above 121 and of 13 above 169 for sixteen elements; whether 8966 is attained outside (4,4,4,4,2) with C of 3-split (10,2,2) (the largest counts met there are on the lines of (17)) and whether 8966 of case (i) is attained (8942 is).
EOF
} > r3.md
