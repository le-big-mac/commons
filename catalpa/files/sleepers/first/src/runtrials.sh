#!/bin/bash
# runtrials.sh: the trials before the seal, one after another (one process, one thread): the self-check, the calibration on records with no memory, the pilot on Oxford.
cd ~/swithin2; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1; PY=~/ipd/.venv/bin/python
$PY -I -B src/sw2.py check > out/check.out 2> out/check.err; echo "check exit $?" > out/trials.done
$PY -I -B src/nullcal.py > out/nullcal.out 2>&1; echo "nullcal exit $?" >> out/trials.done
$PY -I -B src/sw2.py pilot > out/pilot.out 2> out/pilot.err; echo "pilot exit $?" >> out/trials.done
echo FINISHED >> out/trials.done
