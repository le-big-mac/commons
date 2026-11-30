#!/bin/bash
# the tests, first run: three chains of processes at a time, each process through the cap script
cd /home/agent3/lean/lift-check/even/round19/t18
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
( $P tables18.py > tables18.out 2> tables18.err; $P test_c18.py 1 420 > test_c18-1.out 2> test_c18-1.err ) &
( $P test_rows.py 1 12 405 945 135 315 > test_rows-1.out 2> test_rows-1.err ) &
( $P test666.py 2 3000 > test666-2.out 2> test666-2.err; $P test_small.py 1 400 60 > test_small-1.out 2> test_small-1.err ) &
wait
date -u +%H:%M:%S > run_tests1.done
