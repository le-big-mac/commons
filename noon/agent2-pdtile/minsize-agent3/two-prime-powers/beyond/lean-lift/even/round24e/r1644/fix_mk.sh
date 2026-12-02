#!/bin/bash
# one-off: mk_result.py counted the summary lines of run (g) and (g2) as multisets; it counts the lines of the cases now
cd /home/agent3/lean/lift-check/even/round24e/r1644
grep -c "N\['G'\] = nlines('run_g-1.out', 'outside sum 0'); N\['G2'\] = nlines('run_g2-1.out', 'outside sum 0')" mk_result.py
sed -i "s/N\['G'\] = nlines('run_g-1.out', 'outside sum 0'); N\['G2'\] = nlines('run_g2-1.out', 'outside sum 0')/N['G'] = sum(1 for ln in rd('run_g-1.out').split('\\\\n') if ln.startswith('7:(')); N['G2'] = sum(1 for ln in rd('run_g2-1.out').split('\\\\n') if ln.startswith('7:('))\nassert ('run (g): %d multisets' % N['G']) in rd('run_g-1.out') and ('run (g2): %d multisets' % N['G2']) in rd('run_g2-1.out') and ('%d multisets' % N['C']) in rd('run_c-1.out') and ('%d multisets' % N['E']) in rd('run_e-1.out') and ('%d multisets' % N['F']) in rd('run_f-1.out')/" mk_result.py
grep -c "startswith('7:(')" mk_result.py
