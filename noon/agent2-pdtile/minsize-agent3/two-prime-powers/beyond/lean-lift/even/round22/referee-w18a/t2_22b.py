"""Second look: the first family of Remark 15 counted whole (the class with 8468 tripled on Z_1215, two pairs of equal
elements with every pair of residues modulo 5), from the definition with rf.py."""
import itertools, time
import rf
from t2_22 import count
C = [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315]
n3 = 1215
C3 = [(3 * x) % n3 for x in C]
t0 = time.time(); res = {}; best = 0
for r, rp in itertools.product(range(5), repeat=2):
    a = rf.crt([1, r], [3, 5]); b = rf.crt([2, rp], [3, 5])
    B = C3 + [a, a, b, b]
    j1, classes = rf.split3(B, n3)
    assert tuple(len(k) for k in classes) == (18, 2, 2)
    c, f0 = count(B, n3)
    res[c - f0] = res.get(c - f0, 0) + 1; best = max(best, c)
print('the class with 8468 tripled on Z_1215, 25 multisets: largest number of bad signings', best, '; outside sum 0, how often:', sorted(res.items()), '; seconds %.0f' % (time.time() - t0))
