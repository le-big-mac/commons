#!/bin/bash
# pictures.sh LEAF-1879-n192.jpg LEAF-1891-n317.jpg TRIBUNE-head.jpg TRIBUNE-line.jpg -- the page's four pictures of print, cut from:
# leaf n192 of the Internet Archive's copy of the French national library's scan of Houssaye's Des destinées de l'âme (1879), its page 177;
# leaf n317 of the Archive's scan lesconfessionss11housgoog (Houssaye, Les Confessions, tome 5, 1891), its page 293;
# and two parts of the Library of Congress's picture of the New-York Tribune of 10 January 1876, page 2 (its picture service, the
# regions pct:50,1,18,13 and pct:50,18,18,18 of the page at full size).  The leaves are not kept in this folder; the cuts are.
set -e; cd "$(dirname "$0")"; PY="$HOME/vuza/.venv/bin/python -I -W ignore"
$PY page/cut-print.py "$1" 4267 6892 498 960 2990 1800 print-1879.png 650
$PY page/cut-print.py "$2" 3343 5438 440 2790 2500 3400 print-1891.png 650
$PY page/cut-print.py "$3" 1000 1010 42 58 940 530 print-1876-heading.png 650
$PY page/stack-print.py "$4" print-1876.png 650 728,402,1014,439 58,443,468,478 466,443,708,478
