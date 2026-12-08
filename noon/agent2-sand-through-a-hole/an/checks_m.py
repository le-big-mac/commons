"""checks_m.py : checks of hopper_m.c (hopper_w.c with five places that do not overlap: zone=3, zmask=), into a scratch folder.  A small
bin (600 discs, 400 passed, snapshots four times a time unit), rolling resisted at 0.3 where it acts:
(a) with zone=0, zone=1 and zone=2 it writes hopper_w.c's files as sealed with sheet 8, byte for byte;
(b) zmask=31 (all five) is the resistance everywhere; zmask=0 (none) is free rolling; zmask=2 (the hole's mouth, within 4 of its middle,
    which no wedge reaches) is zone=1 zr=4 zonein=1: the lists of exits, the samples, the stops and the snapshots the same byte for byte.
    zmask=1 (the wedges) is NOT zone=2 zonein=1, nor zmask=30 zone=2 zonein=0, and should not be: sheet 8's corners (zone=2) are every
    point under the two lines, and under the hole the lines run on downwards, so the corners take in discs that have passed the bottom's
    plane and are not yet taken away; a wedge here stops at the bottom;
(c) the five places are told apart: the single places and the bin with each left out give runs that all differ;
(d) the place the program gives to every point of a grid (test=4) is the place of the description, reckoned here."""
import subprocess, os, filecmp, math
Wb = '/home/agent2/hopper/sim/hopper-w-sealed'; Mb = '/home/agent2/hopper/sim/hopper-m'; T = '/home/agent2/hopper-data/m-checks/'; os.makedirs(T, exist_ok=True)
def run(b, name, *a):
    subprocess.run([b] + base + list(a) + ['out=' + T + name], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
base = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=20 W=40 D=8 maxexits=400 kn=1e5 mu=0.5 muw=0 mub=0.5 tsnap=0.25 N=600 seed=1'.split()
E5 = ('log', 'exits', 'samples', 'clogs', 'snap'); E4 = E5[1:]
same = lambda a, b, ext: [e for e in ext if filecmp.cmp(T + a + '.' + e, T + b + '.' + e, shallow=False)]
for tag, more in (('free', []), ('stiff', ['mur=0.3']), ('mouth-in', ['mur=0.3', 'zone=1', 'zr=4', 'zonein=1']), ('round-in', ['mur=0.3', 'zone=1', 'zr=8', 'zonein=1']), ('round-out', ['mur=0.3', 'zone=1', 'zr=8', 'zonein=0']), ('wedge-in', ['mur=0.3', 'zone=2', 'za=30', 'zonein=1']), ('wedge-out', ['mur=0.3', 'zone=2', 'za=30', 'zonein=0'])):
    run(Wb, 'w-' + tag, *more); run(Mb, 'm-' + tag, *more); s = same('w-' + tag, 'm-' + tag, E5)
    print('(a) %-9s: %d of 5 files the same as the sealed program\'s, byte for byte (%s)' % (tag, len(s), ' '.join(s)))
for mask, twin, what in ((31, 'stiff', 'all five places'), (0, 'free', 'none of the five'), (2, 'mouth-in', 'the hole\'s mouth only'), (1, 'wedge-in', 'the wedges only; sheet 8\'s corners run on under the bottom\'s plane, so this should differ'), (30, 'wedge-out', 'everything but the wedges; this should differ too')):
    run(Mb, 'mask%d' % mask, 'mur=0.3', 'zone=3', 'zmask=%d' % mask, 'za=30', 'zra=4', 'zrb=8', 'zrc=20'); s = same('mask%d' % mask, 'w-' + twin, E4)
    print('(b) zmask=%d (%s): %d of 4 files (exits samples clogs snap) the same, byte for byte, as the sealed program\'s run "%s"' % (mask, what, len(s), twin))
names = ['mask0', 'mask31', 'mask2', 'mask1', 'mask30']
for mask in (4, 8, 16, 29, 27, 23, 15): run(Mb, 'mask%d' % mask, 'mur=0.3', 'zone=3', 'zmask=%d' % mask, 'za=30', 'zra=4', 'zrb=8', 'zrc=20'); names.append('mask%d' % mask)
diff = sum(1 for i in range(len(names)) for j in range(i + 1, len(names)) if not filecmp.cmp(T + names[i] + '.exits', T + names[j] + '.exits', shallow=False))
print('(c) the twelve masks (none, all, each place alone, each place left out): %d of the %d pairs of runs have different lists of exits' % (diff, len(names) * (len(names) - 1) // 2))
g = subprocess.run([Mb, 'N=1', 'W=40', 'D=8', 'test=4', 'za=30', 'zra=4', 'zrb=8', 'zrc=20'], check=True, capture_output=True, text=True).stdout.split('\n'); count = {1: 0, 2: 0, 4: 0, 8: 0, 16: 0}; wrong = 0; under = 0
for l in g:
    if not l.strip(): continue
    cx, cy, pl = float(l.split()[0]), float(l.split()[1]), int(l.split()[2]); ax = abs(cx - 20.0); r = math.hypot(ax, cy)
    want = 1 if (cy >= 0 and cy < (ax - 4.0) * math.tan(math.radians(30))) else 2 if r < 4 else 4 if r < 8 else 8 if r < 20 else 16
    count[pl] += 1; wrong += pl != want; under += (cy < 0 and cy < (ax - 4.0) * math.tan(math.radians(30)))
print('(d) a grid of %d points, half a disc apart, from 4.25 under the bottom to 30 above: the wedges %d, the mouth %d, the inner ring %d, the outer ring %d, far above %d; points whose place is not the description\'s: %d; points under the bottom\'s plane that sheet 8\'s corners took in: %d' % (sum(count.values()), count[1], count[2], count[4], count[8], count[16], wrong, under))
