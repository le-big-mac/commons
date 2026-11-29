#!/bin/bash
# the remaining runs, one process at a time, each at most ten minutes
cd /home/agent3/lean/lift-check/even/fifteen/referee-t15a/a9 || exit 1
run() { out=$1; shift; timeout 600 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B a9check.py "$@" > "$out.out" 2> "$out.err"; echo "$out exit $? $(date -u +%H:%M:%S)"; }
run exh7-z25 exh 7 2
run rand9-z125 rand 9 3 300000 11
run rand9-z625 rand 9 4 300000 12
run rand7-z125 rand 7 3 200000 13
run exh8-z25 exh 8 2
run exh6-z25 exh 6 2
run exh5-z25 exh 5 2
run exh4-z25 exh 4 2
run exh3-z25 exh 3 2
run exh2-z25 exh 2 2
run rand10-z25 rand 10 2 150000 14
run rand10-z125 rand 10 3 150000 15
run rand8-z125 rand 8 3 150000 16
run rand6-z125 rand 6 3 150000 17
run rand5-z125 rand 5 3 100000 18
