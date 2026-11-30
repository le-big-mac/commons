#!/bin/bash
# the rows with odd classes and the other rows: climbing on a smooth objective, one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16c
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY anat.py 945 38,44,60,60,92,184,329,551,551,602,602,602,634,715,715,878 > anat-found.out 2> anat-found.err
$PY anat.py 945 70,70,151,263,266,312,371,374,538,556,565,574,692,798,800,898 >> anat-found.out 2>> anat-found.err
$PY anat.py 2835 113,173,266,302,392,605,719,1118,1205,1205,1319,1328,1706,2147,2150,2792 >> anat-found.out 2>> anat-found.err
for row in 13,3 11,5 9,7 9,4,3; do
  $PY rowtest2.py search 201 45 $row softIII 315,945,405,135,2835 > search-soft-${row//,/-}-201.out 2> search-soft-${row//,/-}-201.err
done
for row in 14,2 12,4 10,6 8,8 14,1,1 12,3,1 11,4,1 11,3,2 10,5,1 10,3,3 9,6,1 9,5,2 8,7,1 8,5,3 7,7,2 7,6,3 7,5,4 6,5,5 15,1 13,2,1 16; do
  $PY rowtest2.py search 202 14 $row soft 315,945,405,135,105 > search-soft-${row//,/-}-202.out 2> search-soft-${row//,/-}-202.err
done
date > slot2b.done
