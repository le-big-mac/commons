#!/bin/bash
# after the loop over the 37 splits has ended (its lane is then free): the lift of the fourteen with 4046, one level deeper
cd /home/agent3/lean/lift-check/even/round19/referee-t18c/
until [ -e loop37.done ]; do /usr/bin/sleep 2; done
timeout 120 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B rlift.py '[7, 7, 77, 77, 291, 291, 381, 381, 894, 894, 1407, 1407, 1443, 1443, 1500, 1500, 2610, 2610]' > lift14deep.out 2> lift14deep.err
date > runF.done
