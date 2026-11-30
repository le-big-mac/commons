# the brief's multiset reduced modulo 135 (no prime 7), exact, by divisor
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc
REC = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
for n in (135, 315, 189):
    B = sorted(b % n for b in REC)
    tot, f0, least, each = rc.by_least_divisor(B, n)
    R = rc.analyse(B, n)
    print('modulo', n, ':', B, ': bad signings', tot, '; outside F_0', tot - f0, '; by least divisor', least, '; split', R['split'], 'three equal sums', R.get('eq3'), 'S\'', R.get('Sp'), 'III', R['III'], 'N\'', R['Np'])
