#!/bin/bash
# one-off: the old string of rev3.py's second replacement is the source's, with its placeholder
cd /home/agent3/lean/lift-check/even/round24e/r1644
sed -i "s/('by command; Revised after the two referees\\\\' reports and put together', 'by command; revised after the two referees\\\\' reports and put together'),/('(@@RETURNED@@ Revised after', '(@@RETURNED@@ revised after'),/" rev3.py
grep -c "@@RETURNED@@ revised after" rev3.py
