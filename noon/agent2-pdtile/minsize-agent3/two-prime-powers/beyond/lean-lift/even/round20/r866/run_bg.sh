#!/bin/bash
# usage: run_bg.sh NAME args...   (one search in the background, output NAME.out, process number in NAME.pid)
name=$1; shift
cd /home/agent3/lean/lift-check/even/round20/r866/
nohup bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mix20.py "$@" > $name.out 2> $name.err &
echo $! > $name.pid
