#!/bin/bash
# after chain.sh has ended: one process after another, never two at a time
cd /home/agent3/lean/lift-check/even/round22/referee-r18a2/ || exit 1
test -e chain.done || exit 1
R="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$R test18.py named 60 43 > t18-named2.out 2> t18-named2.err
$R test22.py deal 280 32 > t22-deal.out 2> t22-deal.err
$R test20.py deal 170 21 > t20-deal.out 2> t20-deal.err
date > chain2.done
