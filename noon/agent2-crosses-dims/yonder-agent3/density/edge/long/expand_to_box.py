"""agent3, 15 Dec 2026.  HOME ONLY.  From the exact numbers of the beam's classes (stat_beam_exact.py: for each
class in the beam's frame, with I along the third axis, four lists of 930 fractions) to a file for long_check.py:
every class of a box that is inside along at least one axis gets the numbers of the beam's class that one of the
cube's 48 symmetries takes it to (no axis with a numbered label mirrored), carried back by that symmetry.  The
classes with no I (the corners' windows) get no numbers (0) unless a second pickle with corner numbers is given.
K is the least whole number that 216 divides and that makes every number whole.
usage: expand_to_box.py EXACT.pickle OUT.json"""
import sys, itertools, pickle, json, math, numpy as np
from fractions import Fraction
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
d = pickle.load(open(sys.argv[1], 'rb')); D = d['D']; numbers = d['numbers']; I = D + 1
G = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]; NG = len(G)
ext, cube, idxC, masksC, NP = lw.ext, lw.cube, lw.idxC, lw.masksC, lw.NP
img_axis = {(gi, a): [i for i in range(3) if G[gi][0][i] == a][0] for gi in range(NG) for a in range(3)}
PmapC = [lw.permute(masksC, [idxC[tuple((c[p[i]] if s[i] == 1 else 2 - c[p[i]]) for i in range(3))] for c in cube], masksC) for (p, s) in G]
offs = {a: lw.block_offsets(a) for a in range(3)}
def goff(gi, a, off):
    p, s = G[gi]; e = ext(a); return tuple((off[p[i]] if s[i] == 1 else e[p[i]] - 3 - off[p[i]]) for i in range(3))
def glab(gi, lab):
    p, s = G[gi]; out = tuple(lab[p[i]] for i in range(3))
    if out[2] != I or any(s[i] == -1 and out[i] != I for i in range(3)): return None
    return out
L = 216
for k in numbers:
    for lst in numbers[k]:
        for f in lst: L = L * f.denominator // math.gcd(L, f.denominator)
out = []; nclass = 0
for a in range(3):
    for w in itertools.product(range(D + 2), repeat=3):
        if I not in w: continue
        best = None
        for gi in range(NG):
            l2 = glab(gi, w)
            if l2 is not None:
                k = (img_axis[(gi, a)], l2)
                if best is None or k < best[0]: best = (k, gi)
        k, g = best; assert k in numbers, k; ac = k[0]; nclass += 1
        for j in range(4):
            j2 = offs[ac].index(goff(g, a, offs[a][j])); src = numbers[k][j2]
            out.append([a, list(w), j, [int(src[int(PmapC[g][P])] * L) for P in range(NP)]])
json.dump({'D': D, 'K': L, 'U': out}, open(sys.argv[2], 'w'))
print('written %s: D = %d, K = %d digits, %d classes with an I (of %d), %d lists' % (sys.argv[2], D, len(str(L)), nclass, 3 * (D + 2) ** 3, len(out)))
