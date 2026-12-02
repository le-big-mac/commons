"""R20h, after the reports: referee r20hb's multisets N1, N2, N3, N4 (twelve pairs on Z_467775; read from its report,
not typed), counted again by the planner's lib24.pieces (all 16777216 signings as 3^12 rows; the counter of recvar.py).
ASSERTED: the 3-split (20,2,2); |T| = 335920; N1 (not heavy): 484818 outside sum 0, |N'(B)| = 17440, |S| = 4354;
N2, (12,4,4,2,2) with both pairs inside the twelve: |S| = 3938 = Q + rho, |N'(B)| = 28552; N3, (12,6,2,2,2) with both
pairs inside the twelve: |S| = 3774 = Q + rho; N4, (10,4,4,4,2) with P u P' a class of four: 500058 outside sum 0,
|N'(B)| = 29800, |S| = 7234.
usage: named3.py"""
import re, sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24/plan')
import lib24
from lib20h import *
REP = '/home/agent3/lean/lift-check/even/round24d/report-referee-r20hb.md'; n = 467775
txt = open(REP).read(); ms = {}
for name in ('N1', 'N2', 'N4'):
    m = re.search(r'\*\*%s\*\*[^\n]*?C = \[([0-9, ]+)\], P = \[([0-9, ]+)\], P′ = \[([0-9, ]+)\]' % name, txt)
    ms[name] = [[int(v) for v in m.group(k).split(',')] for k in (1, 2, 3)]
assert 'as N2 with 130401, 130401 in the place of 429777, 429777' in txt
ms['N3'] = [[130401 if v == 429777 else v for v in ms['N2'][0]], ms['N2'][1], ms['N2'][2]]
want = {'N1': dict(out=484818, Np=17440, S=4354), 'N2': dict(S=3938, Np=28552), 'N3': dict(S=3774), 'N4': dict(out=500058, Np=29800, S=7234)}
for name in ('N1', 'N2', 'N3', 'N4'):
    C, P, Pp = ms[name]; B = C + P + Pp
    assert len(B) == 24 and all(B[k] == B[k + 1] for k in range(0, 24, 2))
    pairs = B[0::2]; res, parts = lib24.pieces(pairs, n, verbose=False)
    cl = lib24.classes(B, 5); out = res['total'] - res['F0']
    assert res['split'] == [20, 2, 2] and res['T'] == T
    got = dict(out=out, Np=res['Np'], S=res['S'])
    for k, v in want[name].items(): assert got[k] == v, (name, k, got[k], v)
    heavy = len(cl) == 5 and all(x % 2 == 0 for x in cl)
    extra = ''
    if name == 'N2': assert tuple(cl) == (12,4,4,2,2) and res['S'] == Q((12,4,4,2,2), 0) + REST[(10,4,4,2,2)]; extra = '; Q + rho = %d + %d' % (Q((12,4,4,2,2), 0), REST[(10,4,4,2,2)])
    if name == 'N3': assert tuple(cl) == (12,6,2,2,2) and res['S'] == Q((12,6,2,2,2), 0) + REST[(10,6,2,2,2)]; extra = '; Q + rho = %d + %d' % (Q((12,6,2,2,2), 0), REST[(10,6,2,2,2)])
    if name == 'N1': assert not heavy and out <= NOTHEAVY; extra = '; not heavy; %d below 493054' % (NOTHEAVY - out)
    if name == 'N4': assert tuple(cl) == (10,4,4,4,2)
    print('%s on Z_%d: classes modulo 5 %s; %d bad signings, %d outside sum 0 = T %d + S %d + W %d + N\' %d%s (the referee\'s numbers, asserted)' % (name, n, cl, res['total'], out, res['T'], res['S'], res['W0'], res['Np'], extra), flush=True)
print('four multisets of referee r20hb counted again; every number asserted equal to the report\'s')
