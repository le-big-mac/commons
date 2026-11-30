#!/bin/bash
# R14a: puts part 3 of the text together; every output line is copied from the files by command
cd /home/agent3/lean/lift-check/even/rows18/r14a
{
cat <<'EOF'
## 3. The tests

All counts are exact, from the definition, over all signings (the half with first sign +, doubled). The counting is done by T18's counter `lib18.py` (copied into my folder: tensor basis of Z[ζ_d], a random integer functional as a screen, then the whole integer vector), except in `recount_own.py`, which is mine and shares no code with it (Φ_d by exact division of integer polynomials, the rows x^j mod Φ_d by recurrence, the whole vector for every signing). No program of mine met a failure of a statement. For each clause below: **asserted** means that a program stops if it fails; **met** means that the constant was reached by a count; otherwise it was only bounded from above.

**`recount_own.py`** (T18's multiset of Theorem R; the count by a second program):

```
EOF
cat recount_own.out
cat <<'EOF'
```

The same multiset in `rows1422.py` (by `lib18.py`), with the pieces of Proposition 1 (S1 is T18's S′; nA, nA2 are |N′(A)|, |N′(A′)|; W1 is |III \ F_0|; X is the number of ALL signings of (II(C) ∪ III(C)) \ F_0(C); sC, wC are |S′(C)|, |III(C) \ F_0(C)|; nQ, nQ2, n10 are n_Q, n_Q′, |N′(C_10)|; t10 is the number of Statement 10⁺ for the class of ten; `excs` is m_Q; `exc` is the first version's 2·min(n_Q, n_Q′) + 4·n_10):

```
EOF
grep "^named 2835 \[244" rows1422-6.out
cat <<'EOF'
```

So 8974 = 6006 + 136 + 2288 + 544 with T, S, W, N′(B) pairwise disjoint (BAD is the size of the union), |S| = 136 = |N′(A)| (Lemma I met), |W| = 4·572 (Lemma W met with m_Q = 0), t10 = 38 (Statement 10⁺ met), and the multiset is one full group (4,4,4,4,2) modulo 5 with the two pairs filling one class of four (Lemma H1 (a) met: 136 + 0).

**`tables_r2.py`** (no counting): ASSERTS the arithmetic of Lemma W (the largest sum of T14's columns outside (10,2,2) is 570; 420 + 152), of Lemma H1 (every (4,4,4,4,2) less one element in each of two classes has two classes with 5 or 3 elements together; 136 against 48 and 42) and of Theorem R (8966; 8294 + 680 = 8974). T14's two columns are typed into it from T14's table (24 rows). Its whole output:

```
EOF
cat tables_r2.out
cat <<'EOF'
```

**`u16.py`** (Lemma U16 and Fact E16; multisets of sixteen elements on moduli prime to 3). Two builders: `blocks` (for every prime power a random partition into blocks, each block on one residue or spread over residues, second and third digits likewise; 23 moduli made of 5, 25, 125, 7, 49, 11, 13) and `tmpl` (the structures of the proofs, from `tmpl16.py`: one full group of 7 with single elements and the residues modulo 5 that make its N_7x signings; the four structures of 11 (the two with elements outside the group on Z_121) with the residues modulo 5, and for (6,1^10) also modulo 7 and modulo both, that make their signings; (4,1^12) of 13; (5,5,2,2,2) with the fives as full groups modulo 25; the heavy structures of 5 with (4,2^6) of 7; two full groups of 7 modulo 49; combined prime by prime, with one or two residues redrawn in a third of the cases). For every multiset and every signing η outside F_0 that is bad at some divisor d > 1 of the modulus it ASSERTS: **one member of D(η) divides all the others** (Lemma U16); if η is bad at some d prime to 5, its sum is ±14 or ±4 (Fact E16); if η is bad at 5, 25 or 125, it is bad at no d prime to 5 and has sum ±10 (the first step of case (I)); and for every multiset: at most 10 signings outside F_0 are bad at some d prime to 5, at most 8 of them at 7 or 49, at most 2 others (Fact E16); |N′| ≤ 136 (T16's). *Met:* 136; of the 10 of Fact E16 only 8. *Asserted on what:* the line "least divisors" gives, for each least divisor that occurred, the number of signings (half count) for which the assertion of Lemma U16 was not empty. NOT reached by any built multiset: a least divisor with three primes; a least divisor 91 or 143; so the branches of the proof of Lemma U16 for those are tested only in that no counterexample appeared. Outputs (first, second and fourth line of each of the three runs):

```
EOF
sed -n '1,2p;4p' u16-tmpl-2.out
sed -n '1,2p;4p' u16-blocks-3.out
sed -n '1,2p;4p' u16-tmpl-5.out
cat <<'EOF'
```

**`rows1422.py`** (the row; multisets of eighteen elements with the 3-split (14,2,2) on Z_(3^k·m), k from 2 to 5, split level 1 or 2; the class of fourteen a random 3-tree, mostly (10,2,2), (6,2,2), (2,2,2), in nine pairs or free; the residues modulo 5 or 25 by one of the five heavy structures (the two pairs of the first split placed in one class, in two classes, as a class of two, or split over two classes) or started from fourteen other size lists; modulo 7 from (4,4,2^5), (6,2^6) and ten other size lists; now and then 11 or 13; for each prime other than 3 one residue redrawn with probability 0.12; and the named multisets of T18's `extra_rows.txt` that have this 3-split). For every multiset it ASSERTS the statements of this text:
- (1) |T| = 6006; Bad \ F_0 ≤ 6006 + |S| + |W| + |N′(B)| (Proposition 1). *Met:* 6006 always.
- (2) **|S| ≤ min(|N′(A)|, |N′(A′)|)** (Lemma I). *Met* (136 = 136 above).
- (9) for C of 3-split (10,2,2): **|W| ≤ 4·(572 + m_Q)** (Lemma W). *Met* with m_Q = 0 and with m_Q = 8 (|W| = 2320; the line of the last run counts the multisets with equality). For the other C: |W| ≤ 4·X and X ≤ 570 with X counted as ALL signings of (II(C) ∪ III(C)) \ F_0(C) (more than the lemma's X_W: a stronger assertion). Whether 570 itself was met is not printed.
- (10) for C of 3-split (10,2,2): **|S| + 4·m_Q + |N′(B)| ≤ 680** (Theorem R (ii)). *Met* (680, under (4,4,4,4,2)).
- (11) for B one full group (4,4,4,4,2) at level 1 or 2 of 5 and C of 3-split (10,2,2): **|S| + 4·m_Q ≤ 136** (Lemma H1 (c); *met*); in all three versions also: m_Q = 0 (in the form exc = 0) if C misses a class, and |S| ≤ 16 if C meets all five (Lemma H1 (a), (b)); in the second and third version: |N′(A)| ≤ 10 when A meets all five classes and two of its classes have 3 or 5 elements together (Lemma V in place; 8 met).
- (12) **Bad \ F_0 ≤ 8974** (Theorem R). *Met.* And |N′(B)| ≤ 544, ≤ 512 when B is not one full group (4,4,4,4,2) at level 1 or 2 of 5 (T18's; both met).
- (3) to (8), the clauses of the FIRST version of this text, which hold and are not needed now: t10 ≤ 38 (Statement 10⁺; met) and |T(C)| = 420, sC ≤ 2·min(n_Q, n_Q′), wC ≤ 4·(38 + n_10); |S| + 4·exc + |N′(B)| ≤ 690; for B heavy: |S| + 4·exc ≤ 146, 178, 208, 210, 206; |S| ≤ 16 for P, P′ inside two different classes of at least four, |S| ≤ K + 16 inside one class; |S| ≤ 96 otherwise; |N′(A)| ≤ 28 for A = (5,5,2,2,2), ≤ 102 when A misses a class; exc = 0 when C misses a class, has at most nine elements in each and five or more in at most one.
- Assertions (9) to (12) are in the third version of the program only, that is in the run with seed 6; the runs with seed 2 (first version: (1) to (5)) and with seeds 3 and 4 (second version: (1) to (8)) asserted Bad \ F_0 ≤ 8984 only; the largest Bad \ F_0 and the largest |W| that they met are on their lines below (`BAD`, `W`).
- NOT asserted: Lemma N18 (c), (d) themselves; anything for split levels above 2. *Not met:* 8966 of Theorem R (i) (the largest Bad \ F_0 met for a C of another 3-split is on the lines "best for" of the output files); 680 outside (4,4,4,4,2).

The run with seed 6 (third version; `rows1422-6.out`; "22 named" is the number of lines read from T18's file, of which the 6 with this 3-split were checked; the third line keeps the heading of the second version and has the entries of (9) to (11) and of the 512 too):

```
EOF
grep -v "^named" rows1422-6.out | sed -n '1,8p'
cat <<'EOF'
```

The runs with seeds 2 (first version), 3 and 4 (second version), their first two lines without the named ones (`rows1422-2.out`, `-3.out`, `-4.out`):

```
EOF
grep -v "^named" rows1422-2.out | sed -n '1,2p'
grep -v "^named" rows1422-3.out | sed -n '1,2p'
grep -v "^named" rows1422-4.out | sed -n '1,2p'
cat <<'EOF'
```

**`small16.py`**, three parts. `V`: multisets of sixteen elements that are one full group at level 1 or 2 of 5 with two classes of 3 or 5 elements together, the residues at 7, 11, 13 from the templates or by blocks; ASSERTS |N′| ≤ 10 (Lemma V; 8 met, 10 not). `V5` (a lemma of the first version, not needed now): one group (5,5,2,2,2) at level 1 of 5; ASSERTS |N′| ≤ 28. `10`: multisets of ten elements with a random 3-tree on Z_(3^k), Z_(3^k·5), Z_(3^k·7), Z_(3^k·35); ASSERTS |(II ∪ III) \ F_0| ≤ 38 (Statement 10⁺; met, for the 3-split (6,2,2)) and |N′| ≤ 2 (N1's). Outputs:

```
EOF
sed -n '1p' small16-V-2.out; sed -n '2p' small16-V-2.out | cut -c1-110
cat small16-V5-3.out
cat small16-10-1.out
cat <<'EOF'
```

Short trials of every program (15 to 60 seconds; their outputs were read and not kept) passed before the runs printed here; the one exception is the first trial of `rows1422.py`, which stopped at an error of its builder (part 7).

**Not tested by any program of mine:** (Z), (D7), (CRT) as statements of their own (they enter Fact E16 and Lemma U16, whose conclusions are asserted); the types of Lemma U16 (II) one by one; the three cases (1), (2), (3) of Lemma W one by one (their sum is asserted); T14's Statement N12⁺ on twelve-element multisets of their own; moduli with 11 or 13 in the row test beyond a few; T14's 570 on fourteen-element multisets of their own (only on the classes C that the row test built).
EOF
} > r3.md
