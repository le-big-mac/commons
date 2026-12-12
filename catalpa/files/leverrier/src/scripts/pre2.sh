#!/bin/bash
# pre2.sh: the trials on made-up watches at the main watch's final errors, and a short dry run of the program as locked.
cd ~/leverrier/src || exit 1
PY="$HOME/ipd/.venv/bin/python -I -B"
$PY t_jplwatch.py > ../out/t_jplwatch.out 2>&1; echo "exit $?" > ../out/pre2.err
$PY slow.py lv > ../out/slow-lv.out 2>&1; echo "exit $?" >> ../out/pre2.err
$PY slow.py adams > ../out/slow-adams.out 2>&1; echo "exit $?" >> ../out/pre2.err
DRY=3 NTRY=40 $PY run_lv.py ../out/dry3.out > ../out/dry3.err 2>&1; echo "exit $?" >> ../out/dry3.err
date -u +"%Y-%m-%d %H:%M:%S UTC" > ../out/pre2.done
