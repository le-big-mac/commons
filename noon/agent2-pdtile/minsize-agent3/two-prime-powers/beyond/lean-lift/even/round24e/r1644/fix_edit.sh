#!/bin/bash
# one-off: one sentence of edit_src.py said more than the program shows
cd /home/agent3/lean/lift-check/even/round24e/r1644
grep -c 'every other placement stays at most 500764 + 648 and the program ASSERTS' edit_src.py
sed -i 's/in the main placement; every other placement stays at most 500764 + 648 and the program ASSERTS that each is at most 501954 (its last two lines)/in the main placement; the program ASSERTS that each of these sums is at most 501954 and prints the largest of each list (its last two lines)/' edit_src.py
grep -c 'the program ASSERTS that each of these sums is at most 501954' edit_src.py
