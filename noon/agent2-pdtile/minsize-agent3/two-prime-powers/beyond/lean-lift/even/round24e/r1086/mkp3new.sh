#!/bin/bash
# The part "Tests ADDED AFTER THE REPORTS" of part 3: every count is a line of an output, copied by this script.
cd /home/agent3/lean/lift-check/even/round24e/r1086 || exit 1
blk() { echo '```'; cut -c1-330; echo '```'; }
blkw() { echo '```'; cut -c1-520; echo '```'; }
{
echo
echo '### Tests ADDED AFTER THE REPORTS (programs of mine; exact counts unless floating point is named; every block is copied from an output by `mkp3new.sh`)'
echo
echo '**(6) The multisets of the two referees, recounted by my counter** (`pieces86.py` in its present form, with all its assertions). Referee r1086a'"'"'s multiset of the row on Z_3645 with |III°| = 60576; referee r1086b'"'"'s twelve pairs on Z_467775 with 3192524; the same twelve pairs modulo 8505:'
cat pieces86-ref60576.out pieces86-ref3192524.out pieces86-ref8505.out | blk
echo 'The second method (`second86.py`, floating point) has the same totals and the same numbers by divisor for these three: its lines are the last three of the block of `second86.out` in (0).'
echo
echo '**(7) The two triples of referee r1086a, recounted** (`t_iii86.py … given X Y Z`: the exact |𝒯| with its three parts, and the frame with the actual numbers; on Z_1215 and on Z_8505):'
{ head -2 t_iii86-given-60576.out; head -2 t_iii86-given-60656.out; } | blk
echo 'The family with the residues of that triple (`t_iii86.py 1215 1 1 family2`: X = (6,2,2) with five pairs in the five classes of 5; Y = (4,2,2) with the residues 0, 1, 0, 0 on its class of four and 0, 1 on each pair, or all in one class of 5; Z = (2,2,2) in one class of 5 or with 0, 1 on each pair; all orders of the four levels among 1, …, 5; every triple with all assertions, the bound with the brackets counted once among them; `once in play` is the number of triples with N′(X) ≠ ∅, O(Z) ≠ ∅ and j_Y ≤ v_Z < j_X):'
cat t_iii86-family2.out | blkw
echo
echo '**(8) Clause (once) (statement 9): the evaluation and the tests.** `iiibound86.py 0 once`, `iiibound86.py 2 once`, `iiibound86.py 2 once spread` (the first line, the three largest values, the last line):'
for f in iiibound86-0-once.out iiibound86-2-once.out iiibound86-2-once-spread.out; do head -1 $f; grep '^value' $f | head -3; tail -1 $f; done | blk
echo 'Random triples with the present form of `t_iii86.py` (it asserts the bound of 𝒯_C with the brackets counted once, and |𝒯| ≤ 61376, on every triple), and the built triples of (2), which were run again:'
for f in t_iii86-405-126.out t_iii86-135-125.out t_iii86-81-122.out t_iii86-1215-127.out; do head -1 $f; done | blkw
echo
echo '**(9) Statement S15982 (statement 10) and the row with each argument (statement 11).** `lib86.py` forms the largest weighted sum of N_5 over all ways to lay Z and the rest in a full group of the three lists of sixteen and of the two lists of fourteen; `sprime86.py` asserts 6720 and 6300 for them, 7280 and 6390, and for every placement SX ≤ 7280, SY ≤ 6390, SX + SY + SZ ≤ 15982 in the form WIDE. The last five lines of `sprime86.py 61472 96 22 1` (referee r1086b'"'"'s argument alone), `sprime86.py 61376` (referee r1086a'"'"'s alone), `sprime86.py 61376 96 22 1` (both), `sprime86.py 60176 96 22 1` (both, N′(X) = ∅):'
for f in sprime86-61472-wide.out sprime86-61376.out sprime86-61376-wide.out sprime86-60176-wide.out; do tail -5 $f; done | blk
echo 'By the list, with both arguments (`sprime86.py 61376 96 22 1`, the thirteen lines):'
head -13 sprime86-61376-wide.out | blk
echo 'Remark V (V5) and what the two arguments change in the variants: `sprime86.py 61472 96 22 0 noprop`, `… 0 returned` (N24'"'"'s numbers without its Propositions T24 and P24, and as N24 was returned), `sprime86.py 61376 96 22 1 noprop`, `sprime86.py 61472 96 30 1` and `sprime86.py 61376 96 30 1` (without Remark N14′, with the arguments), `sprime86.py 61376 118 22 1` (without Remark N16′): three lines of each:'
for f in sprime86-v5-noprop.out sprime86-v5-returned.out sprime86-v5-noprop-both.out sprime86-v2-wide.out sprime86-v2-both.out sprime86-v1-both.out; do tail -5 $f | grep -v '^placements' | grep -v '^B not heavy'; done | blk
echo 'The four lines of (V5) by list (`sprime86.py 61472 96 22 0 noprop`):'
grep -E '^\((12, 4, 4, 2, 2|14, 4, 2, 2, 2|16, 2, 2, 2, 2|12, 6, 2, 2, 2)\)' sprime86-v5-noprop.out | blk
echo 'Statement S15982 on multisets of twenty-four elements (`t_s86.py` in its present form ASSERTS for EVERY multiset, heavy or not: the sum of (a) for S_X is at most 7280, that for S_Y at most 6390, and the three sums together at most 15982; `max sum SX`, `max sum SY` are the largest sums met, `max nXZ`, `max nYZ` the largest N′ of the two unions; the second line of each run counts the kinds of the two unions). The new mode `second` (on Z_75): a union inside ONE class of B at 5 that is one full group of even sizes at 25, Y ∪ Z the class of fourteen of (14,4,2,2,2) or X ∪ Z the class of sixteen of (16,2,2,2,2); then the modes of (4) again, with other seeds:'
for f in t_s86-25-143-second.out t_s86-5-141-heavy.out t_s86-25-144-heavy.out t_s86-35-142-heavy.out t_s86-35-151-seven.out t_s86-385-152-n14.out t_s86-35-147-any.out; do head -2 $f; done | blkw
echo 'End to end, with the sharper assertions of `pieces86.py` (`t_row86.py 83 50`):'
cat t_row86-83.out | blk
echo
echo '**(10) Which outputs are older than the present form of their program or of the library** (by file times, `older86.sh`: an output is listed if `lib86.py` or its program was changed after it was written; the programs were changed after the reports only by ADDING assertions, options and modes, and `lib86.py` by adding `wmax`, the option `wide` of `sbound`, and moving `vecs`; the copies of the five changed files as they were when the text was returned are kept as `*.as-returned.py`):'
bash older86.sh | blk
echo '(`lift86-walk25-r63.out` is not in the list by its file time, but its run had started before the last change of `lift86.py`, which added a printed line to another mode.)'
echo 'The false alarm of part 7: the present `t_s86.py` builds the two sets anew for each multiset, and every error file is empty; file times cannot show that the runs of (4) came after that repair (referee r1086b); the runs of (9) did, being of today'"'"'s chain after the reports.'
} > text-3new.md
wc -c text-3new.md
