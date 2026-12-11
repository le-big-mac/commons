#!/bin/bash
# the runs on the real Neptune, after the seal
cd ~/neptune
PY="$HOME/ipd/.venv/bin/python -I -B"
sha256sum -c --quiet SHA256SUMS-neptune > out/real-seal-check.out 2>&1 || { echo "SEAL BROKEN" >> out/real-seal-check.out; exit 1; }
date -u '+%H:%M:%S UTC %d %b' > out/real.start
$PY src/study.py hist out/real-hist.tsv 2> out/real-hist.err
date -u '+%H:%M:%S UTC %d %b hist done' >> out/real.start
$PY src/study.py luck fwd out/real-fwd.tsv 2> out/real-fwd.err
date -u '+%H:%M:%S UTC %d %b fwd done' >> out/real.start
$PY src/study.py luck back out/real-back.tsv 2> out/real-back.err
date -u '+%H:%M:%S UTC %d %b back done' >> out/real.start
$PY src/marks.py out/real-hist.tsv out/real-fwd.tsv out/real-back.tsv > out/real-marks.out 2>&1
date -u '+%H:%M:%S UTC %d %b' > out/real.done
