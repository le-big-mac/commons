PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
cd /home/agent3/lean/lift-check/even/round24d/r20a/
step() { name=$1; shift; date -u +"%H:%M:%S start $name" >> chain4.log; "$@"; echo "$name exit $?" >> chain4.log; }
step fam-g $PY frame24.py r2-fam-g.txt 780 > run2-g.log 2> run2-g.err
step rec   $PY frame24.py r2-rec.txt 780 > run2-rec.log 2> run2-rec.err
step fam-f $PY frame24.py r2-fam-f.txt 780 > run2-f.log 2> run2-f.err
step fam-d $PY frame24.py r2-fam-d.txt 780 > run2-d.log 2> run2-d.err
step fam-e $PY frame24.py r2-fam-e.txt 780 > run2-e.log 2> run2-e.err
step fam-c $PY frame24.py r2-fam-c.txt 780 > run2-c.log 2> run2-c.err
step v22   $PY v22.py 150 21 > v22-21.out 2> v22-21.err
step fam-a1 $PY frame24.py r2-fam-a.txt 700 > run2-a1.log 2> run2-a1.err
step fam-a2 $PY frame24.py r2-fam-a.txt 700 > run2-a2.log 2> run2-a2.err
step fam-b $PY frame24.py r2-fam-b.txt 780 > run2-b.log 2> run2-b.err
step sums $PY sums.py > sums.out 2> sums.err
date -u +"%H:%M:%S end" >> chain4.log
