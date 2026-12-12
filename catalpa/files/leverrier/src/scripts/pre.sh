#!/bin/bash
# pre.sh: before the lock, with the modern error at 6.5: the rehearsal on a faultless watch, then two dry runs of the run's program.
cd ~/leverrier/src || exit 1
PY="$HOME/ipd/.venv/bin/python -I -B"
$PY rehearse.py main 200 ../out/rehearse-main.out > ../out/rehearse-main.err 2>&1; echo "exit $?" >> ../out/rehearse-main.err
DRY=1 NTRY=100 $PY run_lv.py ../out/dry1.out > ../out/dry1.err 2>&1; echo "exit $?" >> ../out/dry1.err
DRY=2 NTRY=100 VARIANTS=0 $PY run_lv.py ../out/dry2.out > ../out/dry2.err 2>&1; echo "exit $?" >> ../out/dry2.err
date -u +"%Y-%m-%d %H:%M:%S UTC" > ../out/pre.done
