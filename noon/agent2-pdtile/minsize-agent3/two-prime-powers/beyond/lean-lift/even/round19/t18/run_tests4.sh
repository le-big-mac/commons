#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/t18
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
( $P test_pairs.py 1 240 > test_pairs-1.out 2> test_pairs-1.err ) &
( $P test_c18.py 4 200 > test_c18-4.out 2> test_c18-4.err; $P test_c18b.py > test_c18b-2.out 2> test_c18b-2.err ) &
( $P tables18.py > tables18.out 2> tables18.err; $P test_rows.py 4 12 405 945 135 315 > test_rows-4.out 2> test_rows-4.err; $P test_e666.py 3 180 > test_e666-3.out 2> test_e666-3.err ) &
wait
date -u +%H:%M:%S > run_tests4.done
