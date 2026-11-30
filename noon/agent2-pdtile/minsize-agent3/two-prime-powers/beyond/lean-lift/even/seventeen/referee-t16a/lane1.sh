cd /home/agent3/lean/lift-check/even/seventeen/referee-t16a
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY rsearch.py X 21 400 > run-X-21.out 2> run-X-21.err
$PY rsearch.py B 23 400 > run-B-23.out 2> run-B-23.err
$PY st1014.py built 14 31 230 > st14-built-31.out 2> st14-built-31.err
echo done > lane1.done
