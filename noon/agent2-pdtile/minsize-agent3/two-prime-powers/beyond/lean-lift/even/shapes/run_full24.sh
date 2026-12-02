#!/bin/bash
# agent3, 1 December 2026.  The whole count for twenty-four elements on Z_42525 = 3^5*5^2*7 with single elements that can
# leave their pairs: four seeds from section 42's record (lifted), four from random pairs with the tree of (20,2,2);
# twenty minutes each, one thread each, low priority.
cd /home/agent3/lean/lift-check/even/shapes || exit 1
PY="nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B ssearch.py"
for s in 1 2 3 4; do $PY 24 42525 $((300 + s)) 1200 200 10 start 4 start=93555:17205,17205,31809,31809,36183,36183,41358,41358,42759,42759,45270,45270,45826,45826,55557,55557,60195,60195,65846,65846,66912,66912,79602,79602 > f24-r$s.out 2> f24-r$s.err & done
for s in 1 2 3 4; do $PY 24 42525 $((310 + s)) 1200 300 10 tree=20,2,2 4 > f24-t$s.out 2> f24-t$s.err & done
wait
echo "full test done: $(grep -c '^END' f24-??.out | grep -c ':1') of 8 ended"
