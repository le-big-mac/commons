"""collect-bins.py : the runs' own files, copied from the data folder into bins/SET/ of the study, for whoever wants to count again:
for every run its settings and summary (sN.log), the bin sampled once a time unit (sN.samples: time, discs in the bin, the surface, the top,
the bottom's force, the walls' friction upward, the walls' normal force, the weight in the bin, kinetic energy a disc, the lid's height, discs
passed so far) and its stops (sN.clogs).  For set C (narrow holes) the samples are left out: they are long and nothing is counted from them.
For the sets whose rate is counted from single exit times (B, D, S, the R sets, and sheet 8's W and Z with the looks M and Y, and sheets 9 and 10's P and Q: the filling
kept the same) a short file sN.rate is written instead of
the list of exit times: discs counted, the time they took (stops of 15 time units or more left out), the rate.  A run that did not end is
not copied, and is named.  The sets of sheet 11 (their names begin with F-) are not copied: they are the runs of sheets 2, 8 and 10 made
again with the forces added up, disc for disc the same (looks/same-runs-f.out), and their samples would stand here twice."""
import glob, os, shutil, numpy as np
R = '/home/agent2/hopper-data/runs/'; O = '/home/agent2/hopper/bins/'; n = 0; skipped = []
if os.path.isdir(O): shutil.rmtree(O)
for d in sorted(glob.glob(R + '*/')):
    c = os.path.basename(d.rstrip('/'))
    if c.startswith('F-'): continue
    for log in sorted(glob.glob(d + 's*.log')):
        p = log[:-4]; s = os.path.basename(p)
        if 'ended' not in open(log).read(): skipped.append(c + '/' + s); continue
        os.makedirs(O + c, exist_ok=True); shutil.copyfile(log, O + c + '/' + s + '.log'); shutil.copyfile(p + '.clogs', O + c + '/' + s + '.clogs')
        if not c.startswith('C-'): shutil.copyfile(p + '.samples', O + c + '/' + s + '.samples')
        if c[0] in 'BDSWZMYPQ' or c[:2] in ('R1', 'R2', 'R3', 'R4', 'R5'):
            E = np.loadtxt(p + '.exits', ndmin=2); g0 = np.diff(E[300:, 0]); g = g0[g0 < 15.0]; gb = g0[g0 < 1.0]; pz = g0[(g0 >= 1.0) & (g0 < 15.0)]
            open(O + c + '/' + s + '.rate', 'w').write('# discs counted after the first 300; the time they took (gaps of 15 or more left out); discs a time unit\n%d %.4f %.4f\n# between pauses (every gap of one time unit or more left out): discs; time; discs a time unit; then the pauses of 1 to 15 time units: how many; their time\n%d %.4f %.4f %d %.4f\n' % (len(g), float(np.sum(g)), len(g) / float(np.sum(g)), len(gb), float(np.sum(gb)), len(gb) / float(np.sum(gb)), len(pz), float(np.sum(pz))))
        n += 1
size = sum(os.path.getsize(f) for f in glob.glob(O + '*/*')); big = [f for f in glob.glob(O + '*/*') if os.path.getsize(f) > 400000]
print('bins/: %d runs of %d sets, %.1f MB; files over 0.4 MB: %s; runs not ended and not copied: %s' % (n, len(glob.glob(O + '*/')), size / 1e6, ', '.join(os.path.relpath(f, O) for f in big) or 'none', ', '.join(skipped) or 'none'))
