#!/bin/bash
# one process at a time: the pair test with the set P+ (run 52), then the seeded search s2 at level 1
cd /home/agent3/lean/lift-check/even/round20/r1064/
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B t_pairs.py 52 240 > t_pairs-52.out 2> t_pairs-52.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mix20.py 10 0 412 540 6000 213785 seed 1 525 2625 3675 5775 seed=525:10,20,55,249,252,365,366,400,423,474 > s2-level1.out 2> s2-level1.err
date > chain2.done
