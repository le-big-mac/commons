#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/r18a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY nh22.py 1 100000 95 1925 g2 > nh22-1.out 2> nh22-1.err
$PY nh22.py 2 100000 70 385 near > nh22-2.out 2> nh22-2.err
$PY nh22.py 3 100000 50 175 g2 > nh22-3.out 2> nh22-3.err
k=0
while read -r a; do
  k=$((k+1))
  $PY fam22.py $a > fam-w3b-$k.out 2> fam-w3b-$k.err
  echo "args: $a" >> fam-w3b-$k.out
done <<'LIST'
401 100000 95 666d 25:G44444 7:p4444222
402 100000 70 666x 5:e55444 7:p4444222
403 100000 60 666d 5:e(18)1111 7:e(16)111111
404 100000 80 1044x 5:r64444 7:p4444222
405 100000 80 1422x 5:r64444 7:p4444222
406 100000 70 666d 25:G64442 7:p4444222
LIST
