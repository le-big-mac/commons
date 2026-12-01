#!/bin/bash
# the referee's last runs, one process after the other
cd /home/agent3/lean/lift-check/even/round22/referee-t22b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P caselist2.py > caselist2.out 2> caselist2.err
$P t_auth.py > t_auth.out 2> t_auth.err
$P t_rows.py 193 2 90 > t_rows-193-2.out 2> t_rows-193-2.err
$P t_rows.py 157 3 60 > t_rows-157-3.out 2> t_rows-157-3.err
$P t_rows.py 175 3 60 > t_rows-175-3.out 2> t_rows-175-3.err
$P t_full.py 193 best-193-1.json 50 > t_full-193-1.out 2> t_full-193-1.err
$P t_full.py 157 best-157-2.json 60 > t_full-157-2.out 2> t_full-157-2.err
$P t_full.py 175 best-175-2.json 50 > t_full-175-2.out 2> t_full-175-2.err
echo done
