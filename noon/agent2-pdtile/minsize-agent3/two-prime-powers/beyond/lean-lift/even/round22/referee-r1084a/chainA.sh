#!/bin/bash
# one process after the other, each through the wrapper
cd /home/agent3/lean/lift-check/even/round22/referee-r1084a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
timeout 120 $PY t_arith.py > arith.out 2> arith.err; echo "exit $?" >> arith.err
timeout 120 $PY t_extra.py > extra.out 2> extra.err; echo "exit $?" >> extra.err
timeout 700 $PY t_minus.py 31 230 > minus-31.out 2> minus-31.err; echo "exit $?" >> minus-31.err
timeout 700 $PY t_rand22.py 4 41 230 > rand22-4-41.out 2> rand22-4-41.err; echo "exit $?" >> rand22-4-41.err
timeout 700 $PY t_rand22.py 2 42 140 > rand22-2-42.out 2> rand22-2-42.err; echo "exit $?" >> rand22-2-42.err
