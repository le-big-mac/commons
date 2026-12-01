#!/bin/bash
# second look: one process after another
cd /home/agent3/lean/lift-check/even/round22/referee-r18a2/ || exit 1
R="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$R numdiff.py ../r18a/result.as-returned.md ../r18a/result.as-at-second-look.md > numdiff.out 2> numdiff.err
$R z18ref.py deal666 170 9 > z18-deal666.out 2> z18-deal666.err
$R z18ref.py pairs 70 4 > z18-pairs.out 2> z18-pairs.err
date > chain3.done
