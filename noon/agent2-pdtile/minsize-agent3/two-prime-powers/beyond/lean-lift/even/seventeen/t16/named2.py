"""T16, after the referees' reports.  The referees' multisets recounted exactly: by the brief's recount16.count and by t16lib.analyse
(T14's library), with the pieces of the rows; pairs of bad signings of a class of eight and a class of six (Lemma P86);
the multiset on Z_49 of the first referee's change 1."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
import numpy as np
import recount16, t16lib
def look(name, B, n):
    c = recount16.count(B, n); r = t16lib.analyse(B, n); A, s, bm, N, II, III = r['masks']; F0 = s == 0
    line = '%s: %s on Z_%d: recount16 %d; t16lib %d; outside F_0 %d; N\' %d; II outside F_0 %d (outside N\' too: %d); III outside F_0 %d (outside N\' too: %d); different elements: %d' % (name, sorted(B), n, c, r['total'], r['beyond'], r['Np'], r['II'], r['IIx'], r['III'], r['IIIx'], len(set(b % n for b in B)))
    if r['j0'] and len(r['split']) == 3:
        cl = sorted(set(b % 3 ** r['j0'] for b in B)); sums = [A[:, [i for i, b in enumerate(B) if b % 3 ** r['j0'] == c_]].sum(axis=1) for c_ in cl]
        eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
        line += '; 3-split %s; three equal sums outside F_0: %d; II outside F_0 with sums not all equal: %d (outside N\' too: %d)' % (r['split'], 2 * int((II & ~F0 & eq).sum()), 2 * int((II & ~F0 & ~eq).sum()), 2 * int((II & ~F0 & ~eq & ~N).sum()))
    else: line += '; 3-split %s' % (r['split'],)
    byd = {}
    first = np.zeros(len(s), dtype=np.int64)
    for d in sorted(bm):
        m = bm[d] & ~F0 & (first == 0); first[m] = d
        if m.any(): byd[d] = 2 * int(m.sum())
    line += '; outside F_0 by the least divisor: %s; live levels of 5: %s; of 7: %s' % (byd, t16lib.live_levels(B, n, 5), t16lib.live_levels(B, n, 7))
    print(line, flush=True)
def pairs(C, K, n):
    """pairs (eta, eta') of bad signings of C and K, bad at one common divisor of n, not both of sum 0 (all signings: 4 times the half-half count)"""
    A1, b1 = t16lib.badmasks(C, n); A2, b2 = t16lib.badmasks(K, n); s1 = A1.sum(axis=1); s2 = A2.sum(axis=1)
    M = np.zeros((len(s1), len(s2)), dtype=bool)
    for d in b1: M |= b1[d][:, None] & b2[d][None, :]
    M &= ~((s1 == 0)[:, None] & (s2 == 0)[None, :])
    return 4 * int(M.sum())
REC = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
look("second referee, change 4 (|S'| = 10)", [0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 14], 15)
look("second referee, E3 (15218, not eight pairs)", [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 593, 620, 700, 700, 908, 935], 945)
look("second referee, E4 (row (12,2,2): S = 34)", [109, 214, 297, 494, 507, 510, 599, 903, 936, 936, 960, 996, 1035, 1065, 1101, 1113], 1155)
look("second referee, row (12,2,2), largest met", [71, 144, 253, 348, 422, 438, 579, 579, 690, 711, 792, 807, 819, 820, 843, 852], 945)
look("second referee, E1: the brief's multiset modulo 315", [b % 315 for b in REC], 315)
look("second referee, E1: the brief's multiset modulo 135", [b % 135 for b in REC], 135)
look("third referee, change 3, row (10,4,2)", [29, 29, 135, 135, 327, 327, 360, 360, 396, 396, 573, 573, 784, 784, 784, 784], 945)
look("third referee, change 3, row (8,4,4)", [29, 29, 81, 81, 327, 327, 569, 569, 573, 573, 675, 675, 784, 784, 784, 784], 945)
look("third referee, change 3, row (8,6,2)", [280, 280, 297, 297, 505, 505, 543, 543, 595, 595, 650, 650, 789, 789, 891, 891], 945)
print("third referee, 5 (a): pairs of [0,0,0,0,1,1,2,2] and [0,0,3,3,6,6] on Z_9: %d" % pairs([0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], 9))
print("the pairs of the two classes of six of the brief's multiset on Z_945: %d" % pairs([b for b in REC if b % 3 == 1], [b for b in REC if b % 3 == 2], 945))
B49 = [0, 0, 0, 0, 7, 14, 21, 28, 35, 42, 1, 2, 3, 4, 5, 6]; A, bm = t16lib.badmasks(B49, 49); F0 = A.sum(axis=1) == 0
print("first referee, change 1: %s on Z_49: live levels of 7: %s; signings outside F_0 bad at 7: %d, bad at 49: %d" % (B49, t16lib.live_levels(B49, 49, 7), 2 * int((bm[7] & ~F0).sum()), 2 * int((bm[49] & ~F0).sum())))
