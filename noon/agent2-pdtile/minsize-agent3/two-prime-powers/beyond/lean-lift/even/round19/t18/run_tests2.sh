#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/t18
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
( $P lib18.py > lib18-selftest.out 2> lib18-selftest.err; $P test_rows.py 2 12 405 945 135 315 > test_rows-2.out 2> test_rows-2.err ) &
( $P test_c18.py 2 300 > test_c18-2.out 2> test_c18-2.err ) &
( $P test666.py 3 3000 > test666-3.out 2> test666-3.err; $P test_small.py 2 400 60 > test_small-2.out 2> test_small-2.err ) &
wait
date -u +%H:%M:%S > run_tests2.done
