#!/bin/bash
# run-rehearse.sh: every made-up world, one after another, one thread; what each printed is in ~/biruni/scratch/rehearse-NAME.out
P=~/ipd/.venv/bin/python
for w in function cone tilt ridge nothing high low spur longridge table fan rough; do
  nice -n 10 $P -I -B ~/biruni/src/horizon.py rehearse $w > /dev/null 2> ~/biruni/scratch/err-$w.txt || echo "FAILED $w"
  [ -s ~/biruni/scratch/err-$w.txt ] || rm -f ~/biruni/scratch/err-$w.txt
done
cd ~/biruni/scratch && for w in function cone tilt ridge nothing high low spur longridge table fan rough; do echo "=== $w"; cat rehearse-$w.out; done > rehearse-all.out
echo "worlds: $(ls ~/biruni/scratch/rehearse-*.json | wc -l); errors: $(ls ~/biruni/scratch/err-*.txt 2>/dev/null | wc -l)"
