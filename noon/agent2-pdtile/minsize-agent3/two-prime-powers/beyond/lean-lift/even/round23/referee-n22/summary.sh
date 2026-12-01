#!/bin/bash
# prints the numbers that the report quotes, from the output files
cd /home/agent3/lean/lift-check/even/round23/referee-n22/ || exit 1
echo "== search runs (END lines)"
for f in sA-17017-*.out s2-*.out s3-*.out s4-*.out; do [ -s "$f" ] && grep -h "^END" "$f" | sed 's/multisets checked (every clause of rcheck asserted, none failed)/checked/' | cut -c1-150; done
echo "== sum of the multisets checked by rsearch runs"
cat sA-17017-*.out s2-*.out s3-*.out s4-*.out 2>/dev/null | grep "^END" | awk '{s += $NF; k += 1} END {print k, "runs,", s, "multisets"}'
echo "== tops"
for f in sA-17017-*.out s2-*.out s3-*.out s4-*.out; do [ -s "$f" ] || continue; echo "-- $f"; grep -h "top A \|top Nprime \|top not heavy \|top N7 \|top N11 \|top N13 \|top N17 \|top N19 \|top N23 \|top A11 \|top A13 \|top A17 \|top Lprime\|top Remark D\|top pure5" "$f" | sed 's/\[.*//' | tr '\n' ';' | cut -c1-330; echo; grep -h "top A under\|top heavy\|top T higher\|top T rest" "$f" | sed 's/\[.*//' | grep -v " 0 *$" | tr '\n' ';' | cut -c1-700; echo; done
echo "== errors"
for f in *.err; do [ -s "$f" ] && { echo "ERR $f"; tail -2 "$f" | cut -c1-300; }; done
echo "== other outputs"
for f in rcross.out rbuilt3.out rexh-10.out rexh-8.out r16-*.out rf22-*.out rs22-*.out; do [ -s "$f" ] && { echo "-- $f"; tail -4 "$f" | cut -c1-700; }; done
