"""R10104, after the referees' reports: the pairs of classes of ten of referee r10104a's report, recounted by my own
counter (Pi counted from the definition; tables by fast10.bad_table_fast, which is exact), each analysed by
a1010r.analyse_r (all assertions of Lemma A1010, of Lemma A1010+ and of Argument R).  EXPECTED: the referee's counts,
written here from its report and its outputs before the run; printed as MET or NOT MET.
usage: t_after10.py small | big"""
import sys, time
import numpy as np
import r10lib as L
import fast10
import a1010r as AR

DENSE = L.bad_table
PAIRS = [
 ('r1', 8505, [0, 0, 5670, 5670, 2835, 5265, 4375, 6805, 245, 2675], [0, 0, 7056, 7056, 5607, 5607, 1218, 1218, 7539, 7539], 10956, 50),
 ('r2', 93555, [51030, 0, 31185, 31185, 62370, 22275, 63910, 74845, 85295, 87725], [0, 0, 32571, 32571, 65142, 65142, 60753, 60753, 84084, 84084], 10996, 70),
 ('s4', 2297295, [1310310, 0, 0, 0, 1893970, 11935, 11935, 11935, 1602965, 898535], [0, 0, 1072071, 1072071, 2144142, 2144142, 663663, 663663, 2246244, 2246244], 11008, 104),
 ('r4', 20675655, [11277630, 1216215, 13783770, 13783770, 18024930, 9845550, 10635625, 16540525, 13089440, 14682305], [0, 0, 17153136, 17153136, 13630617, 13630617, 2960958, 2960958, 18327309, 18327309], 11044, 94),
 ('r8', 8122699850265, [5907418072920, 5733670482540, 2735981858610, 7194128616675, 1457920485945, 7349109388335, 6986190406195, 4873619910160, 6463036761545, 3123754666670], [0, 0, 1143194793741, 1143194793741, 2286389587482, 2286389587482, 6337711488108, 6337711488108, 6177263096004, 6177263096004], 11076, 110),
 ('q8', 2707566616755, [492284839410, 318537249030, 2034020143155, 1077033667710, 53997055035, 530052723915, 1571057172685, 2166053293405, 1047903528035, 416188049915], [0, 0, 2346557734521, 2346557734521, 1985548852287, 1985548852287, 2226221440443, 2226221440443, 661849617429, 661849617429], 11028, 118),
]

if __name__ == '__main__':
    which = sys.argv[1]
    # the fast table against the dense one of R1084's library, on the pair r1 and every divisor of 8505
    for T in (PAIRS[0][2], PAIRS[0][3]):
        a = DENSE(T, 8505); b = fast10.bad_table_fast(T, 8505)
        assert all((a[d] == b[d]).all() for d in a)
    print('fast table = dense table on the two classes of r1, every divisor of 8505 (ASSERTED)', flush=True)
    fast10.use()
    for name, n, X, Y, exp, part in PAIRS:
        if (which == 'small') != (n < 10 ** 8): continue
        t0 = time.time()
        case, P, rnum, info = AR.analyse_r(n, X, Y)
        print('%s: Z_%d (%d divisors), X = %s, Y = %s: |Pi| = %d (the referee\'s count %d: %s) (type A %d, B %d, C %d); case %s; the number of the case by Argument R %d; partners of each signing of N\'(Y) in step (b): %s (the referee\'s %d: %s)  [%d s]' % (
            name, n, len(L.divisors(n)), X, Y, P, exp, 'MET' if P == exp else 'NOT MET', info['tA'], info['tB'], info['tC'], case, rnum, info['partners'], part,
            'MET' if info['partners'] == [part, part] else 'NOT MET', time.time() - t0), flush=True)
