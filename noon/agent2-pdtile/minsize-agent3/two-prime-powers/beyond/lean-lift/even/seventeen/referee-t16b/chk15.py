# A second instrument for Z_15, independent of rfcore (no cyclotomic remainders, no floats): for a signing of a multiset
# on Z_15 let c[i][j] be the sum of the signs of the elements that are i modulo 3 and j modulo 5.  Then
#   bad at 1: the sum of all c is 0;  bad at 3: the three row sums are equal;  bad at 5: the five column sums are equal;
#   bad at 15: c[i][j] - c[i][0] - c[0][j] + c[0][0] = 0 for all i, j
# (the integer vectors that vanish at the primitive 15th roots are the sums of a vector constant on the classes modulo 3
#  and one constant on the classes modulo 5).  All 65536 signings, pure integers.
# Recounts S', N' and the cases (a) to (d) for the multisets named below and compares with rfcore.
import sys, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc

def count15(B):
    # classes modulo 3 by size: K, K' (six), D (four)
    cl = {}
    for i, b in enumerate(B): cl.setdefault(b % 3, []).append(i)
    order = sorted(cl.values(), key=lambda c: (-len(c), c))
    assert [len(c) for c in order] == [6, 6, 4]
    K, K2, D = order
    res = dict(F0=0, Np=0, Sp=0, a=0, b=0, c=0, d=0, eq3=0, beyond=0, at15only=0)
    for eps in itertools.product((1, -1), repeat=16):
        c = [[0] * 5 for _ in range(3)]
        for e, b in zip(eps, B): c[b % 3][b % 5] += e
        tot = sum(eps)
        rows = [sum(r) for r in c]; cols = [sum(c[i][j] for i in range(3)) for j in range(5)]
        b1 = tot == 0
        b3 = rows[0] == rows[1] == rows[2]
        b5 = len(set(cols)) == 1
        b15 = all(c[i][j] - c[i][0] - c[0][j] + c[0][0] == 0 for i in range(3) for j in range(5))
        if b1: res['F0'] += 1; continue
        if b3 or b5 or b15: res['beyond'] += 1
        if b5: res['Np'] += 1
        s, s2, t = sum(eps[i] for i in K), sum(eps[i] for i in K2), sum(eps[i] for i in D)
        if b3 or b15:
            if s == s2 == t: res['eq3'] += 1
            else:
                res['Sp'] += 1
                if not b3 and not b5: res['at15only'] += 1
                if s == s2: res['a'] += 1
                elif s == t: res['b'] += 1
                elif s2 == t: res['c'] += 1
                else: res['d'] += 1
    return res
named = [
 ('the multiset with the largest |S\'| of exh15all.py, sizes (4,3,3,3,3) modulo 5', [10, 1, 7, 13, 4, 4, 5, 11, 2, 8, 14, 14, 0, 6, 12, 3]),
 ('the brief\'s multiset on Z_945, modulo 15', [b % 15 for b in [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]]),
 ('the text\'s largest count for (4,4,4,2,2) on Z_15', [0, 0, 3, 3, 9, 9, 10, 10, 1, 1, 7, 7, 11, 11, 2, 2]),
 ('the text\'s largest count for (6,4,2,2,2) on Z_15', [12, 12, 3, 3, 9, 9, 10, 10, 10, 10, 1, 1, 5, 5, 11, 11]),
 ('sizes (6,3,3,2,2): K u D and K\' u D both (2,2,2,2,2)?  a trial', [1, 1, 1, 1, 7, 13, 2, 2, 8, 14, 5, 11, 0, 6, 12, 3]),
]
for name, B in named:
    r2 = count15(B)
    r1 = rc.analyse(B, 15)
    same = (r1['F0'] == r2['F0'] and r1['Np'] == r2['Np'] and r1['Sp'] == r2['Sp'] and r1['eq3'] == r2['eq3'] and r1['beyond'] == r2['beyond']
            and (r1['case_a'], r1['case_b'], r1['case_c'], r1['case_d']) == (r2['a'], r2['b'], r2['c'], r2['d']))
    print(name, ':', B)
    print('   second instrument:', r2)
    print('   rfcore: F0 %d, N\' %d, S\' %d, three equal sums %d, outside F_0 %d, cases %s; sizes modulo 5 %s; %s' % (
        r1['F0'], r1['Np'], r1['Sp'], r1['eq3'], r1['beyond'], (r1['case_a'], r1['case_b'], r1['case_c'], r1['case_d']),
        rc.first_live(B, 15, 5), 'EQUAL' if same else 'DIFFERENT'))
