#!/bin/bash
# T22: the block "The runs" of part 3: the first line of every output, verbatim, cut before the multiset that it names (the files hold the rest).
cd /home/agent3/lean/lift-check/even/round22/t22/ || exit 1
line() { printf -- '- `%s`: ' "$1"; head -1 "$2" | sed -e 's/ at (.*//' -e 's/, moduli \[[0-9, ]*\]//' -e 's/ (scaled from Z_\([0-9]*\)): \[[0-9, ]*\]/ (scaled from Z_\1)/' -e 's/\.  Largest values met by 3-split (multisets):$/./' | cut -c1-700; }
{
echo '**The runs** (for each run the first line of its output, verbatim but for the list of moduli, which stands in the heading of its block, and cut before the multiset that it names; the output files, with the largest values by 3-split and the multisets, are in the folder).'
echo
echo '*Single classes* (`test_small22.py SEED SECONDS R`; moduli Z_81, Z_243, Z_135, Z_405, Z_189, Z_567, Z_945, Z_1215; built from random trees of 3-splits or from small palettes of residues, each followed by neighbours):'
for r in 6 7 7b 8 10 12 14 15 17 19; do line "t-small-$r.out" "t-small-$r.out"; done
echo
echo '*The pair lemmas* (`test_pairs22.py`: pairs of classes from random trees or palettes on Z_81, Z_243, Z_729, Z_135, Z_405, Z_1215, Z_189, Z_567, each followed by a climb of 40 steps; then with an extremal class C fixed (T14'"'"'s best fourteen on Z_945, Z_2835, Z_8505; T12'"'"'s best twelve and N1'"'"'s ten on Z_135, Z_405, Z_1215, Z_945) and the other class built and climbed; `named_pairs22.py`):'
for f in t-p146-1.out t-p128-2.out t-p1010-3.out t-p146-seeded.out t-p128-seeded.out t-p1010-seeded.out; do line "$f" "$f"; done
sed -e 's/^/- `named_pairs22.py`: /' named_pairs22.out
echo
echo '*The rows of two odd classes* (`test_l22.py`, built multisets on Z_81, Z_243, Z_135, Z_405, Z_945, Z_1215; "def": counted from the definition over all 4194304 signings and, asserted equal, by pairs; "pairs": by pairs with a climb of 20 steps; "flat": mostly one residue at the primes other than 3, on Z_243, Z_405, Z_1215 and, by pairs, Z_729; `named_l22.py`, `named_l22b.py`: built multisets on Z_315 and Z_945):'
for f in t-l193-def.out t-l193-pairs.out t-l193-def-flat.out t-l193-pairs-flat.out t-l175-def.out t-l175-pairs.out t-l175-def-flat.out t-l175-pairs-flat.out t-l157-def.out t-l157-pairs.out t-l157-def-flat.out t-l157-pairs-flat.out; do line "$f" "$f"; done
sed -e 's/: Z_315, C = .*: II(C) has/: II(C) has/' -e 's/^/- `named_l22.py`: /' named_l22.out
sed -e 's/^/- `named_l22b.py`: /' named_l22b.out
echo
echo '*The rows* (`test_rows22.py`, moduli Z_135, Z_405, Z_945, Z_2835; every multiset counted over all 4194304 signings at every divisor):'
for f in t-rows-lem.out t-rows-built.out t-rows-all.out t-rows-even.out; do line "$f" "$f"; done
sed -e 's/: Z_15 \[[0-9, ]*\], first split/: first split/' -e 's/^/- `named_rows22.py`: /' named_rows22.out
echo
echo '*The table* (`tables22.py`, `rows_again.py`):'
grep -h "reproduced\|planner's printed table\|second time" tables22.out rows_again.out | sed -e 's/^/- /'
} > p3_runs.md
wc -l p3_runs.md
