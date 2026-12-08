"""same_runs_f.py RUNS-FOLDER : are sheet 11's runs the runs of the earlier sheets?  The program of sheet 11 only adds up forces beside the
run, so each of its runs should have, to the byte, the list of exits of the earlier run with the same settings: F-free of sheet 2's S-base,
F-stiff of sheet 2's S-mur0.3, F-HMN of sheet 10's Q-HMN, F-W8 of sheet 8's ZC-in."""
import sys, glob, filecmp, os
R = sys.argv[1].rstrip('/') + '/'; tot = same = 0
for a, b in (('F-free', 'S-base'), ('F-stiff', 'S-mur0.3'), ('F-HMN', 'Q-HMN'), ('F-W8', 'ZC-in')):
    for tag in ('low', 'high'):
        P = sorted(glob.glob(R + '%s-%s/s*.exits' % (a, tag))); k = sum(1 for p in P if os.path.exists(p.replace(a, b)) and filecmp.cmp(p, p.replace(a, b), shallow=False)); tot += len(P); same += k
        print('%-13s %d runs; %d with the list of exits of %s-%s, byte for byte' % (a + '-' + tag, len(P), k, b, tag))
print('SAME RUNS: %d of %d' % (same, tot))
