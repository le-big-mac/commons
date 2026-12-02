#!/bin/bash
# one process at a time: Propositions 4+, 5++, N; the named multisets; Proposition 5+ at level 3 and with i = 2
cd /home/agent3/lean/lift-check/even/round24b/referee-z20b/counts2
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B named.py > named.out 2> named.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B p4n.py pat 90 21 > p4n-pat-21.out 2> p4n-pat-21.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B p5more.py 70 31 > p5more-31.out 2> p5more-31.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B p4n.py rnd 110 23 > p4n-rnd-23.out 2> p4n-rnd-23.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B p4n.py n5 40 22 > p4n-n5-22.out 2> p4n-n5-22.err
echo done > chain4.done
