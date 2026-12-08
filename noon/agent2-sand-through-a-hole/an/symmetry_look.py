"""symmetry_look.py RUNS-FOLDER : is the program the same left and right?  A bin is symmetric about the middle of its hole, so over many
discs the mean place at which they cross the hole's plane should be the middle, and as many should cross left of it as right.  For every
set of runs: the mean of (x - middle) / width of the hole over the discs that passed (after the first 300), run by run, then the mean of
the runs with its error; and the share of discs that crossed in the right half.  The sets of sheet 11 (their names begin with F-) are left
out: they are sheet 2's, sheet 8's and sheet 10's runs made again with the forces added up, disc for disc the same, and would be counted twice."""
import sys, os, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; allz = []
print('set                 runs   mean place (x - middle)/hole   in errors   share crossing right of the middle')
for d in sorted(glob.glob(R + '*/')):
    if os.path.basename(d.rstrip('/')).startswith('F-'): continue
    v = []; sh = []
    for p in sorted(glob.glob(d + 's*.exits')):
        L = open(p[:-6] + '.log').read()
        if 'ended' not in L: continue
        l = L.split('\n')[0]; W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0])
        try: E = np.loadtxt(p, ndmin=2)
        except Exception: continue
        if E.shape[0] < 800: continue
        u = (E[300:, 2] - 0.5 * W) / D; v.append(float(u.mean())); sh.append(float((u > 0).mean()))
    if len(v) < 2: continue
    m = float(np.mean(v)); se = float(np.std(v, ddof=1) / math.sqrt(len(v))); z = m / se if se > 0 else 0.0; allz.append((d.rstrip('/').split('/')[-1], m, se, z, len(v), float(np.mean(sh))))
    print('%-19s %3d   %+.4f +- %.4f   %+6.1f   %.4f' % (allz[-1][0], len(v), m, se, z, allz[-1][5]))
neg = sum(1 for a in allz if a[1] < 0); print('%d sets; the mean place is LEFT of the middle in %d and right of it in %d; beyond two errors to the left in %d, to the right in %d' % (len(allz), neg, len(allz) - neg, sum(1 for a in allz if a[3] < -2), sum(1 for a in allz if a[3] > 2)))
