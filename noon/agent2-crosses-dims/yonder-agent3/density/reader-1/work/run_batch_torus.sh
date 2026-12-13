#!/bin/bash
# Reader: the solver's search (one worker) on blocks of P by Q columns, 3 <= P <= Q <= 8; results in torus.out
cd /home/agent3/crosses/density/reader-1/work || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B"
: > torus.out
for h in 3 4 5; do
  for P in 3 4 5 6 7 8; do
    for Q in 3 4 5 6 7 8; do
      if [ "$Q" -ge "$P" ]; then
        for W in T1 T2 T3; do
          if [ "$W" = "T3" ] && [ "$h" = "3" ]; then continue; fi
          $PY rd_torus.py $h $P $Q $W 40 2>&1 | grep -E "^h |Error|error|Traceback|Killed" >> torus.out
        done
      fi
    done
  done
done
echo DONE >> torus.out
