"""Referee's second family for Lemma S: usage ext15.py SEED SECONDS big BUDGET
The residues prime to 3 are those of the brief's multiset with 4654 (heavy at 5 and at 7, (5,1^10) at 11, (3,1^12) at 13,
so |N| = 1202, the largest value that Lemma B15 allows together with 'heavy at 5'); the 3-tree is built for each of the
26 other first splits; the climb exchanges the residues prime to 3 of two elements or changes the deeper digits of 3
(seven moves in ten each kind), and in one move in ten changes one residue freely.  Same assertions as climb15.py
(its definitions and its main loop are taken from its text, unchanged)."""
import sys
src = open('/home/agent3/lean/lift-check/even/fifteen/referee-t15c/climb15.py').read(); cut = src.index("SPLITS = list(ROWS)")
exec(src[:cut])
BRIEF = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
BIG = [[(3, 2), (5, 1), (7, 1), (11, 1), (13, 1)], [(3, 2), (5, 1), (7, 1), (11, 1), (13, 1)], [(3, 3), (5, 1), (7, 1), (11, 1), (13, 1)]]
def start_ext(split, comps):
    res, j0 = start(split, comps); perm = list(range(M)); rnd.shuffle(perm)
    for i in range(M):
        for ci in range(1, len(comps)): res[i][ci] = BRIEF[perm[i]] % comps[ci][0]
    return res, j0
def neighbour_ext(res, comps, j0):
    u = rnd.random()
    if u < 0.1: return neighbour(res, comps, j0)
    new = [r[:] for r in res]; i = rnd.randrange(M)
    if u < 0.6 or comps[0][1] == j0:
        j = rnd.randrange(M); new[i][1:], new[j][1:] = res[j][1:], res[i][1:]; return new
    low = res[i][0] % 3 ** j0; top = 3 ** (comps[0][1] - j0)
    same = [j for j in range(M) if res[j][0] % 3 ** j0 == low and j != i]
    if same and rnd.random() < 0.5: new[i][0] = res[rnd.choice(same)][0]
    else: new[i][0] = low + 3 ** j0 * rnd.randrange(top)
    return new
tail = src[cut:]
assert tail.count('start(split, comps)') == 1 and tail.count('neighbour(res, comps, j0)') == 1
exec(tail.replace('start(split, comps)', 'start_ext(split, comps)').replace('neighbour(res, comps, j0)', 'neighbour_ext(res, comps, j0)'))
