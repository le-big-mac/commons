#!/bin/bash
# R1066: part 3 of the text, put together from the outputs (every count in it is copied from an output by this script).
# mkp3.long.sh is the first, longer form (its result: p3.long.md).
cd /home/agent3/lean/lift-check/even/round22/r1066 || exit 1
c() { cut -c1-"$1"; }
{
echo '## 3. The tests'
echo
echo 'All programs and outputs are in my folder; every run went through the wrapper (2 GB, one thread), none longer than fifteen minutes. The sets of bad signings by divisor are those of the counter `exactn.py` (integer forms; written by the reader of section 37, not by me), called through `lib66.py`; `exh81.py` uses its own rule for powers of 3; `second66.py` is a second method (complex floating point at three primitive roots, tolerance 1e-7: not exact arithmetic). **Every count in this part is copied from an output by a script (`mkp3.sh`); the blocks are lines of the outputs, shortened** (`p3.long.md` has them longer). Random and built families probe a bound from below; only the runs called exhaustive take every member of a family. `chk66.py` asserts the arithmetic of parts 0 to 2 (its output: "'"$(tr '\n' ';' < chk66.out | sed 's/;$//; s/;/; /g')"'").'
echo
echo '**(0) The counting done first.** The pairs search (the coordinator'"'"'s `twenty/annealpairs.py`, copied unchanged; first split held at (10,6,6); thirteen minutes each; each record recounted by the search from the definition):'
echo '```'
grep -h 'record' a-1066-42525.out a-1066-25515.out | sed 's/: \[.*\]  exact/: [...]  exact/'
echo '```'
echo 'Built multisets (`build66.py`; counted by `pieces66.py`, which ASSERTS that E lies in II, that a signing bad only at levels below j_0 is bad at a divisor prime to 3, and that E ∪ S′ ∪ III ∪ N′ is all of Bad \ F_0; `Np` is N′, `Sp` is S′, `SX` is S_X, `III` is III \ F_0, `IIIo` is III°, `union` the bad signings outside F_0). In this order: the planner'"'"'s multiset; the same with 11; the structure (12,4,2,2,2) at 5 on Z_8505 (modulo 7 as the planner'"'"'s); the same with the class of twelve (4,2,2,2,2) at 25 on Z_42525; that with 11 on Z_467775 (Remark B):'
echo '```'
{ grep -h 'j0' b-orig.out; grep -h 'j0' b-s12.out | head -1; grep -h 'j0' b-s12b.out | sed -n '1p;4p'; } | sed 's/   (.* s)$//; s/, SY [0-9]*, SZ [0-9]*, D [0-9]*, Sp_out [0-9]*//; s/, IIIonly [0-9]*//; s/^   j0 1, split (10, 6, 6), //'
echo '```'
echo 'The second counter on the last three (`second66.py`):'
echo '```'
grep -h 'bad signings' second66.out | sed 's/, pairs at \[.*\]:/:/; s/ of 4194304; 705432 of sum 0;/;/'
echo '```'
echo 'The two counters agree. Nothing above 836930 was met.'
echo
echo '**(1) The classes: Lemma L622, Lemma L10, and what is taken from Fact K and Lemma K6** (`t_l10.py`). `ten`: random multisets of ten elements (`free`: ten random residues; `mixed`: few residues, near each other modulo a divisor, with multiplicities). ASSERTED for each one: |N′| ≤ 2; |O\*| ≤ o\*; α(j_X) ≤ a_II; α(v) ≤ m_X for every v > j_X; for (7,3) at most one level ≥ j_X with a bad signing; for (6,2,2) all of Lemma L622 (equal sums at level j_X, at most 30 and 80 there; signings outside F_0 above j_X only at v_6 and at most 8; α(v) ≤ 80 below j_6, ≤ 40 at v_6, ≤ 32 elsewhere from j_6 on, ≤ 48 if O(X_6) = ∅). Seven runs (seed, family, modulus, multisets) and the largest values met in them, beside the numbers of Lemma L10 in brackets:'
echo '```'
for f in l10-free27.out l10-free81.out l10-free45.out l10-mixed243.out l10b-free27.out l10-free63.out l10-free315.out; do head -1 $f | sed 's/ of ten elements; ASSERTED.*//; s/^ten, //'; done | paste -sd';' | sed 's/;/; /g'
bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B agg66.py l10-free27.out l10-free81.out l10-free45.out l10-mixed243.out l10b-free27.out l10-free63.out l10-free315.out
echo '```'
echo '(In the first four runs the program asserted α(j_X) ≤ 254 for two classes; the assertion was then sharpened to the five numbers of Lemma L10, which the last three runs assert for each multiset; the last line of the table asserts them for the largest values met in all seven runs, which is the same thing. The numbers 40, 32, 48 of Lemma L622 (4) are asserted and not tracked as "met"; o\* is met only for (8,2), (6,4), (6,2,2), (4,4,2), apart from the two that are 0.) `ten622`: built multisets with 3-split (6,2,2), every assertion of Lemma L622; `six`: six elements (ASSERTED: |O| ≤ 2, no signing of O bad at a divisor prime to 3, one level v_K ≥ j_K, |Z_≥| ≤ 8, or 12 if O = ∅, and Fact K (iii)); the list is the largest |Z_≥| met by (3-split, O not empty), in the last of the three runs:'
echo '```'
for f in l10-622-1215.out l10-622-243.out; do head -1 $f | sed 's/; every assertion of Lemma L622 held//'; done
for f in l10-six405.out l10-six27.out l10-six135.out; do head -1 $f | sed 's/; ASSERTED.*//'; done | paste -sd';' | sed 's/;/; /g'
sed -n '2p' l10-six135.out | sed 's/^ *largest |Z_>=| met, by (3-split, O not empty): //' | c 330
echo '```'
echo
echo '**(2) Lemma F, clause by clause** (`t_frame.py`: random starts and climbs; for each triple of multisets 𝒯_A, 𝒯_B, 𝒯_C are counted exactly and held against the three bounds formed from the exact α, μ, v_Y, v_Z, j of that instance; ASSERTED: the three inequalities, α(v) ≤ 252 + n′ below j_X, |𝒯| ≤ 17104, and ≤ 16992 if N′(X) = ∅). `t_frame5.py` is the same on a family with N′(X) ≠ ∅ (X five pairs, one in each class modulo 5; ASSERTED: the same):'
echo '```'
for f in frame-pairs81.out frame-mixed135.out frame-pairs405.out frame-free27.out frame-mixed243.out frame-mixed315.out; do echo "$(sed -n '1p' $f | sed 's/; the three inequalities.*//; s/ in [0-9]* s / /') $(sed -n '2p' $f | sed 's/^ *//; s/bound met with equality in/equality in/')"; done
for f in frame5-pairs405.out frame5-mixed2835.out frame5-pairs2835.out; do echo "$(sed -n '1p' $f | sed 's/, [0-9]* of them with N.(X) not empty; the three inequalities.*//; s/ in [0-9]* s$//; s/ in [0-9]* s,/,/'); $(sed -n '2p' $f | sed 's/^ *//; s/, with (.*//')"; done
echo '```'
echo
echo '**(3) Lemma III1066.** The evaluation of the frame over all orders of the levels (`iiibound.py`; it ASSERTS, inside the evaluation, that more than 16992 needs N′(X) ≠ ∅, both O(Y) and O(Z) not empty and v_Y or v_Z below j_X); for each 3-split the bound with N′(X) empty / with |N′(X)| = 2:'
echo '```'
grep '^3-split' iiibound.out | sed "s/^3-split \(([0-9, ]*)\) *: at most \([0-9]*\) if N'(X) is empty, \([0-9]*\) if |N'(X)| = 2/\1: \2 \/ \3/" | paste -sd';' | sed 's/;/; /g' | fold -s -w 200
grep '^ASSERTED' iiibound.out
echo '```'
echo 'Built triples (`t_iii.py named`; T = |𝒯|, T_F the triples of 𝒯 whose three sums do not add up to 0; ASSERTED: T ≤ 17104, and T ≤ 16992 if N′(X) = ∅): the three orders with 16992, (4,4,2), two orders with v_Y below j_X; then twenty cases with N′(X) ≠ ∅ on Z_405:'
echo '```'
head -6 t_iii-named.out | sed 's/: Z_81 X.*: T = /: T = /'
echo "the twenty cases with N'(X) not empty (v_Y < v_Z < j_X): the largest T is $(grep "N'(X) not empty" t_iii-named.out | sed 's/.*: T = \([0-9]*\),.*/\1/' | sort -n | tail -1), the least $(grep "N'(X) not empty" t_iii-named.out | sed 's/.*: T = \([0-9]*\),.*/\1/' | sort -n | head -1)"
echo '```'
echo '**Is 17104 met? No: 16976 in that order** (`ext66.py`: a built triple in the order v_Y < v_Z < j_X with N′(X) ≠ ∅ and, for each sign pattern of a signing of Z_≥(Y), of Z_≥(Z), a prime of its own; with one prime each, then with four each; ASSERTED: the three bounds of Lemma F for this order, 10160, 4064, 2880). This count led to Remark F′:'
echo '```'
for f in ext66-11.out ext66-44.out; do echo "$(sed -n '1p' $f | sed 's/ (.*), /, /; s/:$//'): $(tail -1 $f | sed 's/^ *//; s/; the bound of the lemma is 17104 *(.*//')"; done
echo '```'
echo '**Exhaustive on powers of 3** (`exh81.py`: every multiset of ten and of six elements of Z_27, and of Z_81, up to its tree; its own rule for badness; T by inclusion and exclusion over the sets of levels; ASSERTED: T ≤ 16992 for every triple; on a power of 3, N′ is empty and e = 1). The line "by the 3-split" files a count vector under the 3-split of the first tree that has it:'
echo '```'
for f in exh27.out exh81.out; do sed 's/, at X \[.*//' $f | grep -v '^[0-9]* s$' | c 330; done
echo '```'
echo 'Random starts and climbs (`t_iii.py`; the same assertions; these do not reach 16992 by themselves):'
echo '```'
for f in iii-climb-pairs81.out iii-climb-pairs243.out iii-climb-pairs405.out iii-climb-mixed135.out iii-rand-free27.out iii-climb-mixed81.out; do echo "$(head -1 $f | sed 's/ counted in.*//; s/ seed [0-9]* mode//') (largest T $(sed -n '2p' $f | sed 's/largest T met: \([0-9]*\) .*/\1/'))"; done | paste -sd';' | sed 's/;/; /g' | fold -s -w 200
echo '```'
echo
echo '**(4) Lemma S1066 and Theorem R1066.** The list of Lemma S1066 (c) (`ff66.py`; ASSERTED: FF + 1408 + NB(s) ≤ 11054 for every triple of vectors, and FF ≤ 1000 outside the two lists named); its first line, the two lists, and its last lines:'
echo '```'
head -1 ff66.out | c 230
grep -h 's = (12, 4, 2, 2, 2)\|s = (14, 2, 2, 2, 2)' ff66.out | sed 's/^ *//' | c 230
tail -2 ff66.out
echo '```'
echo 'Multisets of the row (`t_s.py`; residues built with a random 3-tree, a chosen structure of 5 and few residues modulo the rest; families: `both` = a random triple of vectors of the list, so that both unions are large; `s12` = the same with s = (12,4,2,2,2) or (14,2,2,2,2); `heavy` = one full group (6,4,4,4,4); `rand` = random vectors; `one` = a triple of the list with one element of Z moved to another class modulo 5. ASSERTED for every multiset: Lemma S1066 (a) with the exact n_XY, n_XZ; n_XY, n_XZ ≤ 136, n_YZ ≤ 8; n ≤ 96 for a union that is not large and |S′| ≤ 2848 if not both are large; |S_X| ≤ FF + 320 and |S′| + |N′(B)| ≤ 10450 if both are; |S′| + |N′(B)| ≤ 11054; |III°| ≤ 17104; |E| = 103230; at most 131388 outside F_0). For each run: the multisets counted (those with both unions large), then the largest values met:'
echo '```'
for f in ts-both945.out ts-heavy945.out ts-rand945.out ts-s12-945.out ts-both1575.out ts-heavy3465.out ts-one945.out; do echo "$(head -1 $f | sed 's/ multisets with 3-split (10,6,6) counted in [0-9]* s (\([0-9]*\) of them with both unions large); every assertion held/ multisets (\1)/; s/^family //'): $(sed -n '2p' $f | sed "s/^ *largest values met: //; s/III outside F_0 and N': /III° /; s/; N': /; N′ /; s/S' (both large): /S′ both /; s/S' (not both large): /S′ not both /; s/S' + N' (both large): /S′+N′ both /; s/S' + N' (not both large): /S′+N′ not both /; s/S_X - FF (both large): /S_X−FF /; s/S_Y u D or S_Z u D: /S_Y∪D or S_Z∪D /; s/n_XY or n_XZ: /n_XY or n_XZ /; s/n_YZ: /n_YZ /; s/outside F_0: /outside F_0 /")"; done
echo '```'
echo 'So Lemma S1066 (a), (b) and the theorem are probed from far below (no S′ above 64 with a union that is not large; the largest count outside F_0 in these runs is far from the built 129264); only (c) is met closely: S′ = 1800 = FF in the family `s12`, and S_X = FF + 8 in the built multisets of (0).'
echo
echo '**(5) Remark F′** (added late). `iiibound.py sharp`: the evaluation with the last term of 𝒯_C counted once (ASSERTED inside: at most 16976 when v_Y and v_Z are both below j_X; more than 16992 only for (6,2,2) with N′(X) ≠ ∅ and exactly one of the two levels below j_X); `ext66b.py`: the built triple in the order v_Y < j_X < v_6 < v_Z, with one and with four primes for Y (ASSERTED: 10160, 512, 6400 for the three parts and 17072 in all); the built triple of (3) has T_C = 2752 = 2432 + 320, the bound of Remark F′ for its order. Then the frame runs with the sharper term (`R1066_SHARP=1`; ASSERTED: the three inequalities with the last term of Remark F′, and |𝒯| ≤ 17072):'
echo '```'
grep -h '^3-split (6, 2, 2)\|^ASSERTED' iiibound-sharp.out | c 240
for f in ext66b-10.out ext66b-40.out; do echo "$(sed -n '1p' $f | sed 's/ (.*), /, /; s/:$//'): $(tail -1 $f | sed 's/^ *//; s/; the bound of this order is 17072 *(.*//')"; done
for f in frame5s-pairs405.out frame5s-mixed2835.out frame5s-pairs2835.out; do echo "$(sed -n '1p' $f | sed 's/, [0-9]* of them with N.(X) not empty; the three inequalities.*//; s/ in [0-9]* s$//; s/ in [0-9]* s,/,/'); $(sed -n '2p' $f | sed 's/^ *//; s/, with (.*//')"; done
for f in frames-pairs81.out frames-mixed315.out; do echo "$(sed -n '1p' $f | sed 's/; the three inequalities.*//; s/ in [0-9]* s / /') $(sed -n '2p' $f | sed 's/^ *//; s/bound met with equality in/equality in/')"; done
echo '```'
} > p3.md
wc -c p3.md
