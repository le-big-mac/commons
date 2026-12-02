s = open('tabh24.py').read()
a = "say('all assertions hold')\n"
b = '''# ---- the numbers that the text quotes, asserted ----
assert len(rows) == 661 and nosign == 145 and 'none' not in kinds
assert dict(kinds) == {'M': 331, 'C': 98, 'O24': 1, 'E+': 157, 'E24': 61, 'heavy': 13}
assert e24[:8] == [17440, 16456, 16392, 16072, 15556, 15512, 15496, 15296]
ep = sorted(set(b for b, p, nm in best['E+']), reverse=True)
assert ep[:6] == [11016, 10696, 10456, 10256, 10216, 10076], ep[:8]
assert INFO[(((4, 4, 2, 2, 2),), (10,), 1)]['T'] == 576 and INFO[(((2, 2, 2, 2, 2),), (14,), 1)]['T'] == 1088 and INFO[(((2, 2, 2, 2, 2),), (14,), 1)]['P'] == 6864
pc = sorted(set(p for b, p, nm in best['C']), reverse=True); assert pc[:2] == [2016, 1680]
assert sorted(nm for b, p, nm in best['C'] if p == 2016) == ['(1^5)+(1^5) ; classes outside (10,2^2) in 3 groups', '(9,1^4)+(1^5) ; classes outside (2^3) in 3 groups']
assert [nm for (full, lam, g), cc in case.items() if cc == 'C' and not any(1 in t for t in full) and tool1(full, lam) == 1632 for nm in [name(full, lam, g)]] == ['(4^2,2^3)+(2^5) ; nothing outside']
assert sorted(nm for b, p, nm in best['M'] if b == 12364) == ['(13,1^4)+(3,1^4) ; nothing outside', '(13,3,1^3)+(1^5) ; nothing outside']
assert INFO[(((6, 4, 4, 4, 4),), (2,), 1)]['P'] == 15384 == (2 * comb(6, 4) * 4 ** 4 + 2 * comb(6, 5)) * 2
# by the modulus (Statement 5 (e)): the largest p + t + t'' of case E24, and the other cases with 8 or 2048 for 2056
ptt = max(b - A24 for b, p, nm in best['E24']); assert ptt == 15384
assert [nm for b, p, nm in best['E24'] if b - A24 == 15384] == ['(6,4^4) ; classes outside (2) in 1 group']
assert ptt + 2048 == 17432 > top['C'] and ptt + 8 == 15392
assert max(top['E+'], top['M'], top['O24']) - A24 + 8 == 12870 + 16 + 8 < 15392 and 2016 + 1202 + 330 + 26 + 8 == 3582 < 15392
assert 26696 - 17440 == 9256
# an independent count of the 661 structures and of the 145 multisets, by generating functions
def polymul(a, b):
    c = [0] * (M + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j <= M: c[i + j] += x * y
    return c
f = [1] + [0] * M
for t in FULL:
    geo = [1 if k % sum(t) == 0 else 0 for k in range(M + 1)]; f = polymul(f, geo)
f[0] -= 1                                           # at least one full group
# w[R][c] = the number of ways to write the even number R as a sum of c even parts
w = [[0] * (M + 1) for _ in range(M + 1)]; w[0][0] = 1
for part in range(2, M + 1, 2):
    for R in range(part, M + 1):
        for c in range(1, M + 1): w[R][c] += w[R - part][c - 1]
tot = 0; odd = 0
for sz in range(5, M + 1):
    R = M - sz
    if R % 2: odd += f[sz]; continue
    tot += f[sz] * (1 if R == 0 else sum(w[R][c] * (c - (c + 3) // 4 + 1) for c in range(1, M + 1)))
assert tot == len(rows) == 661 and odd == nosign == 145, (tot, odd)
say('the number of structures counted a second way (generating functions): %d ; of the multisets of full groups with an odd number outside: %d' % (tot, odd))
say('all assertions hold')
'''
assert s.count(a) == 1; s = s.replace(a, b)
open('tabh24.py', 'w').write(s)
