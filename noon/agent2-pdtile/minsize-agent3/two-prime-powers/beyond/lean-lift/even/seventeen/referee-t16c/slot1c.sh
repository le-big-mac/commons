#!/bin/bash
# third sequence: climbing from the designed multisets (one process at a time)
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16c
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
SEEDB=945:29,29,135,135,327,327,360,360,396,396,573,573,784,784,784,784 $PY rowtest3.py search 301 110 10,4,2 tot 945 > seeded-10-4-2-301.out 2> seeded-10-4-2-301.err
SEEDB=945:29,29,81,81,327,327,569,569,573,573,675,675,784,784,784,784 $PY rowtest3.py search 302 80 8,4,4 tot 945 > seeded-8-4-4-302.out 2> seeded-8-4-4-302.err
SEEDB=945:280,280,297,297,505,505,543,543,595,595,650,650,789,789,891,891 $PY rowtest3.py search 303 80 8,6,2 tot 945 > seeded-8-6-2-303.out 2> seeded-8-6-2-303.err
date > slot1c.done
