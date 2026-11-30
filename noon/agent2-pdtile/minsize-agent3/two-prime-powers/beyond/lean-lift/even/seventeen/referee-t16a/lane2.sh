cd /home/agent3/lean/lift-check/even/seventeen/referee-t16a
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY rsearch.py A 22 400 > run-A-22.out 2> run-A-22.err
$PY rsearch.py R 24 300 > run-R-24.out 2> run-R-24.err
$PY st1014.py exh10 > st10-exh.out 2> st10-exh.err
$PY st1014.py built 10 32 120 > st10-built-32.out 2> st10-built-32.err
echo done > lane2.done
