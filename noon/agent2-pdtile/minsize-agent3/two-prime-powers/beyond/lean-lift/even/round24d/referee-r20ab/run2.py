# Second look: my counter (cnt24.py, deep) on multisets of twenty-four elements, with the case of the list computed from the multiset,
# asserting Lemma SP (iii) (eta, eta' one-to-one on S outside case delta=), Lemma SP (ii) (delta) with Lemma V22 (e) (1734, 634, 658;
# |Exc(A)| <= 610, 60, 72), Theorem R24 by case with the changed numbers, and Lemma I24 (b).
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24d/referee-r20ab')
from cnt24 import analyse, split3, first_level, vp

V22 = {(5, 5, 4, 4, 4): (610, 1124, 1734), (6, 5, 4, 4, 3): (60, 574, 634), (6, 6, 4, 3, 3): (72, 586, 658)}
BOUND = {'alpha': 501954, 'beta': 500926, 'betaprime': 498850, 'gamma': 498850, 'delta!=': 498850, 'delta=': 500070}
SB = {'alpha': 7714, 'beta': 4366, 'betaprime': 514, 'gamma': 514, 'delta!=': 514, 'delta=': 1734}

def case_of(elems0, n):
    j0, cls = split3(elems0, n)
    C = [elems0[t] for t in cls[0]]; P = [elems0[t] for t in cls[1]]; Q = [elems0[t] for t in cls[2]]
    B = C + P + Q
    i, groups = first_level(B, n, 5)
    if i is None or len(groups) != 1 or groups[0] != [6, 6, 4, 4, 4]:
        return None, i
    q = 5 ** i
    size = {}
    for b in B: size[b % q] = size.get(b % q, 0) + 1
    p = [x % q for x in P]; r = [x % q for x in Q]
    if p[0] != p[1] or r[0] != r[1]:
        return ('delta=' if sorted(p) == sorted(r) else 'delta!='), i
    if p[0] == r[0]:
        return ('alpha' if size[p[0]] == 4 else 'beta'), i
    return ('betaprime' if size[p[0]] != size[r[0]] else 'gamma'), i

tot = 0; fails = 0; stats = {}
for fn in sys.argv[1:]:
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'): continue
        label, ns, els = line.rsplit('|', 2)
        n = int(ns); e0 = [int(x) for x in els.split()]
        if len(e0) != 24: continue
        j0, cls = split3(e0, n)
        if [len(c) for c in cls] != [20, 2, 2]: continue
        case, i5 = case_of(e0, n)
        o = analyse(e0, n, deep=True)
        tot += 1
        fl = []
        if not (o['cover_ok'] and o['T'] == 335920 and o['W'] <= 4 * o['XW'] and o['X_in_Z'] and o['Z'] <= 32872): fl.append('frame/W+')
        for a in ('A', 'Ap'):
            if not (o[a + '_eta_in_Np'] and o[a + '_eta_more'] == 0 and o[a + '_twice_in_Exc']): fl.append(a + ' I24')
            if o['S'] != o[a + '_eta_values'] + o[a + '_eta_twice'] or o['S'] > o[a + '_Np'] + o[a + '_Exc']: fl.append(a + ' I24 (b)')
            l5 = tuple(o[a + '_list5'][0]) if o[a + '_list5'] and len(o[a + '_list5']) == 1 else None
            if l5 in V22:
                if o[a + '_Exc'] > V22[l5][0]: fl.append(a + ' V22 (e) Exc')
                if o[a + '_Np'] > V22[l5][1]: fl.append(a + ' V22 Np')
                if o[a + '_Np'] + o[a + '_Exc'] > V22[l5][2] or o['S'] > V22[l5][2]: fl.append(a + ' SP (ii) (delta)')
        if case is not None:
            if o['out'] > BOUND[case] or o['out'] > 501954: fl.append('R24 total')
            if o['S'] > SB[case]: fl.append('S by case')
            if o['Np'] > 30928: fl.append('N24 (b)')
            if case != 'delta=' and (o['A_eta_twice'] or o['Ap_eta_twice']): fl.append('SP (iii)')
            if case in ('betaprime', 'gamma', 'delta!=') and o['S5'] != 0: fl.append('S_5 not empty')
            if case == 'beta' and o['S5'] > 3852: fl.append('3852')
            if case != 'alpha' and o['out'] >= 501954: fl.append('501954 outside alpha')
        if fl: fails += 1
        key = case if case is not None else 'not the list'
        st = stats.setdefault(key, dict(n=0, tau0=0, twice=0, excne=0, maxS=0, maxtot=0, s5=0))
        st['n'] += 1; st['tau0'] += (1 if o['S_tau0'] > 0 else 0); st['twice'] += (1 if (o['A_eta_twice'] or o['Ap_eta_twice']) else 0)
        st['excne'] += (1 if (o['A_Exc'] or o['Ap_Exc']) else 0); st['maxS'] = max(st['maxS'], o['S']); st['maxtot'] = max(st['maxtot'], o['out']); st['s5'] += (1 if o['S5'] > 0 else 0)
        print({'label': label.strip()[:60], 'n': n, 'case': case, 'out': o['out'], 'S': o['S'], 'S5': o['S5'], 'S_tau0': o['S_tau0'], 'W': o['W'], 'Np': o['Np'], 'XW': o['XW'], 'Z': o['Z'],
               'A': (o['A_list5'], o['A_Np'], o['A_Exc'], o['A_AA'], o['A_eta_twice']), 'Ap': (o['Ap_list5'], o['Ap_Np'], o['Ap_Exc'], o['Ap_AA'], o['Ap_eta_twice']), 'FAIL': fl}, flush=True)
for k in sorted(stats): print('STAT', k, stats[k], flush=True)
print(f'RESULT: {tot} multisets of twenty-four elements counted over all signings, {fails} with a failed assertion', flush=True)
