#!/bin/bash
# R1266, after the reports: the last steps after the chain runH.sh: the sums asserted again, the built triples on Z_81 and
# Z_27, the text put together, its hash and its difference from the copy as returned
cd /home/agent3/lean/lift-check/even/round24e/r1266/
test -e runH.done || { echo "the chain is not done"; exit 1; }
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P edit12.py && $P chk1266.py > chk1266.out 2> chk1266.err; cat chk1266.out; tail -2 chk1266.err
$P t_iii.py named 81 0 1 > iii-named81.out 2> iii-named81.err
$P t_iii.py named 27 0 1 > iii-named27.out 2> iii-named27.err
./assemble.sh
sha256sum result.md > result.after-referees.sha256
diff result.as-returned.md result.md > result.changes-after-referees.diff
echo "err bytes: $(cat *.err | wc -c)"; cat end-revision.txt; wc -c result.changes-after-referees.diff; cat result.after-referees.sha256 | cut -c1-20
