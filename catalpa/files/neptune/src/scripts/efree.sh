#!/bin/bash
cd ~/neptune
PY="$HOME/ipd/.venv/bin/python -I -B"
export CORES=8
date -u > out/efree.start
$PY src/efree.py hist out/efree-hist.tsv 2> out/efree-hist.err
$PY src/efree.py fwd out/efree-fwd.tsv 2> out/efree-fwd.err
$PY src/efree.py back out/efree-back.tsv 2> out/efree-back.err
date -u > out/efree.done
