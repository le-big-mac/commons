# the improved second-level program on the known case and on the rows; then second random runs of the pair tests with
# the final programs; one after the other (one process at a time), each through the wrapper
cd /home/agent3/lean/lift-check/even/round24e/p24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY below24q.py main 5 100 1 > belowq-main-5.out 2> belowq-main-5.err
$PY below24q.py 12-10-2 5 150 1 > belowq-12-10-2-5.out 2> belowq-12-10-2-5.err
$PY below24q.py 14-8-2 5 110 1 > belowq-14-8-2-5.out 2> belowq-14-8-2-5.err
$PY below24q.py 16-6-2 7 80 1 > belowq-16-6-2-7.out 2> belowq-16-6-2-7.err
$PY pairs24p.py 21 150 p166 > t-p166-21.out 2> t-p166-21.err
$PY pairs24p.py 22 150 p148 > t-p148-22.out 2> t-p148-22.err
$PY pairs24p.py 23 150 p1210 > t-p1210-23.out 2> t-p1210-23.err
date > chain3.done
