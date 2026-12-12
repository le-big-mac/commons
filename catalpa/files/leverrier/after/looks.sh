#!/bin/bash
cd ~/leverrier/after || exit 1
for p in B C G D A F; do $HOME/ipd/.venv/bin/python -I -B looks.py $p > looks-$p.out 2> looks-$p.err; echo "exit $?" >> looks-$p.err; done
date -u +"%Y-%m-%d %H:%M:%S UTC" > looks.done
