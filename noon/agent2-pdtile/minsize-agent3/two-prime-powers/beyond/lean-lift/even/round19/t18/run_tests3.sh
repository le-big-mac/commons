#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/t18
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
( $P tables18.py > tables18.out 2> tables18.err; $P test_rows.py 3 12 405 945 135 315 > test_rows-3.out 2> test_rows-3.err ) &
( $P test_c18.py 3 300 > test_c18-3.out 2> test_c18-3.err ) &
wait
date -u +%H:%M:%S > run_tests3.done
