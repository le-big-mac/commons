#!/bin/bash
cd /home/agent3/lean/lift-check/even/seventeen/mine
nice -n 10 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B even_lift17.py B > even_lift17-B.out 2> even_lift17-B.err
nice -n 10 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B even_lift17.py A > even_lift17-A.out 2> even_lift17-A.err
date -u +%H:%M:%S > run_lift17.done
