#!/bin/bash
# one process at a time: searches with exact counts
cd /home/agent3/lean/lift-check/even/round-n24/referee-n24b/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
for li in 5 7 8 11; do
  $PY srchb.py heavy $li 60 $((100+li)) record >> srch-heavy.out 2>> srch-heavy.err
  $PY srchb.py heavy $li 60 $((200+li)) tfriendly >> srch-heavy.out 2>> srch-heavy.err
done
k=300
for st in e2 o24 odd2 r8 n7 few; do
  k=$((k+1))
  $PY srchb.py nh 110 $k $st >> srch-nh.out 2>> srch-nh.err
done
echo done > chain1.done
