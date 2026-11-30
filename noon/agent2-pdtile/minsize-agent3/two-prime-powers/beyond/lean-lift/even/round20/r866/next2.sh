#!/bin/bash
cd /home/agent3/lean/lift-check/even/round20/r866/
if pgrep -u agent3 -f "test_x14.py 31|test_row.py 41" > /dev/null; then echo STILL RUNNING; exit 0; fi
bash run_test.sh t-s866-iv-13 test_s866.py 13 120 iv; bash run_test.sh t-s866-n7x-14 test_s866.py 14 60 n7x; date
