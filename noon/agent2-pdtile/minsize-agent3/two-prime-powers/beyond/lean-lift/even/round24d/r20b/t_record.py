"""the brief's multiset of twenty-four on Z_467775: recount with my counter, the pieces, the frame's clauses asserted.
usage: t_record.py"""
import time, frame24, cnt24b as c
t0 = time.time()
n = 467775
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
B, j0 = frame24.order_row(B, n)
r = frame24.analyse(B, n, j0)
cl = lambda X, q: sorted([sum(1 for x in X if x % q == v) for v in set(x % q for x in X)], reverse=True)
print('record on Z_%d: %d bad signings; outside sum 0: %d; T %d + S %d + W %d + N\' %d = %d; X_W = %d, |Z(C)| = %d; |N\'(A)| = %d, |Exc(A)| = %d; |N\'(A\')| = %d; split level %d' % (
    n, r['total'], r['out_F0'], r['T'], r['S'], r['W'], r['Np'], r['T'] + r['S'] + r['W'] + r['Np'], r['XW'], r['ZC'], r['NA'], r['ExcA'], r['NA2'], j0))
print('P =', B[20:22], 'P\' =', B[22:24], '; B modulo 5:', cl(B, 5), 'modulo 7:', cl(B, 7), 'modulo 11:', cl(B, 11), '; C modulo 5:', cl(B[:20], 5), 'modulo 7:', cl(B[:20], 7), '; P u P\' modulo 5, 7:', [x % 5 for x in B[20:]], [x % 7 for x in B[20:]])
print('divisors e with a signing of S bad at 3^j0*e:', r['S_divisors'])
assert r['total'] == 3206110 and r['out_F0'] == 501954 and (r['T'], r['S'], r['W'], r['Np']) == (335920, 7714, 127392, 30928) and r['XW'] == 31848
print('ASSERTED: 3206110 = 2704156 + 335920 + 7714 + 127392 + 30928, X_W = 31848; all clauses of the frame hold; %.0f s' % (time.time() - t0))
