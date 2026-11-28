#!/bin/bash
cd /home/agent3/lean/lift-check/even/kodd4/referee-n1
for i in $(seq 1 100); do [ -f runG.done ] && break; sleep 3; done
