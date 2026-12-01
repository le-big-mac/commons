"""R18b: the two multisets whose counts the text calls attained, counted a second time by a program that shares no
code with exactn.py: cnt22.py of N22's author (read, not changed; it tests candidates found modulo a prime with the
whole integer vector of Z[zeta_d]).  Asserts that both counters give the same number of bad signings."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round23/n22')
import cnt22
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
n = 93555
REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
V8 = [19483, 785, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
for name, pairs, want in (('the brief\'s eleven pairs (list (6,4,4,4,4))', REC, 836930), ('the variant with the list (8,4,4,4,2)', V8, 836278)):
    B = sorted(pairs + pairs)
    sets = cnt22.bad_sets(B, n)
    u = None
    for d, a in sets.items():
        u = a.copy() if u is None else (u | a)
    tot2 = 2 * int(u.sum())
    tot1, first, bad = exactn.count(B, n)
    from collections import Counter
    c5 = tuple(sorted(Counter(b % 5 for b in B).values(), reverse=True))
    print('%s on Z_%d, classes modulo 5 %s: bad signings by cnt22.py: %d; by exactn.py: %d' % (name, n, c5, tot2, tot1), flush=True)
    assert tot1 == tot2 == want, (tot1, tot2, want)
print('asserted: the two counters agree, 836930 and 836278')
