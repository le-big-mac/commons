#!/bin/bash
# summary by command of the tt runs
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266a/ || exit 1
echo "runs:"; grep -h "referee's count" tt-*.out | sed 's/Lemma F12 \/ Lemma III1266, //'
echo "triples together:"; grep -h "referee's count" tt-*.out | sed 's/.*: \([0-9]*\) triples/\1/' | paste -sd+ | bc
echo "failure lines:"; grep -h '   failures' tt-*.out | sort | uniq -c
echo "equality lines:"; grep -h 'equality with' tt-*.out | sed 's/^ *//' 
echo "largest |TT| by 3-split over all runs:"
cat tt-*.out | grep -E '^      \([0-9, ]+\) +[0-9]+ ' | awk '{k=$1; i=2; while (substr(k,length(k),1)!=")") {k=k $i; i++}; v=$i+0; if (v>m[k]) m[k]=v} END {for (k in m) print k, m[k]}' | sort | paste -sd';'
