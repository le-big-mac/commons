cd /home/agent3/lean/lift-check/even/round24d/referee-r20ab/copyY/
PY="flock -n ../py.lock bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY h18x.py 13 55 > h18x-13.out 2> h18x-13.err; echo "h18x exit $?" >> chainY.log
$PY y20ref.py ten 7 75 > ten-7.out 2> ten-7.err; echo "ten exit $?" >> chainY.log
