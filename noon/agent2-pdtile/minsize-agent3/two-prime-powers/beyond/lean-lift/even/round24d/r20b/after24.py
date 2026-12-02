r"""R20b, after the two referees' reports: the clauses added then, ASSERTED on the exact sets of frame24.analyse, for B one
full group (6,6,4,4,4) modulo 5 (after struct24.check, whose result `out` it takes):
 every placement: eta and eta' are one-to-one on S \ S_5 and map it into A(A), A(A'); so |S \ S_5| <= 514   [Statement 6 (i+)]
     at most 2 signings of A (of A') outside F_0 are bad at some e > 1 prime to 105 (g prime to 7)               [Statement 7+]
 (beta'), (gamma), (delta1): no value of eta or eta' is taken twice; |S| <= min(|A(A)|, |A(A')|) <= 514         [Statement 6 (i+)]
 (alpha), (beta): the signings of S with eta in Pure(A) are exactly those bad at some 3^j0*e with 5 | e (S_1 = S_5), for A and A'
 (delta2): |S| <= 1684, 1134, 1146 by the sizes of A                                                             [Statement 6 (delta2+)]
 (alpha): under the hypothesis of Statement 7: |S| <= 7202                                                        [Statement 7+]
     X_W > 31848 gives X_W = 31850 = |Z(C)|                                                                       [Statement 8+]
     if |Z(C)| > 31848: the 3-split (8,6,6), FORM(l) for one l, l the first live level of 7 of B, and by the structure of B
     at level l the bounds of Statements 9 (as changed), 9+ and 9++ for |A(B)|, |S| and the count; at most 501570 if
     X_W <= 31848 and at most 501578 always; where a pair is split and B is one of the four full groups, the side that has
     lost the split pair has no signing outside F_0 bad at 7^l
     if the count is 501954: P u P' is one class of four modulo 7^l and modulo 11^a                               [Remark R24' (6)]
usage: import after24"""
import numpy as np
from collections import Counter
import struct24

NB = {(5, 5, 4, 4, 4): 1684, (6, 5, 4, 4, 3): 1134, (6, 6, 4, 3, 3): 1146}

def check2(res, out):
    B, n, j0 = res['B'], res['n'], res['j0']; C, P, P2 = B[:20], B[20:22], B[22:24]
    pl = out['pl']; S = res['S_idx']; nS = len(S); tot = res['out_F0']
    S5 = np.zeros(1 << 24, dtype=bool)
    for d, s in res['badII'].items():
        if (d // 3 ** j0) % 5 == 0: S5[s] = True
    S5 &= res['Sset']; s5S = S5[S]
    info = dict(pl=pl, nS5=int(s5S.sum()), row='', bound=None)
    for name, sd, eS in (('A', res['sideA'], res['etaS']), ('A2', res['sideA2'], res['eta2S'])):
        es = sd['es']; mask = sd['mask']; b5 = 1 << es.index(5)
        m15 = sum(1 << t for t, e in enumerate(es) if e % 5); E = ((mask & m15) != 0) & ~sd['F0']; nE = int(E.sum())
        e0 = eS[~s5S]
        assert len(np.unique(e0)) == len(e0) and E[e0].all() and len(e0) <= nE <= 514
        m105 = sum(1 << t for t, e in enumerate(es) if e % 5 and e % 7)
        ng7 = int((((mask & m105) != 0) & ~sd['F0']).sum()); assert ng7 <= 2
        if pl in ('alpha', 'beta'):
            assert (((mask & b5) != 0)[eS] == s5S).all()
        info['nE_' + name] = nE; info['ng7_' + name] = ng7
    if pl in ("beta'", 'gamma', 'delta1'):
        assert info['nS5'] == 0 and res['eta_twice_A'] == 0 and res['eta_twice_A2'] == 0 and nS <= min(info['nE_A'], info['nE_A2']) <= 514
    if pl == 'delta2':
        assert nS <= NB[out['inf']['A']['u']] and nS <= res['NA'] + res['ExcPA']
    if pl == 'alpha':
        if out['s7']: assert nS <= 7202
        if res['XW'] > 31848: assert res['XW'] == 31850 and res['ZC'] == 31850
        j1, sp = struct24.split_level(C, n)
        if res['ZC'] > 31848:
            assert res['ZC'] == 31850 and sp == [8, 6, 6]
            fl = struct24.form(C, n, j1); assert fl is not None and len(fl) == 1; l = fl[0]; q = 7 ** l
            assert struct24.live_levels(B, 7, n)[0] == l
            lst = tuple(struct24.sizes(B, q)); one = len({x % (q // 7) for x in B}) == 1
            inP = P[0] % q == P[1] % q; inP2 = P2[0] % q == P2[1] % q
            hi = res['XW'] > 31848; X = 31850 if hi else 31848
            if hi: assert inP and inP2
            if not (one and lst in struct24.FOUR):
                first = len({x % (q // 7) for x in C}) == 1 and tuple(struct24.sizes(C, q)) == (4, 4, 4, 2, 2, 2, 2)
                aB = 1360; sB = 7714; row = 'none of the four'
                if hi and not first: aB = 336; row = 'none of the four: a group with classes of odd and of even size'
                elif hi: row = 'none of the four: the first list with a pair outside'
            elif inP and inP2:
                aB = struct24.FOUR[lst] + 8
                if P[0] % q != P2[0] % q: sB = 7202; row = '%s, the pairs on two classes' % (lst,)
                else:
                    assert out['q7'] is not None and out['q7'][0] == l and out['q7'][1] in (256, 224)
                    sB = 7200 + out['q7'][1] + 2; row = '%s, both pairs on one class' % (lst,)
            else:
                assert not hi
                aB = struct24.FOUR[lst] + 8; sB = 7294; row = '%s, a pair over two classes' % (lst,)
                for split, sd in ((not inP2, res['sideA']), (not inP, res['sideA2'])):      # the side without the split pair
                    if split:
                        bit = 1 << sd['es'].index(q)
                        assert int((((sd['mask'] & bit) != 0) & ~sd['F0']).sum()) == 0
            assert res['AB'] <= aB and res['Np'] <= 28872 + aB and nS <= sB
            b = 335920 + 4 * X + sB + 28872 + aB
            assert tot <= b and b <= (501578 if hi else 501570)
            info['row'] = row + ('' if hi else '; X_W <= 31848'); info['bound'] = b
        if tot == 501954:
            for p in (7, 11):
                lv = struct24.live_levels(B, p, n)[0]; cl = {x % p ** lv for x in P + P2}
                assert len(cl) == 1 and Counter(x % p ** lv for x in B)[cl.pop()] == 4
    return info
