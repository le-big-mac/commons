"""The referees' multisets and the multisets of the statements added after the reports, recounted with my counter
(from the definition, all divisors) and put through check17 of test17r.py."""
from test17r import *
BR = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
def show(name, B, n, chk=True):
    a = An(B, n); tot = cnt(a.bad)
    line = '%s: %s on Z_%d: bad signings %d; 3-split %s; N %d; N_q %s' % (name, B, n, tot, a.split, cnt(a.N), {q: cnt(a.Nq[q]) for q in PR if cnt(a.Nq[q])})
    if a.j0 is not None:
        II = a.Z.copy(); III = a.Z.copy()
        for d in a.bv:
            if vp(d, 3) == a.j0: II |= a.bv[d]
            elif vp(d, 3) > a.j0: III |= a.bv[d]
        line += '; II %d (outside N %d); III %d' % (cnt(II), cnt(II & ~a.N), cnt(III))
    print(line)
    if chk and len(B) == 17: check17(B, n, 'named-r')
    return a
print('--- the second referee: the largest counts by modulus (the brief\'s multiset reduced)')
for n in (15015, 19635, 23205, 36465): show('modulo %d' % n, [b % n for b in BR], n)
print('--- the first referee: 3788 without "heavy at 5" (two multisets); 932 at 7 with N_7 and N_17 sharing signings')
a = show('3788, first', [46410, 32760, 19110, 5460, 76895, 25845, 59880, 8830, 42865, 76900, 25850, 64526, 76461, 3311, 66297, 44198, 22099], 85085)
a = show('3788, second', [46410, 32760, 19110, 5460, 76895, 50155, 23415, 81760, 55020, 28280, 1540, 40216, 27841, 15466, 54142, 7733, 46409], 85085)
for name, B, n in (('932 beside 70, 20, 2', [46410, 32760, 19110, 56511, 42861, 67172, 40432, 64743, 38003, 62314, 35574, 74250, 61875, 49500, 37125, 24750, 12375], 85085),
                   ('the 1342', [386750, 373100, 359450, 396851, 383201, 322427, 210602, 149828, 38003, 402654, 290829, 74250, 61875, 304755, 122210, 365090, 182545], 425425),
                   ('932 on Z_35, b_0 in the class of four of 5', [0, 0, 0, 21, 21, 7, 7, 28, 28, 14, 14, 15, 30, 10, 25, 5, 20], 35),
                   ('932 on Z_35, b_0 in a class of two of 5 (mine)', [0, 0, 0, 0, 21, 21, 7, 7, 28, 28, 14, 29, 9, 24, 4, 19, 34], 35)):
    a = show(name, B, n); h7 = a.heavy(7, 11); extra = a.Nq[7] & ~a.bv[7 ** h7[0]]
    print('     N_7 beyond "bad at 7^l": %d signings with sums %s; shared by N_7 and N_17: %d; sum of the |N_q| %d' % (cnt(extra), a.sums(extra), cnt(a.Nq[7] & a.Nq[17]), sum(cnt(a.Nq[q]) for q in PR)))
print('--- the third referee: 14804 for (13,3,1); 13748 for (11,5,1); II = 10398 on Z_1365')
show('14804', [156520, 88011, 24585, 238735, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825], 255255)
show('13748', [156520, 88011, 24585, 153650, 248460, 112710, 65065, 159450, 53592, 218680, 43428, 91845, 249249, 106960, 189615, 223650, 26740], 255255)
show('II = 10398', [546, 576, 1173, 357, 366, 834, 1293, 405, 864, 876, 879, 1335, 909, 472, 472, 472, 17], 1365)
print('--- the second referee: sixteen elements')
for name, B, n in (('(5,5,2,2,2) at 5, level 1 live without a signing', [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4], 25), ('136 = 128 + 8', [0, 0, 0, 0, 1, 1, 16, 16, 17, 17, 32, 32, 33, 33, 34, 34], 35), ('70 at ((10,1^6); 0)', [0, 0, 0, 0, 0, 0, 21, 7, 28, 14, 15, 30, 10, 25, 5, 20], 35)):
    a = An(B, n); check_Nq(a, 'named-r')
    print('%s: %s on Z_%d: outside sum 0: N\' %d; by divisor %s; live levels of 5: %s' % (name, B, n, cnt(a.N & ~a.F0), {d: cnt(a.bv[d] & ~a.F0) for d in sorted(a.bv) if d > 1 and (a.bv[d] & ~a.F0).any()}, sorted(a.live.get(5, {}))))
