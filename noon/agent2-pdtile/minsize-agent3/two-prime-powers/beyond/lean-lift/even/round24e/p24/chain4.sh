# AFTER THE REPORTS: pair tests with the added clauses asserted (added24p.extra_checks), one after the other (one process
# at a time), each through the wrapper
cd /home/agent3/lean/lift-check/even/round24e/p24/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY pairs24p.py 45 120 p1210 135 405 seedk=45:2,9,15,18,20,21,22,31,33,39 > t-p1210-k10b.out 2> t-p1210-k10b.err
$PY pairs24p.py 47 100 p1210 405 1215 seedk=405:171,171,171,171,291,291,366,366,366,366 > t-p1210-k442.out 2> t-p1210-k442.err
$PY pairs24p.py 46 120 p1210 > t-p1210-46.out 2> t-p1210-46.err
$PY pairs24p.py 41 120 p166 135 405 seed=135:15,15,66,66,78,78,81,81,87,87,114,114,1,1,2,2 > t-p166-c12b.out 2> t-p166-c12b.err
$PY pairs24p.py 42 120 p166 > t-p166-42.out 2> t-p166-42.err
$PY pairs24p.py 43 150 p148 945 2835 seed=945:97,97,127,127,298,298,469,469,481,481,500,500,870,870 > t-p148-c14b.out 2> t-p148-c14b.err
$PY pairs24p.py 44 120 p148 > t-p148-44.out 2> t-p148-44.err
date > chain4.done
