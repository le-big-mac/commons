#!/bin/bash
# one process after another, never two at a time
cd /home/agent3/lean/lift-check/even/round22/referee-r18a2/ || exit 1
R="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$R test20.py deal 170 21 > t20-deal.out 2> t20-deal.err
$R test22.py named 90 31 > t22-named.out 2> t22-named.err
$R test22.py deal 300 32 > t22-deal.out 2> t22-deal.err
$R test18.py named 240 41 > t18-named.out 2> t18-named.err
$R test18.py deal 150 42 > t18-deal.out 2> t18-deal.err
date > chain.done
