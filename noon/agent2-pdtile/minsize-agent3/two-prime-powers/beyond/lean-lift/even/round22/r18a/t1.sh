#!/bin/bash
# one process at a time: the second counter on the record, then the twenty-element tests
cd /home/agent3/lean/lift-check/even/round22/r18a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY float22.py record > float22-record.out 2> float22-record.err
$PY u20.py named > u20-named.out 2> u20-named.err
$PY u20.py 1 100000 110 5005 > u20-5005.out 2> u20-5005.err
$PY u20.py 2 100000 80 455 > u20-455.out 2> u20-455.err
$PY u20.py 3 100000 80 1001 > u20-1001.out 2> u20-1001.err
$PY u20.py 4 100000 80 385 5,4,4,4,3 6,4,4,3,3 > u20-385-v.out 2> u20-385-v.err
$PY u20.py 5 100000 80 2275 > u20-2275.out 2> u20-2275.err
$PY u20.py 6 100000 80 385 4,4,4,4,4 6,4,4,4,2 6,6,4,2,2 8,4,4,2,2 8,6,2,2,2 > u20-385-h.out 2> u20-385-h.err
$PY u20.py 7 100000 80 2275 5,4,4,4,3 6,4,4,3,3 4,4,4,4,4 6,4,4,4,2 > u20-2275-v.out 2> u20-2275-v.err
