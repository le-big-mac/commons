#!/bin/bash
# Part 3 of the text: every count is a line of an output of a program, copied here by this script (lines cut at 330 signs).
cd /home/agent3/lean/lift-check/even/round24e/r1086 || exit 1
blk() { echo '```'; cut -c1-330; echo '```'; }
blkw() { echo '```'; cut -c1-470; echo '```'; }
{
echo '## 3. The tests'
echo
echo 'All programs and outputs are in my folder; every run went through the wrapper (2 GB, one thread), one process at a time, none longer than fifteen minutes. The sets of bad signings by divisor are those of `exactn.py` (integer forms; the counter of the reader of section 37, not mine), called through `lib86.py`; the totals of (0) are by `twenty-four/exactmulti.py` (the coordinator'"'"'s; it uses the same forms). **Every count in this part is a line of an output, copied by a script (`mkp3.sh`); lines are cut at 330 signs (at 470 for the lines of `t_s86.py`).** Random and built families probe a bound from below; only `sprime86.py`, `iiibound86.py` and `over86.py family` take every member of a family. No program of mine uses floating point but `second86.py`, a second method for the totals of four multisets.'
echo
echo '**(0) The counting asked for first: the row'"'"'s best structure with a second level of 5, with single elements, with a second level of 7 and with 11.** The pieces (`pieces86.py`, which ASSERTS for each multiset: E lies in II; a signing bad at a level below j_0 is bad at a divisor prime to 3; E ∪ S′ ∪ III° ∪ N′ is all of Bad \ F_0; |E| = 393840; the numbers of Lemma III1086, of Lemma S1086 (c) for the placement, of N24 (b) for the list, and the 500952 of the theorem; `Np` is N′, `Sp` is S′, `III` is III \ F_0, `IIIo` is III°, `union` the bad signings outside F_0). In this order: the coordinator'"'"'s twelve pairs on Z_8505; the same with the class of fourteen one full group (4,4,2,2,2) modulo 25 (Z_42525); that with 11 (Z_467775):'
cat pieces86-base.out pieces86-best25.out pieces86-best11.out | blk
echo 'A second method for these three multisets and for the multiset of (2) (`second86.py`: for every divisor the sums of the signs at each residue times a primitive root, in complex floating point, zero below 1e-8; it shares no code with `exactn.py`; NOT exact arithmetic; it ASSERTS that its total and its numbers first bad at each divisor are those of the output of `pieces86.py`):'
cat second86.out | blk
echo 'All ways to put the seven pairs of the class of fourteen into five subclasses modulo 25 with sizes (4,4,2,2,2) or (6,2,2,2,2) (`lift86.py pairs25`, totals by `exactmulti.py`):'
grep -v '^BEST' lift86-pairs25.out | blk
echo 'With 11: the twelve pairs in eleven classes, each choice of the pair that shares a class (`lift86.py eleven`; the first and the last three lines):'
{ head -1 lift86-eleven.out; tail -3 lift86-eleven.out | grep -v '^BEST'; } | blk
echo 'Single elements at the second level of 5 (`lift86.py walk25`: each step gives one or two of the twenty-four elements a new second digit of 5 and keeps the multiset if its exact total is not smaller; the first walk starts at the best pairs, the two others at twenty-four random digits; a walk probes, it bounds nothing):'
for f in lift86-walk25-best.out lift86-walk25-r62.out lift86-walk25-r63.out; do grep -v '^BEST' $f | grep -v '^  step' ; done | blk
echo 'The second level of 7 (`lift86.py pairs49`: second digits of 7 at random, half of the multisets as pairs, half with every element its own digit; the structure (4,4,4,4,4,2,2) at 7 has no class of seven elements, so no group at the level of 49 can be full):'
cat lift86-pairs49.out | blk
echo
echo '**(1) The evaluation of the frame (Lemma III1086).** `iiibound86.py 0` and `iiibound86.py 2`: for each 3-split of X and each kind of Y the largest value over all orders of the levels (the first six lines of each list), then the largest values with their terms (in the lines "value": the total, the 3-split of X, the kind of Y, j_X, j_6, v_6, whether O(X_6) ≠ ∅, j_Y, a_Y, v_Z; then the terms 𝒯_A, 𝒯_B, the first term of 𝒯_C, and the two terms with n′; 8 stands for "no such level"):'
{ head -7 iiibound86-0.out; grep '^value' iiibound86-0.out | head -4; grep -E '^largest|^ASSERTED' iiibound86-0.out; } | blk
{ head -7 iiibound86-2.out; grep '^value' iiibound86-2.out | head -4; grep -E '^largest|^ASSERTED' iiibound86-2.out; } | blk
echo 'The same evaluation with the kind (Y1) taken without the reduction of the proof (`iiibound86.py 0 full`, `iiibound86.py 2 full`: the first and the last line of each):'
{ head -1 iiibound86-0-full.out; tail -1 iiibound86-0-full.out; head -1 iiibound86-2-full.out; tail -1 iiibound86-2-full.out; } | blk
echo
echo '**(2) Lemma F86, Lemma III1086, Fact W8 and the numbers of Lemmas L10, L622, L8, K6 on triples** (`t_iii86.py`: X, Y, Z from random trees of classes modulo the power of 3, with residues at 5 or 7 from small pools, a quarter of the X, where 5 divides the modulus, with two elements in each of the five classes of 5; for every triple the exact |𝒯_A|, |𝒯_B|, |𝒯_C| are ASSERTED to be at most the three bounds of Lemma F86 formed with the actual α, a(κ), ZB_Y, qb_Z, μ, n′, w_Y of the triple; |𝒯| ≤ 61472, and ≤ 60176 if N′(X) = ∅; and for the three classes: the numbers of Lemma L10 by the 3-split of X, of Lemma L622 for (6,2,2), the clause on (7,3), "every signing of O(Y) has one level ≥ j_Y", |O(Y)| ≤ 8 (≤ 4 for (6,2)), "at most 24 of sum 0 at levels ≥ m_Y", Fact W8 by the 3-split and "w_Y ≤ 24 if O(Y) ≠ ∅ and Y is not (6,2)", |O(Z)| ≤ 2 on one level, qb_Z). `np>0` is the number of triples with N′(X) ≠ ∅, `maxnp` the largest |𝒯| among them:'
for f in t_iii86-27-21.out t_iii86-81-22.out t_iii86-243-23.out t_iii86-729-24.out t_iii86-135-25.out t_iii86-405-26.out t_iii86-1215-27.out t_iii86-189-28.out t_iii86-945-29.out t_iii86-2835-30.out; do head -1 $f; done | blk
echo 'Fact W8: the largest w_Y met for each 3-split of Y (the line of the run on Z_81 and of the run on Z_1215):'
{ sed -n 2p t_iii86-81-22.out; sed -n 2p t_iii86-1215-27.out; } | blk
echo 'Built triples (`t_iii86.py 81 1 1 built` and `… 405 1 1 built`): the triple of Lemma III1086; two other orders of the levels; on Z_405 the same three (where the first X happens to have five pairs in the five classes of 5) and four triples with N′(X) ≠ ∅ and the levels of Y and Z below j_X. "frame" is the bound of Lemma F86 with the actual numbers, term by term:'
cat t_iii86-built-81.out | blk
cat t_iii86-built-405.out | blk
echo '**Above the tree'"'"'s number** (`over86.py family`: X = (6,2,2) with its class of six (2,2,2), five pairs in the five classes of 5; Y = (4,2,2) and Z = (2,2,2), each in one class of 5; all orders of the four levels among 1, …, 5 on Z_1215; then `over86.py multiset …` makes the multiset of twenty-four elements of the best order on Z_3645, counted by `pieces86.py`):'
{ cat over86-family.out; cat over86-family-values.out; } | blk
{ grep -v '^MULTISET' over86-multiset.out; cat pieces86-over.out; } | blk
echo 'A random search in a wider family (`over86.py random`: X five pairs in the five classes of 5, Y four pairs, Z three pairs, Y and Z in one class of 5, each class with a random tree of classes modulo 243; exact |𝒯| for each triple). It met nothing above 60176 and so did not find the 60416 of the family above either: it bounds nothing.'
head -1 over86-random-92.out | blk
echo
echo '**(3) Lemma S1086 (c), (d) and the sums of the theorem** (`sprime86.py 61472`: every placement of every heavy list; the placement with the largest SX + SY + SZ of each list; ASSERTS the sums). Then the last lines of `sprime86.py 60176` (Theorem R1086 (iii)):'
cat sprime86-61472.out | blk
tail -4 sprime86-60176.out | blk
echo 'Remark V (`sprime86.py 61472 118 22`, `… 61472 96 30`, `… 61472 118 30`, `… 60176 96 30`, `… 60176 118 30`: three lines of each):'
for f in sprime86-v1.out sprime86-v2.out sprime86-v3.out sprime86-v2b.out sprime86-v3b.out; do tail -5 $f | grep -v '^placements' | grep -v '^B not heavy'; done | blk
echo
echo '**(4) Statement C86 and Lemma S1086 on multisets of twenty-four elements** (`t_s86.py`: X, Y, Z in the classes 0, 1, 2 modulo 3 on Z_(3M); S′ is counted from the definition, as the signings outside sum 0 with class sums not all equal that are bad at 3e for some e | M, by the integer forms; N′(X ∪ Z) and N′(Y ∪ Z) are counted over all signings. ASSERTED for every multiset: for ε ∈ S′, (ε|X, −ε|Z) ∈ N′(X ∪ Z) if the sums differ, and the like for Y ∪ Z (Statement C86); the three inequalities of (a) with the actual sets; n_XZ ≤ 136, n_YZ ≤ 34; and in the mode `heavy` (a random heavy list, a random placement, three quarters of them with a union that is a full group or lies in one class; the second digits of 5 and the residues at 7 or 11 from small pools, with pairs): n_XZ and n_YZ at most the numbers of (b); for a full group N_5 has 128, 120, 112 or 32, 30 signings, at most 8 others, or others with fourteen equal signs only; the sums of (a) at most SX, SY, SZ of (c). `min spare` is the least of bound minus exact count; `max nXZ small`, `max nYZ small` the largest N′ of a union that is not a full group at level i):'
for f in t_s86-5-41-heavy.out t_s86-35-42-heavy.out t_s86-25-43-heavy.out t_s86-175-44-heavy.out t_s86-55-45-heavy.out t_s86-35-47-any.out t_s86-5-48-any.out t_s86-77-49-any.out; do head -1 $f; done | blkw
echo 'Two more modes, both with a heavy B: `seven` (on Z_105: one of the two unions is laid as one full group of even sizes at 7, (4,2,2,2,2,2,2) or (2,2,2,2,2,2,2), so that it has signings of N′ at 7 whatever its placement at 5) and `n14` (on Z_1155: Y ∪ Z is the multiset of fourteen elements of T14'"'"'s Remark N14′ with 22 signings in N′, cut into Y and Z at random, and X is laid so that B is heavy):'
for f in t_s86-35-51-seven.out t_s86-385-52-n14.out; do head -1 $f; done | blkw
echo 'The theorem end to end (`t_row86.py`, on Z_2835: X, Y, Z from random trees of classes at the levels 2 to 4 of 3, four fifths of the multisets with a random placement under a random heavy list, residues at 7 from a small pool; every multiset goes through `pieces86.pieces` with all its assertions; the two runs):'
cat t_row86-81.out t_row86-82.out | blk
echo 'The largest S′ of the run on Z_15:'
sed -n 2p t_s86-5-41-heavy.out | blk
echo
echo '**(5) The arithmetic** (`chk86.py`):'
cat chk86.out | blk
} > text-3.md
wc -c text-3.md
