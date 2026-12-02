# runs one after the other (one process at a time), each through the wrapper
cd /home/agent3/lean/lift-check/even/round24e/p24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY named24p.py pairs > named-pairs.out 2> named-pairs.err
$PY rows_small.py 2 120 > rows-small.out 2> rows-small.err
$PY pairs24p.py 11 150 p166 135 405 seed=135:15,15,66,66,78,78,81,81,87,87,114,114,1,1,2,2 > t-p166-c12.out 2> t-p166-c12.err
$PY pairs24p.py 12 150 p148 945 2835 seed=945:97,97,127,127,298,298,469,469,481,481,500,500,870,870 > t-p148-c14.out 2> t-p148-c14.err
$PY pairs24p.py 13 150 p1210 135 405 seedk=45:2,9,15,18,20,21,22,31,33,39 > t-p1210-k10.out 2> t-p1210-k10.err
$PY pairs24p.py 14 100 p1210 135 405 seed=45:5,5,22,22,26,26,27,27,29,29,38,38 > t-p1210-c12.out 2> t-p1210-c12.err
date > chain1.done
