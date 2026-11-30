#!/bin/bash
cd /home/agent3/lean/lift-check/even/round19/t18
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
( $P fam666.py 1 150 6,4,4,2,2 > fam666-64422.out 2> fam666-64422.err; $P fam666.py 2 150 6,6,2,2,2 > fam666-66222.out 2> fam666-66222.err ) &
( $P fam666.py 3 150 8,4,2,2,2 > fam666-84222.out 2> fam666-84222.err; $P fam666.py 4 150 10,2,2,2,2 > fam666-102222.out 2> fam666-102222.err ) &
( $P fam666.py 5 150 4,4,4,4,2 > fam666-44442.out 2> fam666-44442.err; $P test_small.py 1 400 60 > test_small-1.out 2> test_small-1.err ) &
wait
date -u +%H:%M:%S > run_fam2.done
