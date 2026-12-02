#!/bin/bash
# runall.sh -- every program of this folder once more, one after the other, each through the wrapper;
# the outputs then are those of the programs as they stand.
cd /home/agent3/lean/lift-check/even/round24e/j24/ || exit 1
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P count24.py selftest > selftest.out 2> selftest.err
$P count24.py l996 > l996.out 2> l996.err
$P count24.py record > record.out 2> record.err
$P count24.py record42525 > record42525.out 2> record42525.err
$P splits61.py > splits61.out 2> splits61.err
$P quotes.py > quotes.out 2> quotes.err
$P arith.py > arith.out 2> arith.err
$P extra_arith.py > extra_arith.out 2> extra_arith.err
$P checks_bd.py > checks_bd.out 2> checks_bd.err
$P seconds.py > seconds.out 2> seconds.err
$P recount.py > recount.out 2> recount.err
$P names24.py > names.out 2> names.err
$P searches.py > searches.out 2> searches.err
$P seconds2.py > seconds2.out 2> seconds2.err
$P build.py > build.out 2> build.err
$P oldstate.py > oldstate.out 2> oldstate.err
for f in *.err; do echo "$f: $(wc -c < $f) bytes"; done
