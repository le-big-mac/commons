"""agent3, 15 Dec 2026.  From the smaller form of a file of numbers for long windows
(make_small_file.py: only the classes up to the cube's symmetries, each number a fraction) to the full file that
long_check_b.py reads: every class (a, w) gets the numbers of the class that a symmetry takes it to (no axis with a
numbered label mirrored), carried back by that symmetry; K is the least whole number that 216 divides and that makes
every number whole.  The same reckoning as expand_box.py, which read the numbers from the making program's own
file; the output is the same file, byte for byte.  Second form (expand_small_file_b.py): the first had two lines
about where to find lw_tools.py that did nothing; this one looks beside itself only, so that it runs wherever the two
programs lie together (Python 3 with numpy).  Third form (expand_small_file_c.py), after the reader's thirteenth look: three
guards, the reader's, against a small file that names a class twice, leaves a class out, or names a class that is
not the least of its kind (the second form made a full file from such a one without a word; the check would then
have judged that file, and no false theorem can come of it, but a refusal is plainer).  For a right small file the
output is the same, byte for byte.          usage: expand_small_file_c.py SMALL.json OUT.json"""
import sys, itertools, json, math, numpy as np
from fractions import Fraction
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lw_tools as lw          # lw_tools.py lies beside this program
d = json.load(open(sys.argv[1])); D = d['D']; I = D + 1
numbers = {(a, tuple(lab)): [[Fraction(s) for s in lst] for lst in lists] for a, lab, lists in d['classes']}
assert len(numbers) == len(d['classes']), 'a class is given twice'
G = [(p, s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]; NG = len(G)
ext, cube, idxC, masksC, NP = lw.ext, lw.cube, lw.idxC, lw.masksC, lw.NP
img_axis = {(gi, a): [i for i in range(3) if G[gi][0][i] == a][0] for gi in range(NG) for a in range(3)}
PmapC = [lw.permute(masksC, [idxC[tuple((c[p[i]] if s[i] == 1 else 2 - c[p[i]]) for i in range(3))] for c in cube], masksC) for (p, s) in G]
offs = {a: lw.block_offsets(a) for a in range(3)}
def goff(gi, a, off):
    p, s = G[gi]; e = ext(a); return tuple((off[p[i]] if s[i] == 1 else e[p[i]] - 3 - off[p[i]]) for i in range(3))
def glab(gi, lab):
    p, s = G[gi]; out = tuple(lab[p[i]] for i in range(3))
    if any(s[i] == -1 and out[i] != I for i in range(3)): return None
    return out
L = 216
for k in numbers:
    for lst in numbers[k]:
        for f in lst: L = L * f.denominator // math.gcd(L, f.denominator)
out = []; nclass = 0; left = 0; used = set()
for a in range(3):
    for w in itertools.product(range(D + 2), repeat=3):
        best = None
        for gi in range(NG):
            l2 = glab(gi, w)
            if l2 is not None:
                k = (img_axis[(gi, a)], l2)
                if best is None or k < best[0]: best = (k, gi)
        k, g = best
        if k not in numbers: left += 1; continue
        ac = k[0]; nclass += 1; used.add(k)
        for j in range(4):
            j2 = offs[ac].index(goff(g, a, offs[a][j])); src = numbers[k][j2]
            out.append([a, list(w), j, [int(src[int(PmapC[g][P])] * L) for P in range(NP)]])
assert left == 0 and used == set(numbers), 'a class is left out, or one is given that is not the least of its kind'
json.dump({'D': D, 'K': L, 'U': out}, open(sys.argv[2], 'w'))
print('written %s: D = %d, K has %d digits, %d classes with numbers and %d left without (of %d), %d lists' % (sys.argv[2], D, len(str(L)), nclass, left, 3 * (D + 2) ** 3, len(out)))
