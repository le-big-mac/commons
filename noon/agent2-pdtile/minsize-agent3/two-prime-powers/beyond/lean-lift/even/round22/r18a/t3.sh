#!/bin/bash
cd /home/agent3/lean/lift-check/even/round22/r18a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
k=0
while read -r a; do
  k=$((k+1))
  $PY fam22.py $a > fam-w3a-$k.out 2> fam-w3a-$k.err
  echo "args: $a" >> fam-w3a-$k.out
done <<'LIST'
301 100000 50 666d 5:q64444 7:p4444222 11:p22222222222
302 100000 95 666x 25:q64444 7:p4444222
303 100000 95 1044x 25:q64444 7:p4444222
304 100000 80 1422x 25:q64444 7:e4444222
305 100000 80 864x 25:q64444 7:p4444222
306 100000 80 666d 5:p66442 7:p4444222
307 100000 60 666d 5:p84442 7:p4444222
308 100000 60 666x 5:p66622 7:p4444222
309 100000 60 666d 5:p(10)4422 7:p4444222
LIST
