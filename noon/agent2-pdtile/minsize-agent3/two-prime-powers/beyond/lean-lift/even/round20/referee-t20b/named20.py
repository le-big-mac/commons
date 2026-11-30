# Referee's hand-built multisets of twenty elements for Lemmas L173 and L155 (exact counts from the definition).
import exactlib as X
import buildcls as G

def build(cls, depth, u5=True, u7=True):
    B = []
    for c, els in enumerate(cls):
        B += G.to_mod(els, depth, u5, u7, shift=c)
    return B, 3 ** (depth + 1) * (5 if u5 else 1) * (7 if u7 else 1)

def show(name, cls, depth, lemma, row, expect=None):
    B, n = build(cls, depth)
    a = X.analyse(B, n)
    assert a['IIIout'] <= lemma and a['out'] <= row, ('FAILS', name, a)
    print('%s: Z_%d %s\n    first split %s, bad %d, outside F_0 %d, N\' %d, II outside F_0 %d, |III \\ F_0| %d (lemma %d; row %d)%s'
          % (name, n, B, a['split'], a['bad'], a['out'], a['Np'], a['IIout'], a['IIIout'], lemma, row,
             '' if expect is None else '; expected by hand %d: %s' % (expect, 'EQUAL' if expect == a['IIIout'] else 'DIFFERENT')))

# (a) (17,3): C = (15,1,1) at the level of T = (1,1,1); C_15 with a single element is (4,4,4,2,2) at 5: 128 signings of N'
c15 = [(0, r, 0) for r in [0] * 4 + [1] * 4 + [2] * 4 + [3] * 2 + [4]]
C = c15 + [(1, 4, 0), (2, 4, 0)]
T = [(0, 0, 0), (1, 0, 0), (2, 0, 0)]
show('(a) (17,3), b + 2o with o = 128', [C, T], 1, 30688, 32866, 12870 + 2 * 128)
# (a') the same with (4,2,2,2,2,2,2) at 7 on the sixteen: 136
r7 = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6]
c15 = [(0, r, s) for r, s in zip([0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 4, 0, 1, 2], r7)]
C = c15 + [(1, 4, 6), (2, 4, 6)]
show("(a') (17,3), the sixteen also (4,2^6) at 7", [C, T], 1, 30688, 32866)
# (b) (15,5): K = (3,1,1) and C = (13,1,1) at one level; C_13 with a single element is (4,4,2,2,2) at 5
c13 = [(0, r, 0) for r in [0] * 4 + [1] * 4 + [2] * 2 + [3] * 2 + [4]]
C = c13 + [(1, 4, 0), (2, 4, 0)]
K = [(0, 0, 0)] * 3 + [(1, 0, 0), (2, 0, 0)]
show('(b) (15,5), K (3,1,1) and C (13,1,1) at one level', [C, K], 1, 24428, 26606, 3 * 3432 + 6 * 32)
# (c) (15,5): K = (3,1,1) one level above the split of C = (13,2), whose class of thirteen is (11,1,1) at the level of K;
#     K with five different residues modulo 5 (five equal signs are bad at 5), the thirteen (9,1,1,1,1) at 5
c13 = [(0, r, 0) for r in [0] * 9 + [1, 2]] + [(3, 3, 0), (6, 4, 0)]
C = c13 + [(1, 0, 0), (1, 0, 0)]
K = [(0, 0, 0), (0, 1, 0), (0, 2, 0), (3, 3, 0), (6, 4, 0)]
show('(c) (15,5), K (3,1,1) above the split of C (13,2)', [C, K], 2, 24428, 26606)
# (d) (15,5): K = (3,2) below the split of C = (13,1,1)
c13 = [(0, r, 0) for r in [0] * 9 + [1, 2, 3, 4]]
C = c13 + [(3, 0, 0), (6, 0, 0)]
K = [(0, 0, 0)] * 3 + [(1, 0, 0)] * 2
show('(d) (15,5), K (3,2) below the split of C (13,1,1)', [C, K], 2, 24428, 26606)
