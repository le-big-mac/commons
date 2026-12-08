"""checks_f.py : checks of hopper_f.c (hopper_m.c that also adds up where the weight is carried: sacc=), into a scratch folder.
(a) without sacc, and with it, the run's own files are hopper_m.c's as sealed with sheet 9, byte for byte (a small bin: free rolling, the
    resistance everywhere, the resistance in the inner ring only);
(b) a column of 2,000 discs at rest between smooth walls, the bottom shut: the pressure on a level cut, as the mean over a band of ten
    rows of squares (single rows fall in step with the discs' layers), against the mean over the band of the weight of the discs whose
    centres lie above, over the bin's width; the bottom's force added along its length against the whole weight; the pressure on an
    upright cut as a share of that on a level one;
(c) the same between rough walls: the bottom's force added along its length against the program's own figure for it (the samples' column),
    and against the weight (the walls carry the rest)."""
import subprocess, os, filecmp, math, numpy as np
Mb = '/home/agent2/hopper/sim/hopper-m-sealed'; Fb = '/home/agent2/hopper/sim/hopper-f'; T = '/home/agent2/hopper-data/f-checks/'; os.makedirs(T, exist_ok=True)
def run(b, name, *a): subprocess.run([b] + list(a) + ['out=' + T + name], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
base = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=20 W=40 D=8 maxexits=400 kn=1e5 mu=0.5 muw=0 mub=0.5 tsnap=0.25 N=600 seed=1'.split()
E5 = ('log', 'exits', 'samples', 'clogs', 'snap')
for tag, more in (('free', []), ('stiff', ['mur=0.3']), ('inner ring', ['mur=0.3', 'zone=3', 'zmask=4', 'za=30', 'zra=4', 'zrb=8', 'zrc=20'])):
    k = tag.replace(' ', '-'); run(Mb, 'm-' + k, *base, *more); run(Fb, 'f-' + k, *base, *more); run(Fb, 'fs-' + k, *base, *more, 'sacc=5')
    s1 = [e for e in E5 if filecmp.cmp(T + 'm-%s.%s' % (k, e), T + 'f-%s.%s' % (k, e), shallow=False)]; s2 = [e for e in E5 if filecmp.cmp(T + 'm-%s.%s' % (k, e), T + 'fs-%s.%s' % (k, e), shallow=False)]
    st = np.loadtxt(T + 'fs-%s.stress' % k); print('(a) %-10s: without sacc %d of 5 files the same as the sealed program\'s, byte for byte; with sacc=5 %d of 5; the stress file has %d squares, %d of them with a pressure' % (tag, len(s1), len(s2), len(st), int((st[:, 2] != 0).sum())))
for muw, name in (('0', 'smooth'), ('0.5', 'rough')):
    run(Fb, 'col-' + name, 'N=2000', 'W=20', 'D=0', 'muw=' + muw, 'mub=0.5', 'tsettle=80', 'T=3', 'tclog=100', 'tsnap=1', 'sacc=-20')
    st = np.loadtxt(T + 'col-%s.stress' % name); bo = np.loadtxt(T + 'col-%s.bottom' % name); S = np.loadtxt(T + 'col-%s.samples' % name, ndmin=2)
    rows = []; snap = []
    for line in open(T + 'col-%s.snap' % name):
        if line.startswith('#'): snap = []
        else: f = line.split(); snap.append((float(f[2]), float(f[3])))
    y = np.array([a for a, b in snap]); m = np.array([b * b for a, b in snap]); weight = float(m.sum()); W = 20.0
    pyy = st[:, 2].reshape(-1, 20).mean(axis=1); pxx = st[:, 3].reshape(-1, 20).mean(axis=1); worst = 0.0; shown = []
    for lo in (5, 20, 35, 50):
        band = np.arange(lo, lo + 10); above = float(np.mean([m[y > iy + 0.5].sum() for iy in band])) / W; pb = float(pyy[band].mean())
        shown.append('heights %d to %d: %.1f against %.1f' % (lo, lo + 10, pb, above)); worst = max(worst, abs(pb / above - 1) if above > 5 else 0)
    if name == 'smooth':
        print('(b) a column at rest, smooth walls: the pressure on a level cut %s; the worst of them off by %.1f in 100; the bottom\'s force added along its length %.1f against the weight %.1f; the pressure on an upright cut over that on a level one in bands from 5, 20 and 35: %s' % ('; '.join(shown), 100 * worst, bo[:, 1].sum(), weight, ', '.join('%.2f' % (pxx[i:i + 10].mean() / pyy[i:i + 10].mean()) for i in (5, 20, 35))))
    else:
        print('(c) a column at rest, rough walls: the bottom\'s force added along its length %.1f; the program\'s own figure for it %.1f; the weight %.1f (the walls carry %.1f); the pressure on a level cut %s' % (bo[:, 1].sum(), float(S[-1, 4]), weight, float(S[-1, 5]), '; '.join(shown)))
