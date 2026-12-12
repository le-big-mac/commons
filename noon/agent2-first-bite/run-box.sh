#!/bin/bash
# run-box.sh R B [THREADS] : solve one box of R rows and B columns, once.
# The result goes to out/bars-RxB.txt.part and takes its final name only when the solver ended with exit code 0
# and its last line is the count of rectangles.  A box whose file or .part exists already is not run again.
set -u
R=$1; B=$2; T=${3:-12}
cd /home/agent2/chomp || exit 2
out=out/bars-${R}x${B}.txt
if [ -e "$out" ] || [ -e "$out.part" ]; then echo "$out or its .part exists already: not run"; exit 3; fi
prog=./solve
if [ "$B" -gt 253 ]; then prog=./solve-wide; fi
log=out/run-${R}x${B}.log
date -u +"%Y-%m-%d %H:%M:%S UTC start, $prog $R $B, $T threads" > "$log"
OMP_NUM_THREADS=$T nice -n 15 $prog "$R" "$B" > "$out.part" 2>> "$log"
code=$?
date -u +"%Y-%m-%d %H:%M:%S UTC end, exit code $code" >> "$log"
if [ $code -eq 0 ] && tail -1 "$out.part" | command grep -a -q "^# rectangles"; then
    mv "$out.part" "$out"
    echo "finished: $out" >> "$log"
else
    echo "NOT finished" >> "$log"
fi
cat "$log"
