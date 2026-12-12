#!/bin/bash
# looks-rows.sh : after the scores of sheet 3 (not part of it): the counts by length cut into one file for each number of rows,
# the summary by number of rows (byrows.out) and "one spread, cut at the width's own cap" for three to seven rows (capfit.out).
cd ~/chomp-rows || exit 1; PY="$HOME/vuza/.venv/bin/python -I"
for r in 3 4 5 6; do awk -F'\t' -v r=$r '$1==r' box6.hist > box6-$r.hist; done; awk -F'\t' '$1==7' box7.hist > box7-7.hist
$PY byrows.py 3:box6-3.tsv:box6-3.hist:100:250 4:box6-4.tsv:box6-4.hist:100:250 5:box6-5.tsv:box6-5.hist:100:250 6:box6-6.tsv:box6-6.hist:100:250 7:box7-7.tsv:box7-7.hist:70:140 > byrows.out
{ for r in 3 4 5 6; do $PY capfit.py box6-$r.tsv box6-$r.hist $r 100 250; done; $PY capfit.py box7-7.tsv box7-7.hist 7 70 140; } > capfit.out
wc -c box6-3.hist box6-4.hist box6-5.hist box6-6.hist box7-7.hist | tail -6
