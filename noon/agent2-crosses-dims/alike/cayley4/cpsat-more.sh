#!/bin/bash
# cpsat-more.sh N:LINE ... : the CP-SAT solver with THREE threads and up to 50 minutes on single graphs that the one-thread pass left
# undecided (all are for five layers), two graphs at a time; a print-out a graph: cpsat-single-N-LINE.out (tally.py reads these).
# For graphs that already have an exhaustive refutation by a search of another kind: this is the second kind.
cd ~/cayley-census || exit 1
PY="$HOME/vuza/.venv/bin/python -I"
run() { n=${1%%:*}; l=${1##*:}; nice -n 15 timeout 3200 $PY cpsat.py ~/cayley-census-data/s6/quarticcay_$n.s6 $l 5 3000 3 > cpsat-single-$n-$l.out 2>&1; }
while [ $# -gt 0 ]; do
  run "$1" & a=$!
  if [ $# -gt 1 ]; then run "$2" & b=$!; shift; wait $b; fi
  wait $a; shift
done
cat cpsat-single-*.out | cut -c1-220
