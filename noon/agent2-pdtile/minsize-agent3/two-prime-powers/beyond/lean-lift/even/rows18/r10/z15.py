"""R10: all multisets of eighteen elements of Z_15 with classes (10,4,4) modulo 3, up to the symmetries of the counts
(permutations of the five residues modulo 5 leave every count below unchanged; exchange of the two classes of four).
Counts by formula ((F1) at 3 and at 5: a signing is bad at 15 iff the 3x5 matrix of cell sums is M[c][t] = a_c + b_t;
bad at 5 iff the five column sums are equal; bad at 3 iff the three row sums are equal).  On Z_15: III is empty.
S' = bad at 15, row sums not all equal, sum not 0.  N' = bad at 5, sum not 0.  Prints the largest |S' u N'| by column sums."""
import sys, itertools
from math import comb
from collections import defaultdict
ROW = (10, 4, 4)
def cols_multisets(total, k, start=None, allc=None):
    # sorted lists of k columns (triples) adding up to total
    if allc is None:
        allc = [(a, b, c) for a in range(total[0] + 1) for b in range(total[1] + 1) for c in range(total[2] + 1)]
        allc.sort()
        start = 0
    if k == 0:
        if total == (0, 0, 0): yield []
        return
    for i in range(start, len(allc)):
        c = allc[i]
        if c[0] > total[0] or c[1] > total[1] or c[2] > total[2]: continue
        rest = (total[0] - c[0], total[1] - c[1], total[2] - c[2])
        for tail in cols_multisets(rest, k - 1, i, allc): yield [c] + tail
def C(n, s):
    if (n + s) % 2 or abs(s) > n: return 0
    return comb(n, (n + s) // 2)
def counts(cols):
    """returns (N5 = bad at 5 outside F_0, S = S', SnotN = S' outside N', SY0: part of S' with sigma(Y) = 0)"""
    nC = [c[0] for c in cols]; nY = [c[1] for c in cols]; nZ = [c[2] for c in cols]
    # N5: equal column sums q != 0
    N5 = 0
    for q in range(-18, 19):
        if q == 0: continue
        p = 1
        for c in cols:
            p *= C(sum(c), q)
            if p == 0: break
        N5 += p
    S = 0; SnotN = 0
    for m in itertools.product(*[range(-x, x + 1, 2) for x in nZ]):
        wz = 1
        for t in range(5): wz *= C(nZ[t], m[t])
        bconst = len(set(m)) == 1
        for dY in range(-8, 9):
            wy = 1
            for t in range(5):
                wy *= C(nY[t], m[t] + dY)
                if wy == 0: break
            if wy == 0: continue
            for dC in range(-14, 15):
                if dY == 0 and dC == 0: continue
                if 3 * sum(m) + 5 * dY + 5 * dC == 0: continue
                wc = 1
                for t in range(5):
                    wc *= C(nC[t], m[t] + dC)
                    if wc == 0: break
                if wc == 0: continue
                # row sums: Z: sum m ; Y: sum m + 5 dY ; C: sum m + 5 dC ; not all equal since (dY, dC) != (0, 0)
                S += wz * wy * wc
                if not bconst: SnotN += wz * wy * wc
    return N5, S, SnotN
if __name__ == '__main__':
    seen = set(); best = defaultdict(lambda: (-1, None)); bestS = defaultdict(lambda: (-1, None)); n = 0
    hist = defaultdict(int)
    for cols in cols_multisets(ROW, 5):
        sw = tuple(sorted((c[0], c[2], c[1]) for c in cols)); key = min(tuple(cols), sw)
        if key in seen: continue
        seen.add(key); n += 1
        N5, S, SnotN = counts(cols)
        s = tuple(sorted((sum(c) for c in cols), reverse=True))
        U = N5 + SnotN
        if U > best[s][0]: best[s] = (U, (N5, S, SnotN, cols))
        if S > bestS[s][0]: bestS[s] = (S, (N5, S, SnotN, cols))
    print('matrices up to symmetry:', n)
    print('largest |S\' u N\'| on Z_15, by the sizes of the classes modulo 5 (the fourteen largest), with (N5, S\', S\' outside N\', columns (C,Y,Z)):')
    for s, (U, d) in sorted(best.items(), key=lambda kv: -kv[1][0])[:14]: print('  ', s, U, d)
    print('largest |S\'| by structure (the fourteen largest):')
    for s, (U, d) in sorted(bestS.items(), key=lambda kv: -kv[1][0])[:14]: print('  ', s, U, d)
    print('heavy structures:')
    for s in [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]:
        print('  ', s, 'largest union', best[s], ' largest S\'', bestS[s])
