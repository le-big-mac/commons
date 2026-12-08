"""trial_w_count.py FOLDER : a COUNT-ONLY look at trial runs of hopper_w.c (kinds the sheet does not score): did each run end, how many discs passed,
how many gaps of a time unit or more between two discs' passing, how many stops, how many snapshots; and, from the snapshots, the deepest that
any disc's rim reached into the bottom (the flat bottom, or the slope beside the hole).  No rate is printed."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
for p in sorted(glob.glob(R + '*.log')):
    p = p[:-4]; L = open(p + '.log').read(); l = L.split('\n')[0]; W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0]); slope = float(l.split('slope=')[1].split()[0]) if 'slope=' in l else 0.0
    E = np.loadtxt(p + '.exits', ndmin=2); g = np.diff(E[:, 0]) if len(E) > 1 else np.array([]); C = [x for x in open(p + '.clogs') if not x.startswith('#')]
    xl, xr = 0.5 * (W - D), 0.5 * (W + D); tsl = math.tan(math.radians(slope)); c = math.cos(math.radians(slope)); deep = 0.0; ns = 0; under = 0
    for line in open(p + '.snap'):
        if line.startswith('#'): ns += 1; continue
        f = line.split(); x, y, r = float(f[1]), float(f[2]), 0.5 * float(f[3])
        if x < xl or x > xr:
            dd = xl - x if x < xl else x - xr; q = ((y - dd * tsl) * c if y >= -dd / max(tsl, 1e-12) or slope == 0 else math.hypot(dd, y)) - r          # the rim's distance from the slope's line
            if y > -r: deep = min(deep, q)
            if y < dd * tsl - 1e-9 and y > -r: under += 1
    print('%-18s %s; %d discs passed; gaps of a time unit or more: %d; stops: %d; snapshots: %d; the deepest a rim reached into the bottom: %.4f; disc centres under the bottom\'s line: %d' % (p.split('/')[-1], 'ended' if 'ended' in L else 'NOT ENDED', len(E), int((g >= 1.0).sum()), len(C), ns, -deep, under))
