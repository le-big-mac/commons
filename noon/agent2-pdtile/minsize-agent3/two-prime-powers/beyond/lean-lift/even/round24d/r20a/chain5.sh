PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
cd /home/agent3/lean/lift-check/even/round24d/r20a/
step() { name=$1; shift; date -u +"%H:%M:%S start $name" >> chain5.log; "$@"; echo "$name exit $?" >> chain5.log; }
step fam-h $PY frame24.py r2-fam-h.txt 780 > run2-h.log 2> run2-h.err
step fam-i $PY frame24.py r2-fam-i.txt 780 > run2-i.log 2> run2-i.err
step y20 $PY y20.py 100 6 > y20-6.out 2> y20-6.err
step mkpart3b $PY mkpart3b.py > part3b.md 2> mkpart3b.err
date -u +"%H:%M:%S end" >> chain5.log
