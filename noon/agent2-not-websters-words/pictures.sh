#!/bin/bash
# pictures.sh LEAF-1815-n17.jpg LEAF-1887-n0.jpg LEAF-1815-n15.jpg -- the page's four pictures of print, cut from three leaves' pictures as the
# Internet Archive gives them (https://archive.org/download/SCAN/page/nN.jpg: leaves n17 and n15 of
# sim_the-examiner-containing-political-essays_1815-01-21_3_12 and leaf n0 of sim_independent_1887-01-20_39_1990).  The leaves are not kept in
# this folder; the cuts are.
set -e; cd "$(dirname "$0")"; PY="$HOME/vuza/.venv/bin/python -I -W ignore"
$PY page/stack-print.py "$1" print-1815.png 650 300,2808,978,2880 992,2808,1722,2880 232,2884,1130,2950
$PY page/cut-print.py "$1" 3492 6144 190 2488 1735 3197 print-1815-column.png 900
$PY page/cut-print.py "$2" 4084 5840 1238 3492 2040 4080 print-1887.png 650
$PY page/cut-print.py "$3" 3508 6152 1800 2688 3340 2912 print-1815-heading.png 650
