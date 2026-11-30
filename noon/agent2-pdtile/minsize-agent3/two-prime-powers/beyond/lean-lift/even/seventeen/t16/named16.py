"""T16.  The named multisets recounted: by the brief's recount16.count (cyclotomic polynomials by integer division; shares nothing
with my programs) and by t16lib.analyse (T14's library: N', II, III), with the set S' of Lemma E664 and the structure of 5."""
import sys, re
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
import numpy as np
from collections import Counter
import recount16, t16lib
def struct(B, n, p):
    lv = t16lib.live_levels(B, n, p); return {i: lv[i] for i in sorted(lv)}
def look(name, B, n, want=None):
    c = recount16.count(B, n); r = t16lib.analyse(B, n); A, s, bm, N, II, III = r['masks']; F0 = s == 0
    line = '%s: %s on Z_%d: recount16 %d; t16lib %d (sum 0: %d; N\' %d; II outside F_0 %d; III outside F_0 %d)' % (name, sorted(B), n, c, r['total'], r['F0'], r['Np'], r['II'], r['III'])
    if r['j0'] and len(r['split']) == 3:
        cl = sorted(set(b % 3 ** r['j0'] for b in B)); sums = [A[:, [i for i, b in enumerate(B) if b % 3 ** r['j0'] == c]].sum(axis=1) for c in cl]
        eq = (sums[0] == sums[1]) & (sums[1] == sums[2]); line += '; 3-split %s; three equal sums outside F_0: %d; S\' %d' % (r['split'], 2 * int((II & ~F0 & eq).sum()), 2 * int((II & ~F0 & ~eq).sum()))
    line += '; live levels of 5: %s; of 7: %s' % (struct(B, n, 5), struct(B, n, 7))
    if want is not None: line += '; expected %d: %s' % (want, 'EQUAL' if c == want == r['total'] else 'DIFFERENT')
    print(line, flush=True)
look("the brief's multiset", [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908], 945, 15218)
look("my search, run 301, Z_945", [431, 431, 578, 578, 582, 582, 681, 681, 685, 685, 689, 689, 847, 847, 915, 915], 945, 15218)
look("my search, run 301, Z_2835", [677, 677, 940, 940, 1348, 1348, 1644, 1644, 1716, 1716, 2062, 2062, 2135, 2135, 2733, 2733], 2835, 15218)
look("my search, run 302, Z_2835", [619, 619, 1017, 1017, 1406, 1406, 1533, 1533, 1919, 1919, 1951, 1951, 1960, 1960, 2580, 2580], 2835, 15218)
# from the test outputs: the multisets with the largest S and the largest N' (taken from the files named)
for f, key in (('test-row664-hash-33.out', 'with the largest S: '), ('test-row664-hash-33.out', 'the multiset with the largest count beyond F_0: '), ('test-prime3-hash-22.out', "with the largest N': ")):
    txt = open(f).read(); m = re.search(re.escape(key) + r'\(\[([0-9, ]+)\], (\d+)\)', txt)
    if m: look('from %s, "%s"' % (f, key.strip(': ')), [int(x) for x in m.group(1).split(',')], int(m.group(2)))
