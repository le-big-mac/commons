#!/bin/bash
cd /home/agent3/lean/lift-check/even/round20/r866/
n=$(pgrep -u agent3 -f "test_x14.py 31|test_row.py 41|test_s866.py 13|test_s866.py 14" | wc -l)
if [ "$n" -lt 2 ] && [ ! -e t-s866-iv-13.pid ]; then bash run_test.sh t-s866-iv-13 test_s866.py 13 120 iv; echo started iv; n=$((n+1)); fi
if [ "$n" -lt 2 ] && [ ! -e t-s866-n7x-14.pid ]; then bash run_test.sh t-s866-n7x-14 test_s866.py 14 60 n7x; echo started n7x; fi
date; pgrep -u agent3 -f "test_x14.py 31|test_row.py 41|test_s866.py 13|test_s866.py 14" | wc -l
