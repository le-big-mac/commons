#!/bin/bash
# one run after another (one process at a time), each through the wrapper
cd /home/agent3/lean/lift-check/even/round24b/referee-z20b/counts/
py() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B "$@"; }
py lift7.py planted106.txt planted106-7.txt > lift106.out 2>&1
py walk3.py p106 60 2 planted106-7.txt needN 7 > walk3-p106-needN-7.out 2>&1
py plant2.py 3 11 5 12,12,20,20,11,11,7,7,18,18,7,7,15,15,2,2 planted16.txt > plant16.out 2>&1
py lift7.py planted16.txt planted16-7.txt > lift16.out 2>&1
py walk3.py c16k 40 3 planted16-7.txt needN 7 > walk3-c16k-needN-7.out 2>&1
py mk1222.py > mk1222.out 2>&1
py walk2.py c16k 60 4 start1222-2835.txt > walk2-c16k-1222-4.out 2>&1
py plant2.py 3 7 5 28,63,73,182,182,357,357,432,435,483,627,840 planted12.txt > plant12.out 2>&1
py plant2.py 4 13 7 1717,5654,5654,5879,5879,7503,7503,9020,9420,9550,10203,10203,10360,10507,11980,12127,12422,12790,12822,13462 planted866.txt 12 > plant866.out 2>&1
py confirm20.py p106 planted106.txt > confirm-p106.out 2>&1
py confirm20.py c16 planted16.txt > confirm-c16.out 2>&1
py confirm20.py c12 planted12.txt > confirm-c12.out 2>&1
py best2file.py walk2-c16k-405-1.out 405 best664-405.txt > best664.out 2>&1
py confirm20.py c16 best664-405.txt > confirm-c16-best664.out 2>&1
py best2file.py walk-c14-2835-1.out 2835 best14.txt > best14.out 2>&1
py confirm20.py c14 best14.txt > confirm-c14.out 2>&1
py brute2.py planted106.txt > brute-p106.out 2>&1
py brute2.py best664-405.txt > brute-best664.out 2>&1
echo done > chain3.done
py mk14.py > mk14.out 2>&1
py confirm20.py c14 planted14.txt > confirm-c14-built.out 2>&1
echo done > chain3b.done
py mk16.py > mk16.out 2>&1
py walk2.py c16k 40 5 built1222.txt > walk2-c16k-built1222-5.out 2>&1
echo done > chain3c.done
