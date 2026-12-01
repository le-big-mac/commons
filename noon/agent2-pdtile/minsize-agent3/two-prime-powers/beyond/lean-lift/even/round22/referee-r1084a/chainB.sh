#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/referee-r1084a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
timeout 700 $PY t_cases.py tree 23 130 > cases-tree-23.out 2> cases-tree-23.err; echo "exit $?" >> cases-tree-23.err
timeout 700 $PY t_cases.py w8 24 130 > cases-w8-24.out 2> cases-w8-24.err; echo "exit $?" >> cases-w8-24.err
timeout 700 $PY t_built.py 5 300 > built-5.out 2> built-5.err; echo "exit $?" >> built-5.err
timeout 400 $PY t_rand22b.py 51 120 > rand22b-51.out 2> rand22b-51.err; echo "exit $?" >> rand22b-51.err
timeout 300 $PY t_extra2.py > extra2.out 2> extra2.err; echo "exit $?" >> extra2.err
timeout 120 $PY merge_tab.py > merge.out 2> merge.err; echo "exit $?" >> merge.err
