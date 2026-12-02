cd /home/agent3/lean/lift-check/even/round24d/referee-r20ab/copyY/
PY="flock -n ../py.lock bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY y20ref.py eighteen 3 150 > eighteen-3.out 2> eighteen-3.err; echo "eighteen exit $?" >> chainY.log
$PY y20ref.py crossed 5 150 > crossed-5.out 2> crossed-5.err; echo "crossed exit $?" >> chainY.log
$PY y20ref.py ten 7 150 > ten-7.out 2> ten-7.err; echo "ten exit $?" >> chainY.log
$PY y20ref.py variants 9 120 > variants-9.out 2> variants-9.err; echo "variants exit $?" >> chainY.log
