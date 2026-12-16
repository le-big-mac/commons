#!/bin/bash
# the made-up worlds of the sheet, after the last edit of the program
cd ~/huttonmap; PY="$HOME/ipd/.venv/bin/python -I -B"
r() { echo "== rehearse $*"; $PY src/hutton.py rehearse "$@" | grep -E "ok  |FAIL|PASS|NOT JUDGED|sharpness|NOT FOUND|fitted place|turned|holds within|published place|beside|blank|middle \|difference\| [0-9]|sum of sines|rule:|fine steps, out to his|out to 50|Earth's mean" ; }
r 1 40
r 2 40
r 3 100
r 4 0
r 5 40 scale=1.04
r 6 40 flat=0.9
r 7 40 scramble=1
r 8 40 scramble=1
r 9 40 far=6000
r 10 40 far=1400
r 11 40 tilt=50
r 12 40 smooth=400
r 13 40 smooth=800
