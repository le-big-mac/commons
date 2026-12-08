"""speed_pairs_look.py RUNS-FOLDER : the checker's one thing at its seventh look, counted again.  Bins that are alike but for one place:
for each of the four places near the hole, the nine pairs of bins of which one has stiff rolling in that place and the other has not,
all else being the same (eight pairs among the sixteen combinations of the four places, far above rolling freely, and one pair with far
above stiff too).  For each pair, at 2,000 and at 4,000 discs: the mean speed at which the discs pass the level of the bottom in the bin
WITH the place stiff over that in the bin without (each speed the mean of four runs' means, from the discs after the first 300), with
its error.  Then, place by place, the lowest and the highest of the nine ratios and how many of the nine lie on the same side of one."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def name(s, far=False):
    s = ''.join(sorted(s, key='HMNU'.index))
    if far: return {'HMNU': 'S-mur0.3', 'MNU': 'P-but-H', 'HNU': 'P-but-M', 'HMU': 'P-but-N', 'HMN': 'P-but-U'}[s]
    if s == '': return 'S-base'
    if len(s) == 1: return 'P-only-' + s
    if s == 'HMNU': return 'P-but-F'
    return 'Q-' + s
def speed(cond):
    v = []
    for p in sorted(glob.glob(R + cond + '/s*.exits')):
        E = np.loadtxt(p, ndmin=2); v.append(float(E[300:, 3].mean()))
    v = np.array(v); return v.mean(), v.std(ddof=1) / math.sqrt(len(v)), len(v)
WORD = {'H': 'the wedges', 'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring'}; cache = {}
def sp(c):
    if c not in cache: cache[c] = speed(c)
    return cache[c]
for pl in 'MNUH':
    others = [x for x in 'HMNU' if x != pl]; rows = []
    subsets = [''.join(o for i, o in enumerate(others) if k >> i & 1) for k in range(8)]
    pairs = [(name(s), name(s + pl)) for s in subsets] + [(name(''.join(others), far=True), name('HMNU', far=True))]
    print('stiff rolling in %s: the bin with it over the bin without' % WORD[pl])
    for a, b in pairs:
        out = []
        for tag in ('low', 'high'):
            va, vb = sp(a + '-' + tag), sp(b + '-' + tag); r = vb[0] / va[0]; e = r * math.hypot(va[1] / va[0], vb[1] / vb[0]); out.append((r, e))
        rows.append(out); print('     %-9s -> %-9s  2,000 discs: %.3f +- %.3f   4,000 discs: %.3f +- %.3f' % (a, b, out[0][0], out[0][1], out[1][0], out[1][1]))
    for k, tag in ((0, '2,000'), (1, '4,000')):
        r = [x[k][0] for x in rows]; least = min(rows, key=lambda x: abs(x[k][0] - 1)); side = sum(1 for x in r if x < 1)
        print('   with %s discs: from %.3f to %.3f; slower in %d of %d pairs, faster in %d; in 100: %+d to %+d; the pair nearest to one is %.1f errors from it' % (tag, min(r), max(r), side, len(r), len(r) - side, round(100 * (min(r) - 1)), round(100 * (max(r) - 1)), abs(least[k][0] - 1) / least[k][1]))
