"""load_look.py RUNS-FOLDER : a look made after the checker's fourth look (at sheet 5's control).  What does the BOTTOM carry, band by band,
in the four rough-walled bins of 12,000 discs left to empty: free-rolling discs (A1), the same under a lid as heavy as the filling (F7lid),
discs with rolling resisted at 0.3 (R7) and the same under the lid (R7lid)?
For each band of ten of the filling's height from 185 down to 25, the mean over the runs of: the rate; the bottom's load (its force on the
discs over its length W - D, as line_look.py has it); and the walls' share of what stands above the bottom (the walls' upward friction over
the weight of the discs in the bin and the lid).  The rate has the 15 time units of every stop in a band taken out, as score3.py does.
Then the same from 150 down to 90, where the sheets take the lid's factor."""
import sys, glob, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
def runs_of(c):
    out = []
    for p in sorted(glob.glob(R + c + '/s*.samples')):
        if 'ended' not in open(p[:-8] + '.log').read(): continue
        l = open(p[:-8] + '.log').readline(); W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0]); lid = float(l.split(' lid=')[1].split()[0]); C = np.loadtxt(p[:-8] + '.clogs', ndmin=2); out.append((np.loadtxt(p, ndmin=2), W - D, lid, list(C[:-1, 0]) if C.shape[0] > 1 else []))
    return out
def band(S, L, lid, stops, hi, lo):
    a, b = first_below(S[:, 2], hi), first_below(S[:, 2], lo)
    if a is None or b is None or b <= a + 1: return None
    stood = 15.0 * sum(1 for t in stops if S[a, 0] <= t + 15.0 and t <= S[b, 0])
    return (S[b, 10] - S[a, 10]) / (S[b, 0] - S[a, 0] - stood), float(np.mean(S[a + 1:b + 1, 4])) / L, float(np.mean(S[a + 1:b + 1, 5])) / (float(np.mean(S[a + 1:b + 1, 7])) + lid)
T = {}
for c, what in (('A1', 'free rolling'), ('F7lid', 'free rolling, under the lid'), ('R7', 'rolling resisted at 0.3'), ('R7lid', 'rolling resisted at 0.3, under the lid')):
    P = runs_of(c); print('== %s: %s, rough walls (%d runs)\n   filling   rate  bottom-load  walls-share' % (c, what, len(P)))
    for hi in range(190, 20, -10):
        v = [x for x in (band(S, L, lid, stops, hi, hi - 10) for S, L, lid, stops in P) if x]
        if len(v) >= 3: v = np.array(v); T.setdefault(c, {})[hi - 5] = v.mean(axis=0); print('   %5d %7.2f %8.1f %10.2f' % ((hi - 5,) + tuple(v.mean(axis=0))))
    v = np.array([x for x in (band(S, L, lid, stops, 150.0, 90.0) for S, L, lid, stops in P) if x]); T[c]['plat'] = v.mean(axis=0); print('   from 150 down to 90: rate %.2f, bottom load %.1f, the walls\' share %.2f' % tuple(v.mean(axis=0)))
print('== what the lid adds to the bottom\'s load from 150 down to 90, and what it does to the rate')
for a, b, what in (('F7lid', 'A1', 'free rolling'), ('R7lid', 'R7', 'rolling resisted at 0.3')):
    print('%-24s bottom load %.1f without the lid, %.1f with it: %.0f in 100 more; the rate %.3f times' % (what, T[b]['plat'][1], T[a]['plat'][1], 100 * (T[a]['plat'][1] / T[b]['plat'][1] - 1), T[a]['plat'][0] / T[b]['plat'][0]))
for c in ('F7lid', 'R7lid'):
    up = [T[c][h] for h in range(185, 50, -10)]; print('%-6s under the lid, fillings 185 down to 55: bottom load from %.0f to %.0f (lowest %.0f, highest %.0f), the walls\' share from %.2f to %.2f, the rate from %.1f to %.1f; at filling 25: bottom load %.0f, rate %.1f' % (c, up[0][1], up[-1][1], min(x[1] for x in up), max(x[1] for x in up), up[0][2], up[-1][2], min(x[0] for x in up), max(x[0] for x in up), T[c][25][1], T[c][25][0]))
