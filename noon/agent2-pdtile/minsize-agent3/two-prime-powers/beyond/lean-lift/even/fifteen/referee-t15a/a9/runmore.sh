#!/bin/bash
# further runs, one process at a time, each at most ten minutes
cd /home/agent3/lean/lift-check/even/fifteen/referee-t15a/a9 || exit 1
run() { out=$1; shift; timeout 600 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B a9check.py "$@" > "$out.out" 2> "$out.err"; echo "$out exit $? $(date -u +%H:%M:%S)"; }
run exh10-z5 exh 10 1 all
run exh7-z5 exh 7 1 all
run rand10b-z25 rand 10 2 600000 24
run rand10b-z125 rand 10 3 600000 25
run rand10b-z625 rand 10 4 300000 26
run rand9b-z125 rand 9 3 700000 21
run rand9b-z625 rand 9 4 700000 22
run rand7b-z625 rand 7 4 200000 23
